"""Turn tokens.json into tokens.css, and stop if a color pair is too hard to read.

Run: python3 build_tokens.py
"""
import json
import re
from pathlib import Path

HERE = Path(__file__).parent
TOKENS = json.loads((HERE / "tokens.json").read_text())
DARK = "plainsum.dark"

# text or edge, background, minimum contrast (WCAG 2.2 AA)
PAIRS = [
    ("text", "surface", 4.5), ("text", "surface-sunk", 4.5),
    ("text-quiet", "surface", 4.5), ("text-quiet", "surface-sunk", 4.5),
    ("on-action", "action", 4.5), ("on-action", "action-hover", 4.5),
    ("action", "surface", 4.5), ("action", "surface-sunk", 4.5),
    ("on-highlight", "highlight", 4.5), ("critical", "surface", 4.5),
    ("on-positive", "positive-soft", 4.5), ("on-caution", "caution-soft", 4.5),
    ("on-critical", "critical-soft", 4.5), ("control-edge", "surface", 3),
]


def resolve(value):
    """Follow a reference such as {palette.petrol.700} to its value."""
    match = re.fullmatch(r"\{(.+)\}", str(value))
    if not match:
        return value
    node = TOKENS
    for key in match[1].split("."):
        node = node[key]
    return resolve(node["$value"])


def luminance(hex_color):
    channels = [int(hex_color[i:i + 2], 16) / 255 for i in (1, 3, 5)]
    r, g, b = [c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4 for c in channels]
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


def contrast(one, two):
    high, low = sorted((luminance(one), luminance(two)), reverse=True)
    return (high + 0.05) / (low + 0.05)


colors = TOKENS["color"]
light = {name: resolve(token["$value"]) for name, token in colors.items()}
dark = {name: resolve(token["$extensions"][DARK]) for name, token in colors.items()}

failures = []
for theme, values in (("light", light), ("dark", dark)):
    for front, back, minimum in PAIRS:
        ratio = contrast(values[front], values[back])
        if ratio < minimum:
            failures.append(f"{theme}: {front} on {back} is {ratio:.2f}, needs {minimum}")
if failures:
    raise SystemExit("Contrast check failed\n" + "\n".join(failures))

shared = [f"--{group}-{name}: {token['$value']};"
          for group in ("space", "radius", "text", "motion") for name, token in TOKENS[group].items()]
shared.append(f"--font: {TOKENS['font']['family']['$value']};")
light_css = ["color-scheme: light;"] + [f"--color-{n}: {v};" for n, v in light.items()]
dark_css = ["color-scheme: dark;"] + [f"--color-{n}: {v};" for n, v in dark.items()]


def block(selector, lines, indent=""):
    return f"{indent}{selector} {{\n" + "".join(f"{indent}  {line}\n" for line in lines) + f"{indent}}}\n"


(HERE / "tokens.css").write_text(
    "/* Generated from tokens.json by build_tokens.py. Edit the JSON, not this file. */\n"
    + block(":root", shared + light_css)
    + "@media (prefers-color-scheme: dark) {\n"
    + block(':root:not([data-theme="light"])', dark_css, "  ") + "}\n"
    + block(':root[data-theme="dark"]', dark_css)
)
print(f"tokens.css written. {len(PAIRS) * 2} color pairs passed.")
