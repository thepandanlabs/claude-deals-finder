# Facilitator Notes — Find Any Deal

For anyone running the "Find Any Deal" workshop. Read before you facilitate.

---

## Pre-session checklist

Run through this 30 minutes before doors open.

- [ ] `claude.ai` loads in your browser and you're logged into a Pro account (web_search requires Pro)
- [ ] Your terminal has `ANTHROPIC_API_KEY` set — run `echo $ANTHROPIC_API_KEY` and confirm it starts with `sk-ant-`
- [ ] `python --version` returns 3.11 or later on your demo machine
- [ ] `pip install anthropic` has been run in the `seed/` environment
- [ ] The `seed/PRD.md` and `seed/CLAUDE.md` files are present and unmodified
- [ ] You have done a dry run of `python compare.py "TP-Link Deco BE65"` and it produced a table
- [ ] The projector is showing your browser and terminal — not a slide deck
- [ ] You have a mobile hotspot ready if the venue wifi is slow

---

## Handling a slow web_search response during the live demo

The Block 1 demo lives and dies on pace. If Claude's web_search stalls beyond 45 seconds:

1. Say: *"Sometimes web_search takes a moment on a busy network — this is real search, not cached data."* Keep it calm.
2. If it exceeds 90 seconds, close the tab and open the fallback (see below). Do not apologize further.
3. If it completes but with partial data (one store missing), say: *"Jarir loaded, Amazon.sa is intermittent today — you can see the structure works. In the script we built, you'd re-run and it retries automatically."*

Do not let a slow response derail the block. The demo is proof of concept, not a production SLA.

---

## Fallback if claude.ai is down

This happens. Have the Claude Code CLI ready as a fallback before the session. Run this from the terminal:

```bash
claude "You are a shopping assistant for Saudi Arabia. Search jarir.com/sa-en and amazon.sa for the TP-Link Deco BE65 mesh wifi system. Return a comparison table with current SAR prices, stock status, and a recommendation. Give real prices."
```

The output is less formatted than the chat UI but it demonstrates the same capability. Say:

> "The website is having a moment — here's the same thing from the command line. This is actually closer to what we're building today."

It recovers the demo and previews Block 3 at the same time.

---

## Adapting for a non-technical room

If the room has zero developers — no one has used a terminal, no one knows what Python is:

- **Block 1:** Run as written. The chat demo needs no technical background.
- **Block 2:** Spend the full 10 minutes on PRD.md and CLAUDE.md. Skip the stub choice — just tell them they'll extend the tool. Let the rule-writing discussion run long; this is where non-technical attendees engage most.
- **Block 3:** Pair them up — one person drives the terminal, one reads the plan and describes the stub. Do not expect solo terminal work from people who've never used one. That's fine. The pair sees the workflow; both learn.
- **Block 4:** Focus on the close and the use cases rather than getting everyone's stub to run. End on time.

The session still works. The output they care about is the chat demo from Block 1 and the idea that the script exists. They don't need to have run it themselves to leave with a concrete next step.

---

## Adapting for a room with some developers

If a third or more of the room codes for a living:

- They will finish Block 3 early. Have a stretch goal ready: *"Add `--stores` as a CLI argument so you can pass any combination of stores."* That's a 15-minute extension that keeps them busy while others catch up.
- They will ask about error handling, retries, and rate limits during Block 3. Keep answers short: *"PRD.md v0.2 covers that — today we're on v0.1."*
- They may want to read `compare.py` before running it. Let them — two minutes, not more.
- Don't let developer questions slow the room. Offer to stay after for deeper questions.

---

## Tips for the CLAUDE.md rule-writing section

This is the most valuable 5 minutes in the session for non-technical attendees. Don't rush it.

Good prompts to unstick people who are staring at a blank line:

- *"What's one thing this tool should never do?"*
- *"What would make the output useless to you?"*
- *"If Claude gave you a price in USD instead of SAR, what rule would have prevented that?"*

Common weak rules and how to sharpen them:

| What they write | Why it's weak | Sharper version |
|-----------------|---------------|-----------------|
| "Be accurate" | Unmeasurable | "If you cannot confirm a price from the store's own page, say 'price unconfirmed' instead of guessing" |
| "Be fast" | Claude doesn't control latency | "Do not retry a failed search more than once" |
| "Be helpful" | Already the default | "Always include the direct product URL from each store" |

The goal is one rule that Claude can actually act on. If attendees leave with that, the exercise worked.

---

## Three common failure modes + fixes

### 1. API key not set

**Symptom:**
```
anthropic.AuthenticationError: No API key provided. Set the ANTHROPIC_API_KEY environment variable.
```

**Fix:**
```bash
export ANTHROPIC_API_KEY=sk-ant-YOUR-KEY-HERE
```
Run this in the same terminal session that runs `python compare.py`. Opening a new terminal loses the variable unless it's in `.zshrc` / `.bashrc`.

If attendees are on Windows and using Command Prompt instead of a bash shell:
```cmd
set ANTHROPIC_API_KEY=sk-ant-YOUR-KEY-HERE
```

### 2. Python version too old

**Symptom:**
```
SyntaxError: ...
```
or
```
ImportError: cannot import name 'TypeAlias' from 'typing'
```

**Check:**
```bash
python --version
```

**Fix:** The workshop requires Python 3.11+. Options in order of speed:
1. Pair with a neighbor who has 3.11+
2. Use `python3.11` explicitly if multiple versions are installed: `python3.11 compare.py "product"`
3. Use the workshop VM (if provided)

Do not spend more than 2 minutes on a Python version problem during the session. Pair them and move on.

### 3. Jarir loads slowly in web_search

**Symptom:** The comparison table appears but the Jarir column says "price unavailable" or is missing entirely. Amazon.sa column is fine.

**Why it happens:** Jarir's site is occasionally slow to respond to search queries during peak hours. Claude's web_search times out on the individual page load.

**Fix:** Tell the attendee to re-run with a retry instruction:
```bash
python compare.py "TP-Link Deco BE65"
```
If it fails twice, add this to the prompt inside `compare.py`:
```
If Jarir's price is unavailable, note "currently unavailable on Jarir" rather than omitting the row.
```
This is a good live example of how a CLAUDE.md rule prevents a silent failure. Use it as a teaching moment if time allows.

---

[← Back to home](../index.html)
