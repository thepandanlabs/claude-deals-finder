#!/usr/bin/env python3
"""
compare.py — Saudi price comparison using Claude web search.
Usage: python compare.py "product name"
       python compare.py "product name" --history  (Stub B: not yet implemented)
"""
import sys
import anthropic

SYSTEM = """You are a price comparison assistant for Saudi Arabia.
When asked about a product, search these stores:
- Jarir Bookstore: jarir.com/sa-en
- Amazon Saudi Arabia: amazon.sa

Return a markdown table with columns: Store | Price (SAR) | In Stock | Notes
Then add a one-sentence Recommendation.

Rules:
- Always give prices in SAR. Never say 'check the website'.
- If a product has multiple variants, search the most common one.
- Note any active promotions, bundles, or deals in the Notes column.
- If a store doesn't carry the product, say 'Not listed'."""


def compare(product: str) -> None:
    client = anthropic.Anthropic()
    print(f"\nSearching Jarir and Amazon.sa for: {product}...\n")
    with client.messages.stream(
        model="claude-haiku-4-5-20251001",
        max_tokens=1024,
        tools=[{"type": "web_search", "name": "web_search"}],
        system=SYSTEM,
        messages=[{"role": "user", "content": f"Compare prices for: {product}"}],
    ) as stream:
        for text in stream.text_stream:
            print(text, end="", flush=True)
    print("\n")


def main() -> None:
    args = sys.argv[1:]
    if not args or args[0] in ("-h", "--help"):
        print("Usage: python compare.py \"product name\"")
        print("       python compare.py \"product name\" --history  (coming in Stub B)")
        sys.exit(0)

    if "--history" in args:
        # Stub B: not yet implemented
        print("--history flag not yet implemented. See Stub B in PRD.md.")
        sys.exit(1)

    product = " ".join(a for a in args if not a.startswith("--"))
    if not product:
        print("Error: no product name given.")
        sys.exit(1)

    compare(product)


if __name__ == "__main__":
    main()
