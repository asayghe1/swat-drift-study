# Derived results

Per-tag and per-stage tables produced by the pipeline. These are the
derived data the paper releases publicly (the raw SWaT captures are
not redistributed; see [`../docs/DATA_ACCESS.md`](../docs/DATA_ACCESS.md)).

## Files and schemas

### `continuous_drift.csv`

One row per (continuous tag, capture pair). 33 tags × 3 pairs = 99 rows.

| column                 | dtype  | description                                                         |
|------------------------|--------|---------------------------------------------------------------------|
| `tag`                  | str    | Historian tag name, e.g. `AIT503.Pv`                                |
| `stage`                | int    | Process stage 1–6                                                   |
| `pair`                 | str    | Capture pair, one of `C1-C2`, `C1-C3`, `C2-C3`                      |
| `wasserstein`          | float  | Wasserstein distance in physical units of the tag                   |
| `wasserstein_ci_low`   | float  | Lower bound of 95% block-bootstrap CI                               |
| `wasserstein_ci_high`  | float  | Upper bound of 95% block-bootstrap CI                               |
| `ks_statistic`         | float  | Two-sample Kolmogorov–Smirnov statistic                             |
| `ks_pvalue`            | float  | KS p-value (uncorrected)                                            |
| `ks_pvalue_bh`         | float  | BH-adjusted p-value across the tag-by-pair family                   |
| `ks_rejected_bh`       | bool   | `True` if rejected at FDR = 0.05                                    |
| `jsd`                  | float  | Jensen–Shannon divergence on histogram estimates                    |
| `mean_shift`           | float  | Absolute shift in mean                                              |
| `std_shift`            | float  | Absolute shift in standard deviation                                |
| `iqr_shift`            | float  | Absolute shift in IQR                                               |
| `lag1_autocorr`        | float  | Lag-1 autocorrelation, averaged over the pair                       |

### `discrete_drift.csv`

One row per (discrete tag, capture pair). 49 tags × 3 pairs = 147 rows.

| column                       | dtype  | description                                                 |
|------------------------------|--------|-------------------------------------------------------------|
| `tag`                        | str    | Tag name, e.g. `MV503.Status`                               |
| `tag_type`                   | str    | `actuator`, `process_state`, or `alarm`                     |
| `stage`                      | int    | Process stage 1–6                                           |
| `pair`                       | str    | Capture pair                                                |
| `total_variation`            | float  | TV distance between occupancy distributions                 |
| `jsd`                        | float  | Jensen–Shannon divergence                                   |
| `switching_rate_c1`          | float  | Transitions per hour in capture 1 of the pair               |
| `switching_rate_c2`          | float  | Transitions per hour in capture 2 of the pair               |
| `mean_dwell_c1`              | float  | Mean dwell time (s) in capture 1                            |
| `mean_dwell_c2`              | float  | Mean dwell time (s) in capture 2                            |
| `transition_matrix_distance` | float  | Frobenius distance between row-normalised transition mats   |

### `within_vs_between.csv`

One row per scored tag. 82 rows (excludes the 4 uniformly-unavailable
alarm tags).

| column            | dtype  | description                                                  |
|-------------------|--------|--------------------------------------------------------------|
| `tag`             | str    | Tag name                                                     |
| `tag_type`        | str    | `continuous` / `actuator` / `process_state` / `alarm`        |
| `stage`           | int    | Process stage 1–6                                            |
| `metric`          | str    | `wasserstein` (continuous) or `total_variation` (discrete)   |
| `mean_between`    | float  | Mean between-capture distance across the three pairs         |
| `mean_within`     | float  | Within-capture noise floor (averaged across captures)        |
| `drift_ratio`     | float  | `mean_between / mean_within` (NaN if both are zero)          |
| `r_gt_1`          | bool   | `True` if `drift_ratio > 1`                                  |
| `constant`        | bool   | `True` if tag is perfectly constant across all captures      |

### `per_stage_summary.csv`

Aggregated drift by process stage (Table 6 in the paper).

| column            | dtype  | description                                                  |
|-------------------|--------|--------------------------------------------------------------|
| `stage`           | int    | Process stage 1–6, or `0` for the `All` aggregate row        |
| `n_scored`        | int    | Tags in the stage with a defined drift ratio                 |
| `n_in_stage`      | int    | Total tags in the stage entering the drift analysis          |
| `mean_r`          | float  | Mean drift ratio over scored tags                            |
| `median_r`        | float  | Median drift ratio                                           |
| `n_r_gt_1`        | int    | Number of tags with `r > 1`                                  |
| `frac_r_gt_1`     | float  | Fraction of scored tags with `r > 1`                         |
