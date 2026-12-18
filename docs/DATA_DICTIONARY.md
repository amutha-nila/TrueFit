# Data Dictionary

| Field | Type | Meaning |
|---|---|---|
| email | string | Account identifier |
| height_cm | float | Optional user profile height |
| measurement.key | string | chest, waist, hip, shoulder, inseam or underbust |
| measurement.value_cm | float | Confirmed centimetre value |
| preference.category | string | Garment category |
| preference.fit | enum | snug, regular, slightly_loose, loose or oversized |
| product.category | string | Top-level garment category |
| chart measurement_basis | enum | body or garment; only body charts are usable |
| recommendation.status | string | matched, needs_measurements, no_chart, unsupported_chart or outside_chart |
| feedback.outcome | enum | tight, good or loose |

No weight data is collected.
