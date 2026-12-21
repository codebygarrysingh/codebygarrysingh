---
layout: project
order: 8
feature_order: 4
area: Computational modeling · Research concept
title: AstroWorm
summary: I scoped AstroWorm as a research project on neural models of worm behavior under altered gravity and radiation. The project brief defines the question. The comparison below is a proposed evaluation.
home_excerpt: A research concept for modeling worm behavior under altered gravity and radiation.
description: A computational research concept for distinguishing changes in a behavioral controller from changes in its simulated environment.
references:
  - label: Original AstroWorm project brief
    url: https://github.com/codebygarrysingh/astro-worm/blob/21faf0ff625f198e0713d41cb6295826fc9e29e0/README.md
notes:
  - /writing/neural-simulation/
---
## The modeling question

AstroWorm starts with a question about interpretation. If a simulated worm follows a different trajectory under a different environmental condition, how much of that change can be attributed to its controller? Movement changes what the simulated animal senses next. Even a fixed controller can therefore produce a different trajectory when the environment changes.

The original brief identified altered gravity and radiation as conditions of interest. For a computational study, each would need a defined relationship to the inputs or dynamics of the simulation. Giving a recording a condition label alone cannot establish a mechanism.

## A baseline for interpreting trajectories

I would begin with a controller that receives a short history of observations and predicts the next turn. A second baseline would use only the most recent observation. Both should see the same sensor channels and be scored at the same time points. An improvement from supplying history would show that past observations help predict the next turn on those trajectories. Several mechanisms could produce that result.

To isolate the environmental contribution in simulation, I would first hold the controller fixed and vary only the environmental assumptions. I would then compare controller variants under identical assumptions. Two useful outputs are turning direction and response delay. End position alone can hide differences in both.

## Evidence needed for a behavioral claim

I would reserve complete trajectories for evaluation. Splitting neighboring time steps at random lets nearly identical motion appear on both sides of the split. Performance should be reported separately for familiar and held-out conditions, with a simple persistence baseline that predicts the previous motion will continue.

AstroWorm is at the research-concept stage in this portfolio. A trained controller, held-out behavioral measurements, and validation against observations would be the next evidence needed to draw a conclusion about worm behavior.
