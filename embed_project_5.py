import os
import base64
import re

assets_dir = r"C:\Users\anand singh\.gemini\antigravity\scratch\think-home-infra\assets"
html_path = r"C:\Users\anand singh\.gemini\antigravity\scratch\think-home-infra\index.html"

with open(os.path.join(assets_dir, "project_5.jpg"), "rb") as f:
    b64_data = "data:image/jpeg;base64," + base64.b64encode(f.read()).decode("utf-8")

with open(html_path, "r", encoding="utf-8") as f:
    content = f.read()

# Replace Card 5 (Grand Horizon Villa) img tag
new_content = re.sub(
    r'<img src="[^"]+" alt="Grand Horizon Villa"',
    f'<img src="{b64_data}" alt="Grand Horizon Villa"',
    content
)

with open(html_path, "w", encoding="utf-8") as f:
    f.write(new_content)

print("Successfully updated Card 5 with luxury mansion villa photo Data-URI!")
