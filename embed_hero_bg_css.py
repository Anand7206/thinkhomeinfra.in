import os
import base64
import re

assets_dir = r"C:\Users\anand singh\.gemini\antigravity\scratch\think-home-infra\assets"
css_path = r"C:\Users\anand singh\.gemini\antigravity\scratch\think-home-infra\styles.css"
html_path = r"C:\Users\anand singh\.gemini\antigravity\scratch\think-home-infra\index.html"

# Load hero_bg.jpg as Base64 Data-URI
hero_jpg_path = os.path.join(assets_dir, "hero_bg.jpg")
with open(hero_jpg_path, "rb") as f:
    hero_b64 = "data:image/jpeg;base64," + base64.b64encode(f.read()).decode("utf-8")

# 1. Update styles.css with Data-URI for .hero background
with open(css_path, "r", encoding="utf-8") as f:
    css_content = f.read()

pattern = r'\.hero\s*\{[^}]*\}'
new_hero_css = f'''.hero {{
  position: relative;
  min-height: 88vh;
  background: linear-gradient(135deg, rgba(15, 24, 43, 0.45) 0%, rgba(27, 42, 74, 0.35) 100%), url('{hero_b64}') center/cover no-repeat;
  display: flex;
  align-items: center;
  color: #FFFFFF;
}}'''

css_content = re.sub(pattern, new_hero_css, css_content)

with open(css_path, "w", encoding="utf-8") as f:
    f.write(css_content)

# 2. Also update index.html inline style for section.hero as failsafe
with open(html_path, "r", encoding="utf-8") as f:
    html_content = f.read()

html_pattern = r'<section class="hero" id="home"[^>]*>'
html_replacement = f'<section class="hero" id="home" style="background: linear-gradient(135deg, rgba(15, 24, 43, 0.45) 0%, rgba(27, 42, 74, 0.35) 100%), url(\'{hero_b64}\') center/cover no-repeat;">'

html_content = re.sub(html_pattern, html_replacement, html_content)

with open(html_path, "w", encoding="utf-8") as f:
    f.write(html_content)

print("Successfully embedded hero background Data-URI into styles.css and index.html!")
