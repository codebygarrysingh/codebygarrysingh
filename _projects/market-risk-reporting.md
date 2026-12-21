---
layout: project
order: 1
selected: true
area: Capital markets
title: Distributed market risk reporting
summary: I built calculation and reporting pipelines that brought positions, valuations, and market data together for daily portfolio risk analysis.
description: Distributed data engineering for value at risk, stress testing, and profit and loss attribution.
source_key: stream
notes:
  - label: Reproducing a market risk report
    path: /writing/risk-snapshots/
---

## The reporting challenge

A change in portfolio value can come from a price move, a new trade, or a correction to yesterday’s position. The reporting platform had to bring together inputs arriving on different schedules and give risk teams the detail behind the aggregate. Its workloads included value at risk, stress testing, and P&L attribution.

## My contribution

I designed distributed pipelines for position and market data, built versioned storage for the calculation inputs, and developed warehouse models for reporting. I also engineered risk calculation jobs with configurable batch schedules and alerting. Recording the input versions made it possible to trace a reporting discrepancy back to a particular dataset.

## Outcome

The reporting work improved downstream reporting performance by 50%. Changes to the risk calculation and batch processing reduced end-to-end batch time by 40%. These measures describe two different stages of the platform.

The linked public table writer illustrates the storage pattern used for versioned reads. The accompanying note walks through how to investigate a difference between two risk reports.
