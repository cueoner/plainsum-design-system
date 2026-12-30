# Plainsum design system

A small design system for screens where people weigh up a financial decision. It includes design tokens, light and dark themes, and six accessible components.

Plainsum is a fictional brand made for this portfolio project.

## Principles

- **Plain before clever.** Labels say what things are, and errors say how to fix them.
- **Compare fairly.** Every plan shows the same facts in the same order.
- **Never color alone.** Each status has a word and an icon.

## Components

Button, money field, stepper, status, notice and plan choice.

## See it

[Open the live version](https://cueoner.github.io/plainsum-design-system/), or open `index.html` in a browser.

## Files

| File | What it holds |
|---|---|
| `tokens.json` | Color, space, type and radius. Edit this one. |
| `tokens.css` | CSS variables generated from the JSON |
| `components.css`, `components.js` | The six components |
| `index.html`, `docs.css`, `docs.js` | The documentation page |

## Changing a token

Edit `tokens.json`, then run:

```bash
python3 build_tokens.py
```

The script checks 14 color pairs in both themes against WCAG 2.2 AA contrast. If one is too hard to read, it stops and names the pair.

Built with HTML, CSS, JavaScript and Python, with help from Claude.
