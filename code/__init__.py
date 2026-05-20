"""SWaT drift study — analysis pipeline.

Modules:
    pipeline           — entry point; orchestrates the full analysis.
    preprocessing      — C3 truncation, warm-up removal, missing-data policy.
    tag_classification — continuous / actuator / state / alarm taxonomy.
    drift_metrics      — Wasserstein, KS, TV, JSD, switching, transitions.
    within_capture     — 30-min window noise floor and drift ratio.
    statistics         — block bootstrap, Benjamini–Hochberg FDR.
    figures            — Figure 4–9 generation from derived results.
"""
__version__ = "1.0.0"
