"""Backtest a ridge occupancy estimator on the public Room Occupancy Estimation CSV."""
import argparse
import csv
from datetime import datetime
import hashlib
import io
from pathlib import Path

import numpy as np


FEATURES = [
    *(f"S{i}_{channel}" for channel in ("Temp", "Light", "Sound") for i in range(1, 5)),
    "S5_CO2", "S6_PIR", "S7_PIR",
]
TARGET = "Room_Occupancy_Count"


def run(path):
    raw = path.read_bytes()
    data = csv.DictReader(io.StringIO(raw.decode("utf-8-sig")))
    missing = set(["Date", "Time", TARGET, *FEATURES]).difference(data.fieldnames or [])
    if missing:
        raise ValueError("Missing CSV columns: " + ", ".join(sorted(missing)))

    records = []
    for row in data:
        try:
            timestamp = datetime.strptime(f"{row['Date']} {row['Time']}", "%Y/%m/%d %H:%M:%S")
            features = [float(row[column]) for column in FEATURES]
            count = float(row[TARGET])
        except (ValueError, TypeError) as exc:
            raise ValueError(f"Invalid timestamp or numeric observation on line {data.line_num}") from exc
        if not np.isfinite(features).all() or not np.isfinite(count) or count < 0 or not count.is_integer():
            raise ValueError(f"Expected finite sensors and a nonnegative integer count on line {data.line_num}")
        if (timestamp.year, timestamp.month) not in {(2017, 12), (2018, 1)}:
            raise ValueError(f"Date outside the two study periods on line {data.line_num}")
        records.append((timestamp, features, count))

    records.sort(key=lambda record: record[0])
    train = np.array([stamp.year == 2017 for stamp, _, _ in records], dtype=bool)
    if not train.any() or not (~train).any():
        raise ValueError("Both December 2017 training data and January 2018 holdout data are required")

    x = np.asarray([features for _, features, _ in records], dtype=np.float64)
    y = np.asarray([count for _, _, count in records], dtype=np.float64)
    mean = x[train].mean(axis=0)
    std = x[train].std(axis=0, ddof=0)
    if np.any(std == 0):
        names = [name for name, scale in zip(FEATURES, std) if scale == 0]
        raise ValueError("Training features with zero variance: " + ", ".join(names))

    z = (x - mean) / std
    a = z[train]
    training_counts = y[train]
    intercept = training_counts.mean()
    # The penalty is 1 on the sum-of-squares objective. The intercept is unpenalized.
    weights = np.linalg.solve(a.T @ a + np.eye(len(FEATURES)), a.T @ (training_counts - intercept))
    truth = y[~train]
    ridge = np.clip(z[~train] @ weights + intercept, training_counts.min(), training_counts.max())
    constant = np.full_like(truth, np.median(training_counts))

    print(f"CSV SHA-256: {hashlib.sha256(raw).hexdigest()}")
    print(f"Training observations: {train.sum()}, holdout observations: {len(truth)}")
    print(f"{'Holdout slice':<16} {'Rows':>6} {'Constant MAE':>14} {'Ridge MAE':>12}")
    for name, mask in [("All", np.ones_like(truth, dtype=bool)), ("Empty", truth == 0), ("Occupied", truth > 0)]:
        count = int(mask.sum())
        if count == 0:
            print(f"{name:<16} {count:>6} {'n/a':>14} {'n/a':>12}")
            continue
        baseline_mae = np.abs(truth[mask] - constant[mask]).mean()
        ridge_mae = np.abs(truth[mask] - ridge[mask]).mean()
        print(f"{name:<16} {count:>6} {baseline_mae:>14.6f} {ridge_mae:>12.6f}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv_path", type=Path, help="Path to the extracted Occupancy_Estimation.csv")
    args = parser.parse_args()
    try:
        run(args.csv_path)
    except (OSError, ValueError, csv.Error, np.linalg.LinAlgError) as error:
        parser.exit(2, f"{parser.prog}: {error}\n")
