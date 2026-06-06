# Find Any Deal

**"Find Any Deal"** — a 60-minute workshop by Pandan Labs.

For mixed audiences at open events, meetups, or as a warm-up to any technical session. No coding knowledge assumed. Attendees compare electronics prices across Jarir Bookstore and Amazon Saudi Arabia using Claude — first in the browser, then with a script they build themselves.

What they build: `python compare.py "TP-Link Deco BE65"` → live price table in SAR, stock status, deal alerts. No scraping, no retailer APIs — Claude's built-in web search handles both sites.

---

## Format

| Format | Duration | Who |
|---|---|---|
| Combined | 60 minutes | Any group: demo + build in one session |

---

## What attendees build

`compare.py` — single Python file using Claude API with `web_search`:
- Takes any product name as input
- Searches Jarir Bookstore + Amazon Saudi Arabia live
- Returns a markdown table: price in SAR, stock status, promotions, recommendation
- Stub A: add Noon.com as a third store
- Stub B: save search history with `--history` flag

---

## Repository structure

```
claude-deals-finder/
├── index.html          # Workshop landing page
├── viewer.html         # Markdown renderer (viewer.html?file=...)
├── days/               # 4 facilitation block files
│   ├── block-01-demo.md
│   ├── block-02-spec.md
│   ├── block-03-build.md
│   └── block-04-extend-wrap.md
├── resources/          # Reference materials
└── seed/               # The starter repo attendees clone
    ├── PRD.md          # Spec with 2 stubs
    ├── CLAUDE.md       # Search rules skeleton
    ├── compare.py      # Working v0.1
    └── .claude/commands/
```

---

## Running locally

```bash
git clone https://github.com/thepandanlabs/claude-deals-finder.git
cd claude-deals-finder
python3 -m http.server 8080
# open http://localhost:8080
```

Requires no build step. Tailwind via CDN.

---

## Deploying

See [DEPLOY.md](DEPLOY.md) for the GitHub Pages flow.

Live site: https://thepandanlabs.github.io/claude-deals-finder/

---

## Workshop kit

The `seed/` folder is the starter repo attendees clone. It contains:
- A working `compare.py` (v0.1) using Claude `web_search`
- A PRD with 2 stubs marking what's missing
- A CLAUDE.md skeleton with one pre-filled search rule
- Slash commands: `/plan`, `/implement`, `/verify`, `/prime`

---

From Pandan Labs with ♥
