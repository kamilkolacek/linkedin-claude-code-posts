# Instructions: LinkedIn Claude Code Posts

## Prerequisites

- Python 3.9+
- [Claude Code](https://docs.claude.com/en/docs/claude-code/overview)
- An Anthropic API key
- Git

All data in this repo is synthetic. No real company or personal data is needed.

## Setup and run

```bash
git clone https://github.com/kamilkolacek/linkedin-claude-code-posts.git
cd linkedin-claude-code-posts
pip install -r requirements.txt
cp .env.example .env   # add ANTHROPIC_API_KEY
python -m src.agent --dry-run   # preview without saving
python -m src.agent             # generate the next post
```

Options: `--model opus`, `--command <slug>`, `--list`, `--stats`, `--reset`. Output location is set in `src/agent.py` (see `README.md`).


Never commit `.env`. It is git-ignored.

## Troubleshooting

- Read `README.md` for the architecture and sample outputs, and `CLAUDE.md` for the rules Claude Code follows in this repo.
- Read `HUMAN_IN_THE_LOOP.md` before connecting this agent to real data or external systems.

## License

MIT. See `LICENSE`.
