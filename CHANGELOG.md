# Changelog

## 0.1.0 (2026-06-01)

Initial release.

- 20 Claude Code commands ranked by usefulness and productivity impact
- LinkedIn post generation via Anthropic SDK (Sonnet 4.6 / Opus 4.8)
- Prompt caching on system prompt for cost-efficient repeated runs
- macOS-style terminal PNG renderer at 1200x675 (LinkedIn 16:9)
- Session state tracking to rotate through all commands without repeats
- CLI flags: --model, --command, --dry-run, --reset, --list, --stats, --version
- Post formatter enforcing: no em-dashes, no hashtags, 220-word cap
- GitHub Actions CI with import, field validation, renderer, and formatter checks
- Batch render script for all 20 command screenshots
