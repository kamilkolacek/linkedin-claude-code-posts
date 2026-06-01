"""CLI entrypoint. Run: python -m src.agent"""

import os
import sys
from datetime import date
from pathlib import Path

import click
from dotenv import load_dotenv
from rich.console import Console
from rich.panel import Panel
from rich.text import Text

from . import commands as cmd_registry
from . import formatter, image_renderer, post_generator, state

load_dotenv()
console = Console()


def _require_api_key() -> None:
    if not os.environ.get("ANTHROPIC_API_KEY"):
        console.print("[bold red]Error:[/] ANTHROPIC_API_KEY not set. Copy .env.example to .env and add your key.")
        sys.exit(1)


def _output_dir(slug: str) -> Path:
    today = date.today().isoformat()
    return Path("posts") / f"{today}-{slug}"


@click.command()
@click.option("--model", default="sonnet", type=click.Choice(["sonnet", "opus"]),
              show_default=True, help="Model to use: sonnet=Sonnet 4.6, opus=Opus 4.8")
@click.option("--command", "command_slug", default=None,
              help="Force a specific command slug instead of auto-selecting.")
@click.option("--dry-run", is_flag=True,
              help="Print the post without saving files or updating state.")
@click.option("--reset", is_flag=True,
              help="Reset used-command state and exit.")
def cli(model: str, command_slug: str | None, dry_run: bool, reset: bool) -> None:
    """Generate a LinkedIn post + terminal screenshot for a Claude Code command."""
    if reset:
        state.reset()
        console.print("[green]State reset.[/] All commands available again.")
        return

    _require_api_key()

    model_id = post_generator.MODEL_OPUS if model == "opus" else post_generator.MODEL_SONNET
    console.print(f"[dim]Model:[/] {model_id}")

    used = state.get_used_slugs()

    if command_slug:
        command = cmd_registry.get_command_by_slug(command_slug)
    else:
        try:
            command = cmd_registry.get_next_command(used)
        except ValueError as e:
            console.print(f"[bold red]{e}[/]")
            sys.exit(1)

    console.print(f"[dim]Command:[/] [bold]{command.name}[/] (rank {command.rank}, category: {command.category})")
    console.print("[dim]Generating post...[/]")

    post_text, terminal_demo = post_generator.generate(command, model=model_id)

    post_text, warnings = formatter.validate_and_clean(post_text)
    for w in warnings:
        console.print(f"[yellow]Warning:[/] {w}")

    out_dir = _output_dir(command.slug)
    post_path = out_dir / "post.txt"
    image_path = out_dir / "screenshot.png"

    if dry_run:
        console.print(Panel(Text(post_text), title="[bold]LinkedIn Post[/] (dry run)", border_style="yellow"))
        console.print(Panel(Text(terminal_demo), title="[bold]Terminal Demo[/]", border_style="dim"))
        return

    console.print("[dim]Rendering terminal screenshot...[/]")
    image_renderer.render(terminal_demo, image_path, command.name)

    out_dir.mkdir(parents=True, exist_ok=True)
    post_path.write_text(post_text)

    state.record_run(command.slug, str(post_path), str(image_path))

    console.print(Panel(Text(post_text), title=f"[bold]{command.name}[/]", border_style="green"))
    console.print(f"[green]Saved:[/]  {post_path}")
    console.print(f"[green]Image:[/]  {image_path}")
    console.print(f"[dim]{len(used) + 1}/{len(cmd_registry.COMMANDS)} commands used[/]")


if __name__ == "__main__":
    cli()
