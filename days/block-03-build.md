# Block 3 — Build with Claude Code

**Time:** 00:25 – 00:50
**Goal:** Claude Code writes `compare.py`. Attendees run it with a real product and see a live result.

<!-- participant-start -->
## Block 3 — What to do

1. Open a terminal and navigate to `claude-deals-finder/seed/`.
2. Run `claude` to open Claude Code in that folder.
3. Enter Plan Mode: press **Shift+Tab twice** — the prompt should show `[Plan Mode]`.
4. Type exactly: `/plan Build the compare.py script as described in PRD.md. Use claude-haiku-4-5 with the web_search tool.`
5. Read the plan that appears. Press **Enter** to approve it.
6. Exit Plan Mode: press **Shift+Tab** once, then type `/implement` and press Enter.
7. When Claude Code finishes, run: `python compare.py "iPad Air M2"`
<!-- participant-end -->

---

## What happens in this block

| Time | What you do |
|------|-------------|
| 00:25 – 00:28 | Show your terminal setup on the projector. Navigate to `seed/`, run `claude`. |
| 00:28 – 00:33 | Enter Plan Mode, paste the `/plan` command, read the plan aloud. |
| 00:33 – 00:35 | Approve the plan. Exit Plan Mode. Type `/implement`. |
| 00:35 – 00:43 | Claude Code writes the file. Circulate the room while it runs on attendee laptops. |
| 00:43 – 00:48 | Everyone runs `python compare.py "iPad Air M2"`. Help anyone who hits errors. |
| 00:48 – 00:50 | Call out one result from the room. Bridge to Block 4. |

---

## Plan Mode — what it is and why it matters

Before you enter the command, explain Plan Mode in two sentences:

> "Plan Mode is a safety switch. In Plan Mode, Claude can think and write a plan, but it cannot touch any files. You read the plan, you say yes or no, and only then does it write code. This is how you stay in control of something that moves fast."

The keyboard shortcut is Shift+Tab twice. Some laptops intercept Tab shortcuts — if Plan Mode isn't activating, try `claude --plan` at the shell instead.

---

## The plan command — paste this verbatim

```
/plan Build the compare.py script as described in PRD.md. Use claude-haiku-4-5 with the web_search tool.
```

What a good plan looks like:
- Reads PRD.md and CLAUDE.md first
- Lists the exact functions it will write
- Names the Anthropic API calls it will make
- States what the output format will be
- Flags any assumptions it's making

If the plan lists something that contradicts PRD.md, this is the moment to catch it. Tell Claude in the same chat:

> "The plan says X. PRD.md says Y. Use Y."

Then re-approve.

---

## What `compare.py` does when it's done

The finished script:
1. Takes a product name as a command-line argument: `python compare.py "product name"`
2. Calls the Claude API using the `claude-haiku-4-5-20251001` model
3. Passes the `web_search` built-in tool so Claude can search Jarir and Amazon.sa live
4. Streams the comparison table to the terminal as Claude generates it
5. Exits cleanly with no leftover files or API state

No scraping, no BeautifulSoup, no Selenium. Claude's web_search handles the retrieval and respects `robots.txt`. The script is ~50 lines of Python.

---

## Circulating the room — what to look for

**API key not set** — the most common failure. The error looks like:
```
anthropic.AuthenticationError: No API key provided.
```
Fix: `export ANTHROPIC_API_KEY=sk-ant-...` in the same terminal session, then re-run.

**Python version too old** — requires Python 3.11 or later. Check with `python --version`. If it shows 3.9 or 3.10, ask them to use the workshop VM or pair with a neighbor.

**`/implement` produces a file that doesn't run** — this is rare if ANTHROPIC_API_KEY is set and PRD.md is unmodified. Before debugging the code, check the key first.

**Plan Mode didn't activate** — Shift+Tab is intercepted by some terminal emulators. Alternative: start Claude Code with `claude --plan-mode` from the shell.

---

## Narrating the live result

When the first table appears on your projector:

> "That's the script running. It's calling Claude with web_search, Claude is searching both stores right now, and it's streaming the table back as it finds the data. The product name is the only thing that changes between runs. Same command for any product you want to check."

Ask the room:

> "Who got a result? What product did you test? What was the price difference?"

Pick one answer. Read the table aloud. Move to Block 4.

---

## Common questions

**Q: Why claude-haiku-4-5 and not a larger model?**
Haiku is fast and cheap for search-and-format tasks. The complexity here is in the web search and table formatting, not in reasoning. Using a larger model adds cost and latency without improving the output.

**Q: Does web_search cost extra?**
It's included in the API call pricing — you pay for the tokens, same as any call. There's no separate search fee.

**Q: Can I use this for any country, not just Saudi Arabia?**
Yes. The prompt inside `compare.py` targets Saudi stores. Change the store names and domains in the prompt, and it works for any market. That's a natural extension — it's not in the stubs, but it's a 5-minute edit.

**Q: What if two people in the room search the same product at the same time?**
No collision — each call is independent. Different terminal, different API call, same result.

---

[← Back to home](../index.html)
