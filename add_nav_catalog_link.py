import re

html_path = r"C:\Users\anand singh\.gemini\antigravity\scratch\think-home-infra\index.html"

with open(html_path, "r", encoding="utf-8") as f:
    content = f.read()

old_link = '<a href="#portfolio"><i class="fas fa-images"></i> Project Portfolio</a>'
new_link = '<a href="#project-catalog"><i class="fas fa-folder-open"></i> Recent Catalog</a>\n      <a href="#portfolio"><i class="fas fa-images"></i> Project Portfolio</a>'

if old_link in content:
    content = content.replace(old_link, new_link)
    with open(html_path, "w", encoding="utf-8") as f:
        f.write(content)
    print("Added Recent Catalog link to mobile drawer navigation!")
else:
    print("Link marker not found in index.html")
