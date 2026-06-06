# Block 4 — Extend + Wrap

**Time:** 00:50 – 01:00
**Goal:** Everyone picks a stub, sees what adding one more feature looks like, and leaves with a concrete next step.

<!-- participant-start -->
## Block 4 — What to do

1. Pick one stub from `PRD.md`:
   - **Stub A:** Add Noon.com as a third store to the comparison
   - **Stub B:** Save search history to `searches.json` with a `--history` flag
2. In Claude Code (still open from Block 3), type your stub request in plain English:
   - Stub A: `Implement Stub A: add Noon.com to the comparison alongside Jarir and Amazon.sa`
   - Stub B: `Implement Stub B: save each search to searches.json with timestamp, product name, and result`
3. Type `/implement` and press Enter.
4. When it finishes, test it: `python compare.py "Sony WH-1000XM5"`
5. If you chose Stub B, also run: `python compare.py --history` to see the saved log.
<!-- participant-end -->

---

## What happens in this block

| Time | What you do |
|------|-------------|
| 00:50 – 00:52 | Tell the room to pick a stub. Give them 30 seconds to decide. |
| 00:52 – 00:56 | Attendees describe the stub and run `/implement`. Circulate. |
| 00:56 – 00:57 | Call time. Start the wrap regardless of where people are. |
| 00:57 – 01:00 | The close. Read it, then stop. |

---

## Why stubs matter — say this before they start

> "You built the core tool in 25 minutes. The stubs are the next 25 minutes of the same process — same spec, same workflow, different feature. You don't redesign the whole thing. You describe the change, approve the plan, and run. That's the compounding part. The first feature is slow because you're learning the workflow. Every feature after that is fast because the workflow is the same."

---

## Circulating during stub implementation

**Stub A — Noon.com:** The implementation is usually one additional search instruction in the prompt Claude sends, and one extra column in the output table. If the result only shows two columns instead of three, the attendee's description was too vague. Ask them to be more specific:

> "Tell Claude: 'Add a Noon.com column between Jarir and Amazon.sa. Include the Noon price in SAR and stock status.'"

**Stub B — search history:** The implementation adds a `--history` argument to `argparse` and writes a JSON record after each successful search. If the file isn't being created, check whether Claude wrote to the right directory. It should write `searches.json` next to `compare.py`.

---

## The wrap — start at 00:57, not before, not after

Go around the room fast:

> "One product — what would you search first when you get home?"

Take three or four answers. Read them back. Then:

> "You came in with a WhatsApp screenshot. You're leaving with a tool that finds any deal, for any product, on command. The chat tab does it once. The script does it every time. From Pandan Labs — go find a deal."

Stop. Don't add to it.

---

## What to share in the group chat after the session

- The `seed/` repo link (GitHub)
- The Anthropic API key signup link: `console.anthropic.com`
- The `resources/facilitator-notes.md` link for anyone who wants to run this themselves
- One screenshot of the best price comparison table from today's room

---

## Common questions at close

**Q: Where do I get an API key to keep using this?**
`console.anthropic.com` — sign up, go to API Keys, create one. Free tier gives you enough credits to run dozens of searches.

**Q: Can I deploy this so my team uses it without installing Python?**
Yes — wrap it in a small FastAPI endpoint and deploy to Railway or Render. That's a two-hour project using the same workflow you just practised.

**Q: Should I put my API key in the script?**
Never in the script. Always in an environment variable: `export ANTHROPIC_API_KEY=...`. Add `ANTHROPIC_API_KEY` to `.gitignore` if you use a `.env` file.

**Q: What's the cost per search?**
A single `compare.py` run with `claude-haiku-4-5` costs roughly $0.002–0.005 depending on how long the response is. Under one halala per search.

---

*From Pandan Labs with ♥*

[← Back to home](../index.html)
