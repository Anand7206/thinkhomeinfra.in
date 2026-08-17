import os
import base64
import re

assets_dir = r"C:\Users\anand singh\.gemini\antigravity\scratch\think-home-infra\assets"
html_path = r"C:\Users\anand singh\.gemini\antigravity\scratch\think-home-infra\index.html"

svg_path = os.path.join(assets_dir, "project_5.svg")
with open(svg_path, "r", encoding="utf-8") as f:
    svg_content = f.read()

svg_b64 = "data:image/svg+xml;base64," + base64.b64encode(svg_content.encode("utf-8")).decode("utf-8")

with open(html_path, "r", encoding="utf-8") as f:
    html = f.read()

# Replace Item 5 img src in index.html
pattern = r'(<!-- Item 5 -->\s*<div class="gallery-item" data-category="residential">\s*<img src=")[^"]+(" alt="Grand Horizon Villa")'
replacement = r'\g<1>' + svg_b64 + r'\g<2>'

new_html = re.sub(pattern, replacement, html)

with open(html_path, "w", encoding="utf-8") as f:
    f.write(new_html)

print("Successfully replaced Card 5 image in index.html with real dusk mansion villa SVG Data-URI!")
