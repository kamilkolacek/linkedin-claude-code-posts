"""
Renders a macOS-style terminal screenshot of a Claude Code session as a PNG.
LinkedIn-optimized: 1200x675 (16:9).
"""

from __future__ import annotations

from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter, ImageFont

# --- Dimensions and layout ---
IMG_W, IMG_H = 1200, 675
CHROME_H = 44
PADDING = 36
LINE_H = 28
FONT_SIZE = 20
TITLE_FONT_SIZE = 13

# --- Colors (VS Code Dark+ inspired) ---
BG_CHROME = "#2D2D2D"
BG_TERM = "#1E1E1E"
BG_SIDEBAR = "#252526"
TEXT_NORMAL = "#D4D4D4"
TEXT_PROMPT = "#569CD6"
TEXT_CMD = "#4EC9B0"
TEXT_OUTPUT = "#9CDCFE"
TEXT_DIM = "#858585"
TEXT_SUCCESS = "#4EC9B0"
TEXT_TITLE = "#CCCCCC"

DOT_RED = "#FF5F57"
DOT_YELLOW = "#FFBD2E"
DOT_GREEN = "#28C840"

ACCENT_COLOR = "#D97757"


def _load_font(size: int) -> ImageFont.FreeTypeFont | ImageFont.ImageFont:
    candidates = [
        "/System/Library/Fonts/Menlo.ttc",
        "/System/Library/Fonts/Monaco.dfont",
        "/Library/Fonts/JetBrainsMono-Regular.ttf",
        "/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf",
    ]
    for path in candidates:
        try:
            return ImageFont.truetype(path, size)
        except (IOError, OSError):
            continue
    return ImageFont.load_default()


def _token_colorize(line: str) -> list[tuple[str, str]]:
    line = line.rstrip()
    if line.startswith("$") or line.startswith(">"):
        prefix, rest = line[0], line[1:]
        return [(prefix, TEXT_DIM), (rest, TEXT_CMD)]
    if line.startswith("[") and "]" in line:
        bracket_end = line.index("]") + 1
        return [(line[:bracket_end], TEXT_DIM), (line[bracket_end:], TEXT_OUTPUT)]
    if any(kw in line.lower() for kw in ("done", "ready", "success", "passed", "ok")):
        return [(line, TEXT_SUCCESS)]
    if any(kw in line.lower() for kw in ("error", "failed", "warning")):
        return [(line, "#F44747")]
    if ":" in line and not line.startswith(" "):
        idx = line.index(":") + 1
        return [(line[:idx], TEXT_DIM), (line[idx:], TEXT_OUTPUT)]
    if line.startswith("  ") or line.startswith("\t"):
        return [(line, TEXT_DIM)]
    return [(line, TEXT_NORMAL)]


def _draw_shadow(draw: ImageDraw.ImageDraw, rect: tuple, radius: int = 8, color: str = "#000000") -> None:
    x0, y0, x1, y1 = rect
    for i in range(radius, 0, -1):
        alpha = int(80 * (1 - i / radius))
        draw.rounded_rectangle(
            [x0 + i, y0 + i, x1 + i, y1 + i],
            radius=4,
            fill=color + f"{alpha:02x}",
        )


def render(terminal_demo: str, output_path: Path, command_name: str) -> None:
    img = Image.new("RGB", (IMG_W, IMG_H), "#121212")
    draw = ImageDraw.Draw(img)

    font = _load_font(FONT_SIZE)
    title_font = _load_font(TITLE_FONT_SIZE)
    label_font = _load_font(FONT_SIZE - 2)
    gutter_font = _load_font(FONT_SIZE - 6)

    # Background gradient effect (subtle)
    for y in range(IMG_H):
        shade = int(18 + (y / IMG_H) * 8)
        draw.line([(0, y), (IMG_W, y)], fill=f"#{shade:02x}{shade:02x}{shade:02x}")

    # Accent left border
    draw.rectangle([0, 0, 4, IMG_H], fill=ACCENT_COLOR)

    # Title bar chrome
    draw.rectangle([4, 0, IMG_W, CHROME_H], fill=BG_CHROME)

    # Traffic light dots
    for i, color in enumerate([DOT_RED, DOT_YELLOW, DOT_GREEN]):
        cx = 24 + i * 22
        cy = CHROME_H // 2
        draw.ellipse([cx - 6, cy - 6, cx + 6, cy + 6], fill=color)

    # Title text
    title_text = f"Claude Code  ·  {command_name}"
    draw.text((IMG_W // 2, CHROME_H // 2), title_text, font=title_font,
              fill=TEXT_TITLE, anchor="mm")

    # Terminal background
    draw.rectangle([4, CHROME_H, IMG_W, IMG_H], fill=BG_TERM)

    # Sidebar strip
    draw.rectangle([4, CHROME_H, 56, IMG_H], fill=BG_SIDEBAR)

    # Parse lines
    lines = terminal_demo.strip().split("\n")
    max_lines = (IMG_H - CHROME_H - PADDING * 2) // LINE_H

    # Gutter line numbers
    for i, _ in enumerate(lines[:max_lines]):
        line_y = CHROME_H + PADDING + i * LINE_H + 3
        draw.text((30, line_y), str(i + 1), font=gutter_font, fill="#3E3E3E", anchor="mm")

    # Terminal text
    text_x = 72
    y = CHROME_H + PADDING

    for line in lines[:max_lines]:
        segments = _token_colorize(line)
        x = text_x
        for seg_text, seg_color in segments:
            draw.text((x, y), seg_text, font=font, fill=seg_color)
            bbox = draw.textbbox((x, y), seg_text, font=font)
            x += bbox[2] - bbox[0]
        y += LINE_H

    # Blinking cursor
    draw.rectangle([text_x, y + 4, text_x + 10, y + LINE_H - 2], fill=TEXT_PROMPT)

    # Bottom brand bar
    bar_h = 36
    draw.rectangle([0, IMG_H - bar_h, IMG_W, IMG_H], fill=BG_CHROME)
    draw.rectangle([0, IMG_H - bar_h, 4, IMG_H], fill=ACCENT_COLOR)
    brand_text = "Claude Code  |  claude.ai/code"
    draw.text((IMG_W - PADDING, IMG_H - bar_h // 2), brand_text,
              font=label_font, fill=TEXT_DIM, anchor="rm")

    output_path.parent.mkdir(parents=True, exist_ok=True)
    img.save(str(output_path), "PNG", optimize=True)
