# RPP-1A AI-Based Analysis and Data Comparison Plan

**Status:** research plan. No RPP-1A ML/DL model is currently trained, deployed or validated.

## Objective

Investigate whether machine-learning and deep-learning methods can help analyze differences and relationships between computational simulation outputs and data collected during controlled physical experiments.

AI is a later analysis stage. It depends on having suitable datasets and a clear comparison methodology.

## Recommended sequence

### 1. Establish data quality

Before introducing ML/DL:
- identify each dataset's source and status;
- align variables, definitions and units;
- document timestamps and experimental conditions;
- inspect missing values, outliers and measurement limitations;
- preserve original records and record all transformations.

### 2. Build transparent baselines

Use descriptive statistics, plots, residual analysis and appropriate error metrics to understand differences between simulated and measured data. Baselines provide a reference against which more complex methods can be judged.

### 3. Evaluate ML/DL suitability

Only investigate ML/DL after defining:
- a specific research question;
- a sufficiently representative dataset;
- a defensible split between training and evaluation data;
- suitable baseline methods;
- evaluation metrics;
- expected limitations and risks of overfitting.

Deep learning is not automatically preferable to simpler statistical methods.

### 4. Document findings

For every experiment, record dataset versions, preprocessing, model configuration, evaluation method, metrics, limitations and reproducibility details. Do not claim that AI improved a model unless the comparison supports that conclusion.

## Data separation

Simulation-generated records must be labeled as simulated. Physical measurements must retain their measurement provenance. The two sources should only be aligned for analysis when their variables and conditions are meaningfully comparable.

## Scope boundary

This plan covers offline analysis and research. It does not define an autonomous physical-control system or an AI system that commands a vehicle. Any AI-enabled workflow should remain observable, bounded and subject to human review.
