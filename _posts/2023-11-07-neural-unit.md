---
layout: "post"
series: "archive"
permalink: "/writing/neural-unit/"
date: "2023-11-07"
revised: "2026-12-21"
topic: "Machine learning fundamentals"
title: "Gradient descent in a single linear unit"
description: "A two-input example follows a prediction through its loss, gradient, and weight update."
---

A linear unit multiplies each input by a weight, sums the products, and adds a bias. That small operation is enough to see what a gradient update does.

## Work one example

Take inputs `x = [2, 1]`, weights `w = [0.5, −0.5]`, and bias `b = 0`. The prediction is `2 × 0.5 + 1 × (−0.5) = 0.5`. If the target is 1, the residual (prediction minus target) is −0.5. With half the squared residual as the loss, the loss is 0.125.

The gradient with respect to each weight is the residual multiplied by its input. That gives `[−1, −0.5]`. The bias gradient is −0.5. With a learning rate of 0.1, one step produces weights `[0.6, −0.45]` and bias `0.05`. On the same example, the prediction moves to 0.80 and the loss falls to 0.02.

## What changes in a network

Composing linear layers alone still gives a linear function. Nonlinear activations allow a network to represent more complex relationships, and the chain rule carries local gradients back to earlier weights. A lower loss on the training example tells us the update fitted that example. An independent test set is needed to learn whether it improved predictions elsewhere.
