# Block 2 — Write the Spec

**Time:** 00:15 – 00:25
**Goal:** Attendees read the PRD and add one rule to CLAUDE.md. They understand what they're building before they build it.

<!-- participant-start -->
## Block 2 — What to do

1. Open `seed/PRD.md` — read the **What it does** section and the two stubs at the bottom.
2. Open `seed/CLAUDE.md` — read the one pre-filled rule.
3. Pick one of the blank rule slots (Rule 2) and write your own rule in plain English.
4. Tell the person next to you what rule you wrote and why.
5. Decide which stub you're building in Block 3: Stub A (add Noon.com) or Stub B (search history).
<!-- participant-end -->

---

## What happens in this block

| Time | What you do |
|------|-------------|
| 00:15 – 00:18 | Walk the room through PRD.md — read it aloud, stop at each section. |
| 00:18 – 00:23 | Attendees write their CLAUDE.md rule. Circulate and read them. |
| 00:23 – 00:25 | Quick show of hands: Stub A vs Stub B. Bridge to Block 3. |

---

## Walking PRD.md (say this)

Open your own copy on the projector. Read each section heading, then explain it in one sentence:

> "What it does — one-sentence summary of the tool's job. This is the contract. If the tool does this and nothing else, it's a success."

> "What it does not do — these are the guardrails. Claude will try to do more than you asked. This section tells it where to stop."

> "Acceptance criteria v0.1 — three things that must be true before we call Block 3 done. The first: it runs without crashing. The second: it prints a table with Jarir and Amazon.sa. The third: the prices are in SAR."

> "Stubs — two extensions we didn't build yet. You'll pick one in Block 4. For now, just know they exist."

Spend 90 seconds on this. Don't over-explain. The PRD is short on purpose.

---

## Walking CLAUDE.md (say this)

> "CLAUDE.md is a plain-text instruction file that lives next to the code. Every time Claude Code starts a task in this folder, it reads this file first. Think of it as the house rules you post on the wall before a guest comes to stay."

> "The pre-filled rule says: always output prices in SAR, never in USD. That's it. One sentence. Unambiguous. This is what a good rule looks like."

---

## The rule-writing exercise

Give the room five minutes. Walk around. Read what people write. The ones worth calling out to the full group:

- "Never compare products across different categories" — this prevents Claude from deciding a router and a phone are comparable just because they share a brand.
- "Always include the product URL from the store" — makes the output actionable.
- "Flag if the price looks suspiciously low (more than 40% below market)" — teaches Claude to add a sanity check.

If someone writes something vague like "be accurate" — help them sharpen it:

> "Accurate is what we want. But Claude doesn't know what accurate means for prices. Tell it *how* to check accuracy — or what to do when it's uncertain."

---

## Common questions

**Q: Does CLAUDE.md work like a system prompt?**
Exactly like that, except it's a file in your project folder instead of something you type in a chat box. Claude Code reads it automatically every session. You write it once; it applies every time.

**Q: Can I write multiple rules?**
Yes. The file can have ten rules. For this session write one so you can finish in the time box. More is not better — more specific is better.

**Q: What happens if my rule conflicts with what's in PRD.md?**
CLAUDE.md wins on style and format. PRD.md wins on features and acceptance criteria. If they genuinely conflict, Claude will ask you to clarify. That's the right behavior — it means the spec is ambiguous and you need to fix it.

**Q: Do I need to know Python to write a useful rule?**
No. Rules are in plain English. "Output a plain text table, not HTML" is a valid rule. "Use f-strings for string formatting" is also valid but only matters if you know Python. Both work.

---

[← Back to home](../index.html)
