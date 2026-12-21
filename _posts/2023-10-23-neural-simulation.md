---
layout: "post"
series: "archive"
permalink: "/writing/neural-simulation/"
date: "2023-10-23"
revised: "2026-12-21"
topic: "Computational models"
title: "From a wiring diagram to a working simulation"
description: "A small nervous system illustrates how connectivity, dynamics, and feedback make different contributions to a model."
---

A wiring diagram tells us which cells connect. To simulate activity, we still need a model of how input changes each cell’s state over time. Two networks with identical connections can behave differently when their weights, delays, or initial conditions differ.

## Give the model a measurable task

Consider a simple moving agent with a sensor on each side and two competing motor outputs. Define a stimulus, a time step, and a rule that converts the outputs into turning. Movement changes what the sensors observe at the next step. Disconnecting that feedback loop changes the experiment even if every connection inside the controller stays in place.

## Distinguish fit from explanation

A controller can reproduce one trajectory because its parameters were tuned for that starting condition. Vary the starting orientation and stimulus timing, then measure turning direction and response delay. Compare it with a smaller controller that lacks recurrent connections. If both reproduce the observations, those observations do not distinguish the two mechanisms.

Small nervous systems are interesting precisely because these assumptions can be inspected. Matching a behavior provides a testable model of that behavior. A broader claim about intelligence needs a separate experiment.
