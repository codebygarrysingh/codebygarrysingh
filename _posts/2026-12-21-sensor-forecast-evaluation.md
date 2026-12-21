---
layout: "post"
series: "case"
permalink: "/writing/sensor-forecast-evaluation/"
date: "2026-12-21"
order: 6
topic: "Applied machine learning"
title: "Can an occupancy model generalize to tomorrow?"
description: "A sensor notebook makes a useful test case for temporal leakage, recurrent inputs, and the choice of a baseline."
source_key: "occupancy"
---

A room’s light, sound, and motion readings can reveal occupancy. Consecutive readings are also highly correlated. A model can score well on nearby samples while learning very little about a different day.

## Follow the tensors

The public notebook explores a recurrent model for estimating occupancy from multiple sensor channels. In its recurrent training path, scaling is fitted on the full feature table, the data loader draws from that table, and the final evaluation calls the model on the same feature tensor. That calculation describes fit to the available observations. It cannot establish performance on future observations.

Tensor shape matters too. A recurrent model sees a sequence only if one example contains successive time steps in the right order. A single observation expanded to a one-step sequence has no earlier step within that example to remember.

## Design a prospective evaluation

Choose the intended task first. Estimating occupancy at the time of a reading can use sensors available at that time. Forecasting occupancy ahead requires a prediction horizon and excludes readings that arrive after the forecast origin.

For an estimate that must generalize to later days, split by time before fitting the scaler. Construct windows within each partition, carry training-set scaling parameters forward, and reserve entire later days for evaluation. If windows or labels overlap a boundary, leave a gap large enough to prevent information from crossing it. Keep prolonged sensor dropouts in the test set.

## Pick a baseline the deployment can actually run

Compare a time-of-day baseline and a simple model using only currently available sensors. A persistence baseline is useful only if the last true occupancy or a suitable prior estimate is available at inference time. Report mean absolute counting error alongside errors at transitions into and out of an empty room. A model that predicts the typical daytime count might look adequate on an average while consistently missing the moment a room clears.

This is a proposed evaluation of the notebook. A future-day error estimate requires running that split.
