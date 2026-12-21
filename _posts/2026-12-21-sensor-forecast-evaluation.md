---
layout: "post"
series: "case"
permalink: "/writing/sensor-forecast-evaluation/"
date: "2026-12-21"
order: 6
topic: "Applied machine learning"
title: "Training leakage and temporal validation in occupancy estimation"
description: "The notebook’s loss came from a feed-forward network. A separate baseline on 2,045 later readings exposes a large gap between overall and occupied-room error."
source_key: "occupancy"
---

My occupancy notebook explores estimating the number of people in a room from 16 channels, including light, sound, temperature, motion, and carbon dioxide. The notebook defines an LSTM and displays a test-loss curve. Reading those two outputs together invites an incorrect conclusion about which model ran and what its score measures.

## Trace the object that reaches the optimizer

| Stage in notebook order | What actually happens |
| --- | --- |
| Initial preparation | Numeric columns are mean-imputed on the full table. An 80/20 random split is created. |
| Recurrent model definition | An LSTM with 64 hidden units and a linear readout is instantiated. Its forward method selects the last sequence step. |
| Training setup | The 16 feature columns are standardized on the full table. The variable `model` is rebound to a feed-forward network with a 16→64 linear layer, ReLU, and a scalar output. The optimizer receives that network’s parameters. |
| Training and scoring | A shuffled loader draws from the full feature and target tensors. Evaluation calls the feed-forward model on the same full feature tensor. The earlier split is unused on this path. |

The reported loss therefore measures an in-sample fit of the feed-forward estimator. Calling `eval()` switches the module into evaluation mode. The observations in the tensor remain the same. The two curves also use different samples. The training series records the final mini-batch loss for each epoch, while the evaluation series scores every row. Their difference mixes sample composition with training progress.

## A chronological baseline I ran

I ran a separate backtest on the original public sensor CSV. The task was occupancy estimation at the timestamp of each reading. The December recording supplied 8,084 training observations. All 2,045 observations from the two January collection dates were held out together. The target was the occupant count. I used the 15 directly recorded sensor features and excluded the derived carbon-dioxide slope to avoid assuming how its window was aligned. The dataset record identifies the original authors, collection and license. [Room occupancy dataset and attribution](https://doi.org/10.24432/C5P605)

I fit a ridge regression with an intercept, using training means and population standard deviations. I fixed the penalty at 1.0 on the **sum** of squared errors, clipped predictions to the observed training target range of zero to three, and kept fractional predictions for mean absolute error (MAE). There was no parameter search on the holdout. The constant baseline predicts the median training count, zero. The calculation below uses the same training statistics for both periods.

```python
z = (x_train - train_mean) / train_std
w = solve(z.T @ z + eye(15), z.T @ (y_train - y_train.mean()))
z_test = (x_test - train_mean) / train_std
prediction = clip(z_test @ w + y_train.mean(), 0, 3)
```

| January slice | Observations | Constant MAE | Ridge MAE |
| --- | ---: | ---: | ---: |
| All observations | 2,045 | 0.386 | 0.291 |
| Empty room | 1,751 | 0.000 | 0.00028 |
| Occupied room | 294 | 2.684 | 2.025 |

The same ridge estimator that averaged **0.291 people of absolute error overall** missed by **2.025 people on occupied observations**. Most January readings were empty. This replay supplies a measured future-period baseline for one room over two collection dates. It does not measure the future-period error of the notebook’s neural model. The uncompressed CSV’s SHA-256 begins with `c090ee5c94b61762`. [Original data download](https://archive.ics.uci.edu/static/public/864/room+occupancy+estimation.zip)

To reproduce the table, extract the CSV from the original archive and save the Python file beside it. The script requires NumPy, reads the local file, and prints its full checksum and the errors for each slice. <a href="{{ '/assets/research/occupancy_baseline.py' | relative_url }}" download>Download the baseline script</a>.

```sh
python3 occupancy_baseline.py Occupancy_Estimation.csv
```

## Make recurrence earn its complexity

For a sequence model with a 12-observation history, one example should have shape `[12, 16]`. A batch has shape `[batch, 12, 16]`, with the label attached to the final timestamp. Construct windows separately within the training and evaluation partitions for a strict isolation test. Drop windows crossing a missing interval or room-session boundary. Shuffling whole training windows is compatible with preserving the order *inside* each window.

I would compare the recurrent and feed-forward estimators on the same scored timestamps and use the same frozen preprocessing. Report mean absolute counting error, the number of scored observations, and the error on transitions between empty and occupied. A change in average error is difficult to interpret if one model quietly drops the first eleven observations of every session. A future-period score for either neural architecture requires running that model under the same split. Ordered cross-validation with a gap can extend the protocol when observations are equally spaced. [Time-ordered validation folds](https://scikit-learn.org/stable/modules/generated/sklearn.model_selection.TimeSeriesSplit.html)
