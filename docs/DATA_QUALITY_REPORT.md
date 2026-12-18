# Data Quality Report

## Verified checks
- Demo chart contains S/M/L chest ranges.
- Missing-measurement, no-chart and chart-match engine cases pass unit tests.

## Known gaps
- No real chart validation dataset.
- No completeness, outlier or cross-brand consistency report.
- No feedback label-quality study.
- No demographic or body-type representativeness assessment.
- No chart source freshness or licence checks.
- No production measurement validation process.

## Quality rules before production
- Reject charts without measurement basis and source.
- Require units and region.
- Detect duplicate or overlapping size ranges.
- Review contradictory and stale charts.
- Separate synthetic/demo records from verified records.
