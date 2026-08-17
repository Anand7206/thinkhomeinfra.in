import os
import base64
from PIL import Image

src_path = r"C:\Users\anand singh\.gemini\antigravity\brain\e36d1bee-3f27-49fa-90a2-5b4a316f0468\.user_uploaded\media_1786437302911.jpg"
assets_dir = r"C:\Users\anand singh\.gemini\antigravity\scratch\think-home-infra\assets"

img = Image.open(src_path)
w, h = img.size

# 1. Save High-Res PNG
png_path = os.path.join(assets_dir, "logo.png")
img.save(png_path, "PNG")

# 2. Save High-Res JPG
jpg_path = os.path.join(assets_dir, "logo.jpg")
img.save(jpg_path, "JPEG", quality=95)

# 3. Create SVG Vector Wrapper containing actual logo
with open(png_path, "rb") as f:
    b64_data = base64.b64encode(f.read()).decode("utf-8")

svg_content = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}"><image width="{w}" height="{h}" href="data:image/png;base64,{b64_data}"/></svg>'

svg_path = os.path.join(assets_dir, "logo.svg")
with open(svg_path, "w", encoding="utf-8") as f:
    f.write(svg_content)

print(f"Successfully generated logo.png, logo.jpg, and logo.svg from user logo (size {w}x{h})")
