# Database Design

## Core entities
- `users`
- `body_profiles`
- `measurements`
- `fit_preferences`
- `products`
- `size_chart_rows`
- `recommendations`
- `fit_feedback`

## Integrity
- UUID primary keys.
- Cascade deletion for owned profile and measurement data.
- Unique email addresses.
- Unique profile/key measurements.
- Unique profile/category preferences.
- Product category/subcategory and chart product/size indexes.

## Planned additions
- Chart sources and immutable chart versions.
- Measurement provenance and history.
- Consent and retention records.
- Barcode/QR mappings.
- Audit events.
- Session records and revocation.
- Provider, integration and adapter credentials metadata; secrets belong in a secret manager.
