"""Draw the README's titles in the same type and green as "Sebastiano" in the card.

GitHub does not allow colours in Markdown text, so each title is a small SVG, dark and light.

Usage: python tools/make_titles.py assets/titles
"""
import html
import os
import sys

out = sys.argv[1]
ACCENT = {"dark": "#7ee787", "light": "#1a7f37"}  # as in make_card.py
MONO = "ui-monospace, SFMono-Regular, 'SF Mono', Menlo, Consolas, 'Liberation Mono', monospace"
SECTIONS = ["now", "focus", "research", "projects", "toolbox", "education"]
GROUPS = ["csi srl", "linea impianti srl", "e-commerce", "companies & products", "websites", "apps",
          "unibz research", "personal projects", "in staging"]

os.makedirs(out, exist_ok=True)
for size, titles in ((26, SECTIONS), (19, GROUPS)):
    for title in titles:
        w, h = round(len(title) * size * 0.602), round(size * 1.3)
        name = title.replace(" & ", "-").replace(" ", "-")
        for theme, colour in ACCENT.items():
            with open(f"{out}/{name}_{theme}.svg", "w", encoding="utf-8") as f:
                f.write(
                    f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">'
                    f'<text x="0" y="{size}" textLength="{w}" font-family="{MONO}" font-size="{size}" '
                    f'font-weight="700" fill="{colour}">{html.escape(title)}</text></svg>\n')
