# Contributing

1. Open a focused change: identify a workflow, evidence gap and expected result. Do not add sources merely for breadth.
2. Record source issuer, exact version or date, sections reviewed, original URL and license. Use the statuses `bundled`, `reviewed-section`, `catalog-only`, `restricted`. Label provider features as self-reported, and keep independent observations distinct.
3. Bundle only editions and individual assets whose redistribution is permitted for this project. Keep attribution and original notices. Leave unclear, paid, NC-only or AI-restricted books link-only for this distribution. Never include private manuals, data, or keys.
4. Edit the Codex skill as the canonical copy and mirror its files to the Claude directory. Run `python3 scripts/validate.py`. Use synthetic data when trying the acceptance prompts in `evals/smoke-tests.md`.
5. Add an implementation check for each important claim and include what the change cannot prove. Keep the corpus usable offline without requiring API keys.
