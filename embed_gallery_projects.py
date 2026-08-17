import os
import base64
import re

assets_dir = r"C:\Users\anand singh\.gemini\antigravity\scratch\think-home-infra\assets"
html_path = r"C:\Users\anand singh\.gemini\antigravity\scratch\think-home-infra\index.html"

def get_b64(filename):
    p = os.path.join(assets_dir, filename)
    with open(p, "rb") as f:
        return "data:image/jpeg;base64," + base64.b64encode(f.read()).decode("utf-8")

p1 = get_b64("project_1.jpg")
p2 = get_b64("project_2.jpg")
p3 = get_b64("project_3.jpg")
p4 = get_b64("project_4.jpg")
p5 = get_b64("project_5.jpg")
p6 = get_b64("project_6.jpg")

new_gallery_html = f'''      <div class="gallery-grid">
        <!-- Item 1 -->
        <div class="gallery-item" data-category="residential">
          <img src="{p1}" alt="The Royal Crest Duplex" loading="lazy">
          <div class="gallery-overlay">
            <div class="gallery-category">Residential Villa</div>
            <h4 class="gallery-title">The Royal Crest Duplex</h4>
            <div class="gallery-location"><i class="fas fa-location-dot"></i> Vibhuti Khand, Lucknow</div>
          </div>
        </div>
        <!-- Item 2 -->
        <div class="gallery-item" data-category="interior">
          <img src="{p2}" alt="Gold Accent Living Suite" loading="lazy">
          <div class="gallery-overlay">
            <div class="gallery-category">Interior Design</div>
            <h4 class="gallery-title">Gold Accent Living Suite</h4>
            <div class="gallery-location"><i class="fas fa-location-dot"></i> Gomti Nagar, Lucknow</div>
          </div>
        </div>
        <!-- Item 3 -->
        <div class="gallery-item" data-category="commercial">
          <img src="{p3}" alt="Lucknow Summit Corporate Plaza" loading="lazy">
          <div class="gallery-overlay">
            <div class="gallery-category">Commercial Hub</div>
            <h4 class="gallery-title">Lucknow Summit Corporate Plaza</h4>
            <div class="gallery-location"><i class="fas fa-location-dot"></i> Shaheed Path, Lucknow</div>
          </div>
        </div>
        <!-- Item 4 -->
        <div class="gallery-item" data-category="architectural">
          <img src="{p4}" alt="Villa Luna Elevation Concept" loading="lazy">
          <div class="gallery-overlay">
            <div class="gallery-category">Architectural 3D Model</div>
            <h4 class="gallery-title">Villa Luna Elevation Concept</h4>
            <div class="gallery-location"><i class="fas fa-location-dot"></i> Mahanagar, Lucknow</div>
          </div>
        </div>
        <!-- Item 5 -->
        <div class="gallery-item" data-category="residential">
          <img src="{p5}" alt="Grand Horizon Villa" loading="lazy">
          <div class="gallery-overlay">
            <div class="gallery-category">Residential Construction</div>
            <h4 class="gallery-title">Grand Horizon Villa</h4>
            <div class="gallery-location"><i class="fas fa-location-dot"></i> Hazratganj, Lucknow</div>
          </div>
        </div>
        <!-- Item 6 -->
        <div class="gallery-item" data-category="interior">
          <img src="{p6}" alt="Bespoke Italian Lounge" loading="lazy">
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

print("Successfully updated Project Gallery with 6 real project photos!")
