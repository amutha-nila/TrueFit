# RAG and MCP Architecture

## RAG status
Not implemented.

## Future design
- Retrieve only verified chart/source records.
- Apply mandatory product, brand, region and category metadata filters.
- Cite the exact source and verification status.
- Block retrieval from synthetic demo records.
- Keep sizing decisions in deterministic code.
- Sanitize and isolate untrusted document text.

## MCP status
Not implemented.

## Future design
- Require authenticated, authorized tool calls.
- Expose read-only catalogue tools before mutation tools.
- Reuse server-side ownership and validation.
- Log every tool invocation and result.
- Never expose credentials or raw database records.
