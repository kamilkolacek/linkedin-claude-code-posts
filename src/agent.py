"""CLI entrypoint. Run: python -m src.agent"""

import os
import sys
from datetime import date
from pathlib import Path

import click
from dotenv import load_dotenv
from rich.console import Console
from typing import Optional

from . import __version__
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
@click.version_option(version=__version__, prog_name="generate-post")
@click.option("--model", default="sonnet", type=click.Choice(["sonnet", "opus"]),
              show_default=True, help="Model to use: sonnet=Sonnet 4.6, opus=Opus 4.8")
@click.option("--command", "command_slug", default=None,
              help="Force a specific command slug instead of auto-selecting.")
@click.option("--dry-run", is_flag=True,
              help="Print the post without saving files or updating state.")
@click.option("--reset", is_flag=True,
              help="Reset used-command state and exit.")
@click.option("--list", "list_commands", is_flag=True,
              help="List all commands with their rank and used status, then exit.")
@click.option("--stats", is_flag=True,
              help="Show run history and exit.")
def cli(model: str, command_slug: Optional[str], dry_run: bool, reset: bool, list_commands: bool, stats: bool) -> None:
    """Generate a LinkedIn post + terminal screenshot for a Claude Code command."""
    if reset:
        state.reset()
        console.print("[green]State reset.[/] All commands available again.")
        return

    if stats:
        data = state.load()
        runs = data.get("runs", [])
        used = data.get("used_commands", [])
        console.print(f"[bold]Total runs:[/] {len(runs)}")
        console.print(f"[bold]Commands used:[/] {len(used)}/{len(cmd_registry.COMMANDS)}")
        if runs:
            console.print(f"[bold]Last run:[/] {runs[-1]['date']}  ({runs[-1]['command_slug']})")
        return

    if list_commands:
        used = state.get_used_slugs()
        from rich.table import Table
        table = Table(title="Claude Code Commands")
        table.add_column("Rank", style="dim")
        table.add_column("Slug")
        table.add_column("Name")
        table.add_column("Category")
        table.add_column("Used", style="dim")
        for c in sorted(cmd_registry.COMMANDS, key=lambda x: x.rank):
            table.add_row(
                str(c.rank), c.slug, c.name, c.category,
                "[green]yes[/]" if c.slug in used else "[dim]no[/]"
            )
        console.print(table)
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

    try:
        post_text, terminal_demo = post_generator.generate(command, model=model_id)
    except post_generator.GenerationError as e:
        console.print(f"[bold red]Generation failed:[/] {e}")
        sys.exit(1)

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
    word_count = len(post_text.split())
    console.print(f"[green]Saved:[/]  {post_path}")
    console.print(f"[green]Image:[/]  {image_path}")
    console.print(f"[dim]Words: {word_count}/220  |  {len(used) + 1}/{len(cmd_registry.COMMANDS)} commands used[/]")


if __name__ == "__main__":
    cli()
