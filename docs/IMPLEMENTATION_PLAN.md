# Implementation Plan

## Phase 1: Verify and harden MVP
1. Add API integration tests for auth, CSRF, ownership, measurements and recommendations.
2. Add frontend integration and Playwright workflow tests.
3. Run migrations and smoke-test the Docker Compose stack.
4. Replace in-memory login throttling with shared infrastructure.
5. Add session revocation, secure password reset and email verification.

## Phase 2: Complete measurement and product foundations
1. Add all category required-measurement rules.
2. Add unit conversion and measurement provenance/history.
3. Define chart source, licence, version, region and verification entities.
4. Build a reviewed product and size-chart ingestion workflow.
5. Add garment dimensions/ease/cut where evidence is available.

## Phase 3: Product identification
1. Implement catalogue search and product confirmation.
2. Add barcode/QR mapping.
3. Add only reviewed retailer adapters.
4. Build extension authentication and one explicit product-send action.

## Phase 4: Optional advanced capabilities
1. Add OCR with mandatory human review.
2. Add metadata-filtered RAG only for explanations and chart support.
3. Add calibrated, consented ML only after representative data is collected.
4. Add MCP/LangGraph tools only after authorization and audit controls exist.

## Delivery gates
No feature is marked implemented until it has tests, documentation, security review and measured operational behavior.
