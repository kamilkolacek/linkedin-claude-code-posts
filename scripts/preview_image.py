"""
Quick preview: render a terminal image from a custom demo string and open it.
Useful for testing image quality before a full agent run.

Usage: python scripts/preview_image.py "compact"
       python scripts/preview_image.py "resume"
       (any command slug from src/commands.py)
"""

import subprocess
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent))
from src.commands import get_command_by_slug
from src.image_renderer import render


def main() -> None:
    slug = sys.argv[1] if len(sys.argv) > 1 else "compact"
    cmd = get_command_by_slug(slug)
    demo = f"$ {cmd.invocation}\n{cmd.example_output}"

    with tempfile.NamedTemporaryFile(suffix=".png", delete=False) as f:
        path = Path(f.name)

    render(demo, path, cmd.name)
    print(f"Rendered: {path}")
    subprocess.run(["open", str(path)], check=False)


if __name__ == "__main__":
    main()
