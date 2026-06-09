# Prerequisites

**Read this before you arrive. Plan 20 minutes of setup at home.**

Two things you need before walking in. Both are free to try, one requires a paid plan.

## 1. An Anthropic API key

You do not need a subscription. An API key from `console.anthropic.com` is enough. Cost: ~SAR 0.40 per session.

- Go to `console.anthropic.com` → sign up → **API Keys** → **Create key**
- Add $5 minimum credit (covers 25+ sessions)
- Set it in your terminal: `export ANTHROPIC_API_KEY=sk-ant-...`

If you already have Claude Pro, you can use your existing account instead. [Free and zero-cost options are also available](free-options.md) — including OpenRouter and Gemini CLI.

For Saudi Arabia: Anthropic officially supports KSA for both Claude.ai and the API. No VPN needed.

## 2. Python 3.11 or higher + uv

Check what you have:

```bash
python --version   # or: python3 --version
```

If below 3.11, install from [python.org](https://www.python.org/downloads/) or via Homebrew (`brew install python@3.12`).

Install uv (the fast Python package manager):

```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
```

## 3. Claude Code (for Block 3)

If you want to participate in the build section:

```bash
curl -fsSL https://claude.ai/install.sh | bash
claude --version   # verify it works
```

Claude Code is included with Claude Pro at no extra cost.

## 4. The seed repo cloned

```bash
git clone https://github.com/thepandanlabs/claude-deals-finder.git
cd claude-deals-finder/seed
uv pip install anthropic
python compare.py "TP-Link Deco BE65"
```

The last command should return a live price comparison. If it does, you're ready.

## Day-of

- Arrive at 100% battery
- Have mobile hotspot ready — coffee-shop Wi-Fi is the most common failure mode
- If `compare.py` throws an error, run it again with `ANTHROPIC_API_KEY` set and the exact error pasted to the facilitator

[← Back to home](../index.html)
