# AI and ML Architecture

## Current implementation
No AI or ML model participates in recommendations. The current engine is deterministic and explainable.

## Required boundaries
- Deterministic chart matching is the sizing authority.
- LLMs may summarize already-selected, structured evidence.
- LLM output cannot invent chart ranges or alter status.
- ML may rank or estimate only after an approved dataset and external validation.
- Uncertainty and abstention must remain explicit.

## Future components
- OCR for chart ingestion, followed by human review.
- ML for photo-estimation only after consent and benchmark validation.
- Leakage-safe product/user split and calibration.
- Monitoring for drift and subgroup performance.
