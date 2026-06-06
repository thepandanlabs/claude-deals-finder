# Find Any Deal — Product Requirements Document

## What

`compare.py` is a single-file Python CLI that accepts a product name, sends it to Claude with a live web_search tool call, and returns a side-by-side price comparison across Jarir Bookstore (jarir.com/sa-en) and Amazon Saudi Arabia (amazon.sa). No scraping, no API keys for the retailers, no browser automation — Claude surfaces publicly visible prices directly. Output is a markdown table with price, stock status, and a one-sentence recommendation.

## Why

Same research power as claude.ai, runs on one command, no manual browsing.

## In scope (v0.1)

- Accept a product name as a CLI argument
- Use the Claude `web_search` tool to retrieve live prices from Jarir and Amazon.sa
- Return a markdown table: Store | Price (SAR) | In Stock | Notes
- Append a one-sentence Recommendation naming the better deal
- Handle the `--help` flag with usage instructions
- Stub B placeholder: `--history` flag prints a not-yet-implemented message and exits cleanly

## Out of scope

- **Stub A — Noon.com:** Add `noon.com/saudi-en` as a third column in the price table. The web_search query must include `site:noon.com/saudi-en` alongside the existing two sites. The system prompt must be updated to instruct Claude to report a "Not listed" result if Noon does not carry the product, rather than omitting the row.
- **Stub B — Search history:** After each successful search, append a JSON object `{"ts": "<ISO8601>", "product": "<name>", "result": "<markdown table>"}` to `searches.json` in the working directory (create if absent). Add a `--history` flag: when passed, read `searches.json`, print the 10 most recent entries as a formatted table (Timestamp | Product | Recommendation), and exit without calling Claude.

## Acceptance criteria

- [ ] Runs with one command: `python compare.py "product name"`
- [ ] Returns at least one SAR price from either Jarir or Amazon.sa
- [ ] Identifies in-stock vs. out-of-stock status for each store
- [ ] Names the better deal in the Recommendation line
- [ ] Never outputs the phrase "check the website" or defers the price lookup to the user
