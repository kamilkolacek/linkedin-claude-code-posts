"""Generates LinkedIn post text + terminal demo via Anthropic SDK with prompt caching."""

import json
import os
from pathlib import Path

import anthropic

from .commands import Command

_SYSTEM_PROMPT_PATH = Path(__file__).parent.parent / "prompts" / "system.txt"
_SYSTEM_PROMPT = _SYSTEM_PROMPT_PATH.read_text()

MODEL_SONNET = "claude-sonnet-4-6"
MODEL_OPUS = "claude-opus-4-8"


class GenerationError(Exception):
    pass


def generate(command: Command, model: str = MODEL_SONNET) -> tuple[str, str]:
    """Return (post_text, terminal_demo) for the given command."""
    client = anthropic.Anthropic(api_key=os.environ["ANTHROPIC_API_KEY"])

    user_message = (
        f"Write a LinkedIn post about this Claude Code command.\n\n"
        f"Command: {command.name}\n"
        f"Category: {command.category}\n"
        f"Description: {command.short_description}\n"
        f"Hook angle: {command.linkedin_hook}\n"
        f"Why it matters: {command.impact_reason}\n"
        f"Example invocation: {command.invocation}\n"
        f"Example output: {command.example_output}\n"
    )
    if command.model_note:
        user_message += f"Model note: {command.model_note}\n"

    response = client.messages.create(
        model=model,
        max_tokens=1024,
        system=[
            {
                "type": "text",
                "text": _SYSTEM_PROMPT,
                "cache_control": {"type": "ephemeral"},
            }
        ],
        messages=[{"role": "user", "content": user_message}],
    )

    raw = response.content[0].text.strip()
    try:
        data = _parse_response(raw)
    except (json.JSONDecodeError, KeyError) as e:
        raise GenerationError(
            f"Model returned malformed JSON. Raw response:\n{raw[:500]}"
        ) from e
    return data["post"], data["terminal_demo"]


def _parse_response(raw: str) -> dict:
    if raw.startswith("```"):
        lines = raw.split("\n")
        inner = lines[1:-1] if lines[-1].strip() == "```" else lines[1:]
        raw = "\n".join(inner)
    data = json.loads(raw)
    if "post" not in data or "terminal_demo" not in data:
        raise KeyError(f"Missing required keys. Got: {list(data.keys())}")
    return data
