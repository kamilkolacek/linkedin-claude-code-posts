"""Pre-render example terminal screenshots for the examples/ directory."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent))
from src.image_renderer import render
from src.commands import COMMANDS

DEMOS = {
    "compact": (
        "$ claude\n"
        "> Refactor the auth module to use JWT...\n"
        "[Working...]\n"
        "> /compact\n"
        "Compacting conversation...\n"
        "Summarized 47 messages into 612 tokens.\n"
        "Context window: 8% used  (was 71%)\n"
        "[claude-sonnet-4-6] Ready to continue."
    ),
    "resume": (
        "$ claude --resume\n"
        "Resuming session from 2 hours ago...\n"
        "Last task: Refactoring auth middleware in users/auth.py\n"
        "Restoring context (23 messages)... done.\n"
        "[claude-sonnet-4-6] Context loaded.\n"
        "> Continue the refactor\n"
        "Picking up from auth.py line 142...\n"
        "Found 3 remaining functions to update."
    ),
    "cost": (
        "$ claude\n"
        "> /cost\n"
        "Session token usage:\n"
        "  Input:  42,831 tokens   ($0.13)\n"
        "  Output:  8,204 tokens   ($0.12)\n"
        "  Cache hits: 31,200 tokens  ($0.02)\n"
        "  Total cost this session:  $0.27\n"
        "[claude-sonnet-4-6] Cache saved you ~$0.09"
    ),
}

if __name__ == "__main__":
    out_dir = Path("examples")
    out_dir.mkdir(exist_ok=True)
    slug_to_name = {c.slug: c.name for c in COMMANDS}
    for slug, demo in DEMOS.items():
        path = out_dir / f"{slug}-screenshot.png"
        render(demo, path, slug_to_name.get(slug, slug))
        print(f"Rendered: {path}")
