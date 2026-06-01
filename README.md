# linkedin-claude-code-posts

An AI agent that generates LinkedIn posts about useful Claude Code commands, complete with a terminal screenshot image.

Each run selects the next highest-ranked, previously unused command, writes a punchy 220-word LinkedIn post (Sonnet 4.6 or Opus 4.8), and renders a macOS-style terminal PNG at 1200x675 — ready to copy and post.

## Setup

```bash
git clone https://github.com/t4hdqm4ckx-cell/linkedin-claude-code-posts
cd linkedin-claude-code-posts
pip install -r requirements.txt
cp .env.example .env
# add your ANTHROPIC_API_KEY to .env
```

## Usage

```bash
# Generate the next post (Sonnet 4.6, auto-selects highest-ranked unused command)
python -m src.agent

# Use Opus 4.8 for higher quality
python -m src.agent --model opus

# Preview without saving
python -m src.agent --dry-run

# Force a specific command
python -m src.agent --command compact

# Reset used-command state to start the rotation over
python -m src.agent --reset
```

Output is saved to `posts/YYYY-MM-DD-<slug>/`:
- `post.txt` — the LinkedIn post text
- `screenshot.png` — terminal image for the post visual

## Commands covered

20 Claude Code commands ranked by real-world usefulness and token efficiency impact, including `/compact`, `--resume`, `/cost`, `/model`, Hooks, MCP servers, `CLAUDE.md`, and more.

## Models

- Default: `claude-sonnet-4-6` — fast and cost-effective for daily use
- `--model opus` upgrades to `claude-opus-4-8` for deeper, higher-quality posts

Prompt caching is enabled on the system prompt, so repeated runs cost significantly less.

## Scripts

```bash
# Re-render all 20 example screenshots
python scripts/batch_render.py

# Quick visual preview of any command's terminal image
python scripts/preview_image.py compact
python scripts/preview_image.py hooks
```

## Example output

Posts are saved to `posts/YYYY-MM-DD-<slug>/post.txt` alongside `screenshot.png`.
Example posts and pre-rendered screenshots for all 20 commands are in `examples/`.
