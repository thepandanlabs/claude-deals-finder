# CLAUDE.md — compare.py

## Stack

- Python 3.11+
- `anthropic` SDK (latest) — streaming + web_search tool
- `uv` for package management (`uv run compare.py` or `uv pip install anthropic`)
- Single file: `compare.py` — do not split into modules without asking first

## Search rules

# Rule 1: Always report prices in SAR (Saudi Riyal). If a price is listed in another currency, convert and note the conversion. Never say "check the website" — retrieve the actual number.

# Rule 2: (write yours here)

# Rule 3:

# Rule 4:

## When to ask

If a product has multiple variants (e.g., 128 GB vs 256 GB, different colours, bundled vs. standalone), ask the user which variant they want before running the search. Do not pick one silently.
