# Block 1 — The Live Demo

**Time:** 00:00 – 00:15
**Goal:** Show the room what Claude can do with a real Saudi shopping question. Zero code, maximum reaction.

<!-- participant-start -->
## Block 1 — What to do

Watch. This block is the facilitator's — no setup yet.

1. Note the exact question the facilitator pastes into Claude.
2. Watch the clock — how many seconds until the answer arrives?
3. Look at the answer: does it have a price, a stock status, a deal?
4. Write down one product you'd want to try this with before the session ends.
5. If the price looks wrong to you — say so out loud.
<!-- participant-end -->

---

## What happens in this block

| Time | What you do |
|------|-------------|
| 00:00 – 00:03 | People settle. Open `claude.ai` in the browser, full-screen. No preamble. |
| 00:03 – 00:08 | Paste the prompt live. Narrate what Claude is doing while it streams. |
| 00:08 – 00:13 | Walk the output. Point at each column of the table explicitly. |
| 00:13 – 00:15 | Bridge to what comes next. |

---

## The prompt — paste this verbatim

Open `claude.ai` in a browser tab. Start a new conversation. Paste exactly:

```
You're a shopping assistant for Saudi Arabia. I want to buy a TP-Link Deco BE65 mesh wifi system.

Search Jarir Bookstore (jarir.com/sa-en) and Amazon Saudi Arabia (amazon.sa) right now and tell me:
- Current price in SAR at each store
- Whether it's in stock
- Any active promotions or bundle deals
- Which store is the better buy today and why

Format as a comparison table. Give me real prices — don't tell me to check the website.
```

Hit Enter. Do not talk while it runs.

---

## Narrating the output

The table takes roughly 20 seconds. While Claude streams, say nothing. Let the silence work. When the table appears:

> "Look at what just happened. No API key. No code. No scraping. Claude searched both stores, pulled live data, and formatted a comparison. That took less time than it takes to open a second browser tab."

Walk each column:

> "Price — in SAR, both stores, side by side. Stock status — it checked that too. Promotions — if there's a deal running, it found it. Recommendation — it picked a winner and said why."

Then pause. Let someone in the room react before you continue.

---

## The bridge

> "This is useful. It answers the question. But you had to come to claude.ai, type the prompt, read the answer, then go buy. What if this ran automatically — any product, one command, from your terminal? That's what we're building today. The chat tab does it once. The script does it every time."

---

## Common questions

**Q: What if Claude gets the price wrong?**
Verify on the store's website before you buy. This is a starting point, not a receipt. Claude's web search is current, but prices update by the minute — treat the output as a strong indicator, not a guarantee.

**Q: Does this work for other Saudi stores?**
Yes. Noon, Extra, Sharaf DG all work. The prompt structure is the same — swap the store name and domain. We're using Jarir and Amazon.sa today because everyone in the room has used at least one of them.

**Q: Is Claude actually browsing the web or just guessing?**
It's using a built-in web search tool — real searches, real pages, not training data. The model was trained on data up to a cutoff date; the web_search tool is what makes the price current.

**Q: Can I ask about categories instead of a specific product?**
Yes — "best mesh wifi under 500 SAR" works. We use an exact product name today so everyone sees the same output and can compare.

---

[← Back to home](../index.html)
