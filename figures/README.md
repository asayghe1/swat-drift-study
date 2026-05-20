# Figures

This directory will contain the PDF figures referenced in the paper.

Currently included (provided by the authors):
- `fig4_drift_heatmap.pdf`              — original single-panel heatmap
- `fig4a_drift_heatmap_top.pdf`         — Figure 4 in the paper (top half)
- `fig4b_drift_heatmap_bottom.pdf`      — Figure 5 in the paper (bottom half)

Still to add before publishing the repo (drop your existing PDFs in):
- `fig1_swat_process_overview.pdf`      — Figure 1: six-stage SWaT process diagram
- `fig2_workflow.pdf`                   — Figure 2: methodological overview (TikZ, lives in paper source)
- `fig3_process_state_mismatch.pdf`     — Figure 3: raw process-state trajectories
- `fig6_sensor_distributions.pdf`       — Figure 6: marginal distributions of continuous tags
- `fig7_actuator_switching.pdf`         — Figure 7: actuator switching rate / dwell time
- `fig8_transition_matrices.pdf`        — Figure 8: state-transition matrices
- `fig9_within_vs_between.pdf`          — Figure 9: between- vs within-capture scatter

All figures should be vector (PDF) for production. The figure-generation
code lives in [`code/figures.py`](../code/figures.py); running the
pipeline regenerates every figure here from the derived CSVs in
[`results/`](../results).
