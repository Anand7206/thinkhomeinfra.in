import os
import base64

assets_dir = r"C:\Users\anand singh\.gemini\antigravity\scratch\think-home-infra\assets"
html_path = r"C:\Users\anand singh\.gemini\antigravity\scratch\think-home-infra\index.html"

def get_b64(filename, mime):
    p = os.path.join(assets_dir, filename)
    with open(p, "rb") as f:
        return f"data:{mime};base64," + base64.b64encode(f.read()).decode("utf-8")

logo_b64 = get_b64("logo.png", "image/png")
hero_b64 = get_b64("hero_bg.svg", "image/svg+xml")
interior_b64 = get_b64("interior_design.svg", "image/svg+xml")
commercial_b64 = get_b64("commercial_bldg.svg", "image/svg+xml")
arch_b64 = get_b64("arch_design.svg", "image/svg+xml")

with open(html_path, "r", encoding="utf-8") as f:
    content = f.read()

# Replace src references with standalone Data-URIs
content = content.replace('src="assets/logo.png"', f'src="{logo_b64}"')
content = content.replace('src="assets/hero_bg.svg"', f'src="{hero_b64}"')
content = content.replace('src="assets/interior_design.svg"', f'src="{interior_b64}"')
content = content.replace('src="assets/commercial_bldg.svg"', f'src="{commercial_b64}"')
content = content.replace('src="assets/arch_design.svg"', f'src="{arch_b64}"')

with open(html_path, "w", encoding="utf-8") as f:
    f.write(content)

print("Successfully embedded all image data URIs directly into index.html!")
