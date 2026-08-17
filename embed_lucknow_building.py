import os
import base64
import re

assets_dir = r"C:\Users\anand singh\.gemini\antigravity\scratch\think-home-infra\assets"
html_path = r"C:\Users\anand singh\.gemini\antigravity\scratch\think-home-infra\index.html"

with open(os.path.join(assets_dir, "lucknow_building.jpg"), "rb") as f:
    b64_data = "data:image/jpeg;base64," + base64.b64encode(f.read()).decode("utf-8")

with open(html_path, "r", encoding="utf-8") as f:
    content = f.read()

# Replace the About image tag inside .about-img-wrapper
pattern = r'(<div class="about-img-wrapper">\s*)<img [^>]+>'
replacement = f'\\1<img src="{b64_data}" alt="Think Home Infra Luxury Lucknow Building Project" loading="lazy">'

new_content = re.sub(pattern, replacement, content)

with open(html_path, "w", encoding="utf-8") as f:
    f.write(new_content)

print("Successfully replaced About section image with luxury building photo Data-URI!")
