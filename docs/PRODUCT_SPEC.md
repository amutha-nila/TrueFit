# TrueFit Product Requirements (baseline)

## Product goal
Recommend clothing sizes across brands by combining confirmed user body measurements, product-specific chart evidence, garment attributes and explicit fit preferences.

## User journeys
1. Register/login and create a profile.
2. Enter measurements manually in cm or inches (persist normalized cm).
3. Set category-level fit preferences: snug, regular, slightly loose, loose, oversized.
4. Identify a product through a supported product URL, extension, barcode/QR mapping or manual catalogue search.
5. Validate product identity, category, region, chart source, chart basis and freshness.
6. Calculate body-based size separately from preference-adjusted size.
7. Abstain if required measurements or trustworthy chart evidence are missing.
8. Save recommendation and optionally submit fit feedback.

## Fit preference semantics
A user's preference is not a command to blindly move one size label up. "Slightly loose" may map to M for one product and remain S for another depending on garment ease, cut, actual garment dimensions and chart evidence. Without verified ease/cut data, the system records the preference and explains the limitation.

## Categories
Taxonomy is extensible: tops, shirts, T-shirts, bottoms, jeans, dresses, skirts, outerwear, activewear, innerwear. Each category defines required measurements and fit rules. Product classification must be evidence-backed and user-confirmable when uncertain.

## Measurement/photo policy
Manual measurement is the baseline. Optional photo-assisted estimation is a future capability requiring guided capture, explicit consent, accuracy evaluation, privacy review, uncertainty display and user confirmation. No photo estimate may silently overwrite a confirmed measurement. No weight collection.

## Data provenance
Every real chart must carry brand, product/category, region, size system, measurement definitions, body-vs-garment basis, unit, source URL/licence, verification status and checked timestamp. Demo records are synthetic and visibly labelled.

## Interfaces
Web application, Chrome extension, product-link entry, and physical-store QR/barcode lookup share one backend and one fit engine. Barcode is an identifier, not a size chart. Unknown codes fall back to manual product search. "Offline shopping" means shopping in a physical store; full offline operation is not implied.

## AI boundaries
Deterministic engine chooses/abstains on size. LLM may explain structured results only. RAG retrieval must enforce metadata filters for product, brand, category and region. ML is added only after validated feedback data and leakage-safe evaluation.
