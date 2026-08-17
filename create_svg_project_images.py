import os
import base64
import re
from PIL import Image

brain_dir = r"C:\Users\anand singh\.gemini\antigravity\brain\e36d1bee-3f27-49fa-90a2-5b4a316f0468"
user_dir = os.path.join(brain_dir, ".user_uploaded")
assets_dir = r"C:\Users\anand singh\.gemini\antigravity\scratch\think-home-infra\assets"
html_path = r"C:\Users\anand singh\.gemini\antigravity\scratch\think-home-infra\index.html"

# The 6 real project photo sources
sources = [
    os.path.join(brain_dir, "hero_bg_1786437381977.jpg"),
    os.path.join(brain_dir, "interior_design_1786437442365.jpg"),
    os.path.join(brain_dir, "commercial_bldg_1786437458047.jpg"),
    os.path.join(brain_dir, "arch_design_1786437553910.jpg"),
    os.path.join(user_dir, "media_1786613254809.png"),
    os.path.join(user_dir, "media_1786530271906.jpg")
]

svg_b64_list = []

for i, src in enumerate(sources, 1):
    img = Image.open(src)
    w, h = img.size
    mime = "image/png" if src.endswith(".png") else "image/jpeg"
    
    with open(src, "rb") as f:
        b64_img = base64.b64encode(f.read()).decode("utf-8")
    
    # Standalone SVG file with embedded real building photo
    svg_file_content = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}"><image width="{w}" height="{h}" href="data:{mime};base64,{b64_img}"/></svg>'
    
    svg_name = f"project_{i}.svg"
    svg_path = os.path.join(assets_dir, svg_name)
    
    with open(svg_path, "w", encoding="utf-8") as sf:
        sf.write(svg_file_content)
    
    # Also save physical JPG backup
    img.convert("RGB").save(os.path.join(assets_dir, f"project_{i}.jpg"), "JPEG", quality=92)
    
    # Base64 Data URI for index.html embedding
    svg_b64 = "data:image/svg+xml;base64," + base64.b64encode(svg_file_content.encode("utf-8")).decode("utf-8")
    svg_b64_list.append(svg_b64)
    print(f"Generated {svg_name} ({w}x{h}) from {os.path.basename(src)}")

# Update index.html gallery grid with SVG images
new_gallery_html = f'''      <div class="gallery-grid">
        <!-- Item 1 -->
        <div class="gallery-item" data-category="residential">
          <img src="{svg_b64_list[0]}" alt="The Royal Crest Duplex" loading="lazy">
          <div class="gallery-overlay">
            <div class="gallery-category">Residential Villa</div>
            <h4 class="gallery-title">The Royal Crest Duplex</h4>
            <div class="gallery-location"><i class="fas fa-location-dot"></i> Vibhuti Khand, Lucknow</div>
          </div>
        </div>
        <!-- Item 2 -->
        <div class="gallery-item" data-category="interior">
          <img src="{svg_b64_list[1]}" alt="Gold Accent Living Suite" loading="lazy">
          <div class="gallery-overlay">
            <div class="gallery-category">Interior Design</div>
            <h4 class="gallery-title">Gold Accent Living Suite</h4>
            <div class="gallery-location"><i class="fas fa-location-dot"></i> Gomti Nagar, Lucknow</div>
          </div>
        </div>
        <!-- Item 3 -->
        <div class="gallery-item" data-category="commercial">
          <img src="{svg_b64_list[2]}" alt="Lucknow Summit Corporate Plaza" loading="lazy">
          <div class="gallery-overlay">
            <div class="gallery-category">Commercial Hub</div>
            <h4 class="gallery-title">Lucknow Summit Corporate Plaza</h4>
            <div class="gallery-location"><i class="fas fa-location-dot"></i> Shaheed Path, Lucknow</div>
          </div>
        </div>
        <!-- Item 4 -->
        <div class="gallery-item" data-category="architectural">
          <img src="{svg_b64_list[3]}" alt="Villa Luna Elevation Concept" loading="lazy">
          <div class="gallery-overlay">
            <div class="gallery-category">Architectural 3D Model</div>
            <h4 class="gallery-title">Villa Luna Elevation Concept</h4>
            <div class="gallery-location"><i class="fas fa-location-dot"></i> Mahanagar, Lucknow</div>
          </div>
        </div>
        <!-- Item 5 -->
        <div class="gallery-item" data-category="residential">
          <img src="{svg_b64_list[4]}" alt="Grand Horizon Villa" loading="lazy">
          <div class="gallery-overlay">
            <div class="gallery-category">Residential Construction</div>
            <h4 class="gallery-title">Grand Horizon Villa</h4>
            <div class="gallery-location"><i class="fas fa-location-dot"></i> Hazratganj, Lucknow</div>
          </div>
        </div>
        <!-- Item 6 -->
        <div class="gallery-item" data-category="interior">
          <img src="{svg_b64_list[5]}" alt="Bespoke Italian Lounge" loading="lazy">
          <div class="gallery-overlay">
            <div class="gallery-category">Luxury Interior</div>
            <h4 class="gallery-title">Bespoke Italian Lounge</h4>
            <div class="gallery-location"><i class="fas fa-location-dot"></i> Gomti Nagar Extension</div>
          </div>
        </div>
      </div>'''

with open(html_path, "r", encoding="utf-8") as f:
    content = f.read()

pattern = r'<div class="gallery-grid">[\s\S]*?</div>\s*</div>\s*</section>'
replacement = new_gallery_html + '\n    </div>\n  </section>'

new_content = re.sub(pattern, replacement, content)

with open(html_path, "w", encoding="utf-8") as f:
    f.write(new_content)

print("Successfully converted all 6 real project photos into SVG format and updated index.html!")
