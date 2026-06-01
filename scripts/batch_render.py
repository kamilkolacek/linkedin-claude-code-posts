"""
Render terminal screenshots for all registered commands using their example_output fields.
Writes to examples/<slug>-screenshot.png.
Run: python scripts/batch_render.py
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent))
from src.commands import COMMANDS
from src.image_renderer import render


def main() -> None:
    out_dir = Path("examples")
    out_dir.mkdir(exist_ok=True)
    for cmd in sorted(COMMANDS, key=lambda c: c.rank):
        terminal_demo = f"$ {cmd.invocation}\n{cmd.example_output}"
        path = out_dir / f"{cmd.slug}-screenshot.png"
        render(terminal_demo, path, cmd.name)
        print(f"[{cmd.rank:02d}] {cmd.slug:<30} -> {path}")
    print(f"\nDone. Rendered {len(COMMANDS)} screenshots.")


if __name__ == "__main__":
    main()
