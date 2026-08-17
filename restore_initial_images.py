import os
import base64
import re
import shutil

brain_dir = r"C:\Users\anand singh\.gemini\antigravity\brain\e36d1bee-3f27-49fa-90a2-5b4a316f0468"
assets_dir = r"C:\Users\anand singh\.gemini\antigravity\scratch\think-home-infra\assets"
html_path = r"C:\Users\anand singh\.gemini\antigravity\scratch\think-home-infra\index.html"

# 1. Restore the 5 initial core images
core_images = ["logo.jpg", "hero_bg.jpg", "interior_design.jpg", "commercial_bldg.jpg", "arch_design.jpg"]

for img_name in core_images:
    src = os.path.join(brain_dir, img_name)
    dst = os.path.join(assets_dir, img_name)
    shutil.copy2(src, dst)
    print(f"Restored {img_name} to assets/")

# 2. Get Base64 Data-URIs
def get_b64(name):
    p = os.path.join(assets_dir, name)
    with open(p, "rb") as f:
        return "data:image/jpeg;base64," + base64.b64encode(f.read()).decode("utf-8")

logo_b64 = get_b64("logo.jpg")
hero_b64 = get_b64("hero_bg.jpg")
interior_b64 = get_b64("interior_design.jpg")
commercial_b64 = get_b64("commercial_bldg.jpg")
arch_b64 = get_b64("arch_design.jpg")

# 3. Update index.html
with open(html_path, "r", encoding="utf-8") as f:
    content = f.read()

# Update Logo in Header
content = re.sub(
    r'(<div class="brand-wrapper">\s*<a href="#home">\s*<img src=")[^"]+(" alt="[^"]+" class="logo-img">)',
    f'\\1{logo_b64}\\2',
    content
)

# Update Logo in Footer
content = re.sub(
    r'(<div class="footer-brand">\s*<img src=")[^"]+(" alt="[^"]+" loading="lazy">)',
    f'\\1{logo_b64}\\2',
    content
)

# Update About Us Section image
content = re.sub(
    r'(<div class="about-img-wrapper">\s*<img src=")[^"]+(" alt="[^"]+" loading="lazy">)',
    f'\\1{hero_b64}\\2',
    content
)

# Update Gallery Grid with initial 6 cards (hero_bg, interior_design, commercial_bldg, arch_design, hero_bg, interior_design)
new_gallery_html = f'''      <div class="gallery-grid">
        <!-- Item 1 -->
        <div class="gallery-item" data-category="residential">
          <img src="{hero_b64}" alt="The Royal Crest Duplex" loading="lazy">
          <div class="gallery-overlay">
            <div class="gallery-category">Residential Villa</div>
            <h4 class="gallery-title">The Royal Crest Duplex</h4>
            <div class="gallery-location"><i class="fas fa-location-dot"></i> Vibhuti Khand, Lucknow</div>
          </div>
        </div>
        <!-- Item 2 -->
        <div class="gallery-item" data-category="interior">
          <img src="{interior_b64}" alt="Gold Accent Living Suite" loading="lazy">
          <div class="gallery-overlay">
            <div class="gallery-category">Interior Design</div>
            <h4 class="gallery-title">Gold Accent Living Suite</h4>
            <div class="gallery-location"><i class="fas fa-location-dot"></i> Gomti Nagar, Lucknow</div>
          </div>
        </div>
        <!-- Item 3 -->
        <div class="gallery-item" data-category="commercial">
          <img src="{commercial_b64}" alt="Lucknow Summit Corporate Plaza" loading="lazy">
          <div class="gallery-overlay">
            <div class="gallery-category">Commercial Hub</div>
            <h4 class="gallery-title">Lucknow Summit Corporate Plaza</h4>
            <div class="gallery-location"><i class="fas fa-location-dot"></i> Shaheed Path, Lucknow</div>
          </div>
        </div>
        <!-- Item 4 -->
        <div class="gallery-item" data-category="architectural">
          <img src="{arch_b64}" alt="Villa Luna Elevation Concept" loading="lazy">
          <div class="gallery-overlay">
            <div class="gallery-category">Architectural 3D Model</div>
            <h4 class="gallery-title">Villa Luna Elevation Concept</h4>
            <div class="gallery-location"><i class="fas fa-location-dot"></i> Mahanagar, Lucknow</div>
          </div>
        </div>
        <!-- Item 5 -->
        <div class="gallery-item" data-category="residential">
          <img src="{hero_b64}" alt="Grand Horizon Villa" loading="lazy">
          <div class="gallery-overlay">
            <div class="gallery-category">Residential Construction</div>
            <h4 class="gallery-title">Grand Horizon Villa</h4>
            <div class="gallery-location"><i class="fas fa-location-dot"></i> Hazratganj, Lucknow</div>
          </div>
        </div>
        <!-- Item 6 -->
        <div class="gallery-item" data-category="interior">
          <img src="{interior_b64}" alt="Bespoke Italian Lounge" loading="lazy">
          <div class="gallery-overlay">
            <div class="gallery-category">Luxury Interior</div>
            <h4 class="gallery-title">Bespoke Italian Lounge</h4>
            <div class="gallery-location"><i class="fas fa-location-dot"></i> Gomti Nagar Extension</div>
          </div>
        </div>
      </div>'''

pattern = r'<div class="gallery-grid">[\s\S]*?</div>\s*</div>\s*</section>'
replacement = new_gallery_html + '\n    </div>\n  </section>'

content = re.sub(pattern, replacement, content)

with open(html_path, "w", encoding="utf-8") as f:
    f.write(content)

print("Successfully restored initial 1st-generation images across index.html!")
