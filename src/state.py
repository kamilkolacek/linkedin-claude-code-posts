"""Tracks used commands and run history across sessions."""

import json
import os
from datetime import datetime
from typing import Any

STATE_FILE = os.path.join(os.path.dirname(os.path.dirname(__file__)), "state.json")

_EMPTY: dict[str, Any] = {"used_commands": [], "runs": []}


def load() -> dict[str, Any]:
    if not os.path.exists(STATE_FILE):
        return dict(_EMPTY)
    with open(STATE_FILE) as f:
        return json.load(f)


def save(state: dict[str, Any]) -> None:
    with open(STATE_FILE, "w") as f:
        json.dump(state, f, indent=2)


def get_used_slugs() -> list[str]:
    return load().get("used_commands", [])


def record_run(slug: str, post_path: str, image_path: str) -> None:
    state = load()
    if slug not in state["used_commands"]:
        state["used_commands"].append(slug)
    state["runs"].append(
        {
            "date": datetime.now().isoformat(timespec="seconds"),
            "command_slug": slug,
            "post_path": post_path,
            "image_path": image_path,
        }
    )
    save(state)


def reset() -> None:
    save(dict(_EMPTY))
