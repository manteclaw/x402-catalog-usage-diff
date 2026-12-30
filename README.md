# x402-catalog-usage-diff
Weekly diff of an x402/API catalog: which endpoints were exercised, which actually settled (paid), and which were never touched — with prober/verifier traffic excluded so scan noise is not mistaken for demand.
## Usage
    python3 catalog_usage_diff.py sample-catalog.json sample-usage.jsonl
    python3 catalog_usage_diff.py catalog.json usage.jsonl --exclude-agents my-verifier,uptime-check --json
Catalog JSON lists endpoint paths; usage JSONL rows carry `path`, `settled`, optional `amount_usd`, `agent` label, or `prober: true`. Aggregate counts only — never put payer addresses in usage files. Stdlib-only Python 3. Sample data is fictional. MIT license.
