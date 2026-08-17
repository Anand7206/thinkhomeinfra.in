import os
import base64
import re
import shutil

brain_dir = r"C:\Users\anand singh\.gemini\antigravity\brain\e36d1bee-3f27-49fa-90a2-5b4a316f0468\.user_uploaded"
assets_dir = r"C:\Users\anand singh\.gemini\antigravity\scratch\think-home-infra\assets"
css_path = r"C:\Users\anand singh\.gemini\antigravity\scratch\think-home-infra\styles.css"
html_path = r"C:\Users\anand singh\.gemini\antigravity\scratch\think-home-infra\index.html"

# Mapping 4 uploaded client images to catalog cards:
# Image 1 (Day Elevation): media_1786954078902.jpg
# Image 2 (Landscaping Detail / Vines): media_1786954074029.jpg
# Image 3 (Terrace Landscaping / Bougainvillea): media_1786954069206.jpg
# Image 4 (Night Elevation with Address): media_1786954065934.jpg

img_map = {
    "catalog_1_day.jpg": "media_1786954078902.jpg",
    "catalog_2_vines.jpg": "media_1786954074029.jpg",
    "catalog_3_terrace.jpg": "media_1786954069206.jpg",
    "catalog_4_night.jpg": "media_1786954065934.jpg"
}

b64_dict = {}

for target_name, src_name in img_map.items():
    src_path = os.path.join(brain_dir, src_name)
    dst_path = os.path.join(assets_dir, target_name)
    shutil.copy2(src_path, dst_path)
    
    with open(dst_path, "rb") as f:
        b64_str = "data:image/jpeg;base64," + base64.b64encode(f.read()).decode("utf-8")
        b64_dict[target_name] = b64_str
    print(f"Copied & encoded {target_name} from {src_name}")

# SVG Icon Strings
svg_building = '<svg class="catalog-svg-icon" viewBox="0 0 24 24" width="15" height="15" fill="currentColor"><path d="M12 3L2 12h3v8h6v-6h2v6h6v-8h3L12 3z"/></svg>'
svg_leaf = '<svg class="catalog-svg-icon" viewBox="0 0 24 24" width="15" height="15" fill="currentColor"><path d="M17 8C8 10 5.9 16.5 4.2 21.8c-.4.4-.9.2-1.1-.3-.2-.5 0-1 .4-1.3C7.2 16.5 13 11 17 8zM21 3c-5.5 0-10 4.5-10 10 0 2.2.7 4.2 2 5.8 3.5-3.5 7-6.5 10-8.8V4c0-.6-.4-1-1-1z"/></svg>'
svg_pin = '<svg class="catalog-svg-icon pin-icon" viewBox="0 0 24 24" width="14" height="14" fill="currentColor"><path d="M12 2C8.13 2 5 5.13 5 9c0 5.25 7 13 7 13s7-7.75 7-13c0-3.87-3.13-7-7-7zm0 9.5c-1.38 0-2.5-1.12-2.5-2.5s1.12-2.5 2.5-2.5 2.5 1.12 2.5 2.5-1.12 2.5-2.5 2.5z"/></svg>'

# HTML Section for Project Catalog
catalog_section_html = f'''
  <!-- PROJECT CATALOG / PORTFOLIO SHOWCASE SECTION -->
  <section class="section-padding bg-navy-dark" id="project-catalog">
    <div class="container">
      <div class="section-title-wrapper text-center">
        <div class="hero-badge mb-2">
          {svg_building} Portfolio Showcase
        </div>
        <h2 class="section-heading text-gold">Our Recent Projects</h2>
        <div class="gold-divider center"></div>
        <p class="section-subheading text-light">Real transformations by Think Home Infra</p>
      </div>

      <div class="catalog-grid">
        <!-- Card 1: Day Elevation -->
        <div class="catalog-card">
          <div class="catalog-img-box">
            <img src="{b64_dict['catalog_1_day.jpg']}" alt="Front Elevation — Day View" loading="lazy">
            <div class="catalog-category-tag architecture">
              {svg_building} <span>Architecture</span>
            </div>
          </div>
          <div class="catalog-card-body">
            <h3 class="catalog-card-title">Front Elevation — Day View</h3>
            <p class="catalog-card-desc">4-Storey Turnkey Luxury Villa Construction in Lucknow</p>
          </div>
        </div>

        <!-- Card 2: Landscaping Detail -->
        <div class="catalog-card">
          <div class="catalog-img-box">
            <img src="{b64_dict['catalog_2_vines.jpg']}" alt="Landscaping & Vertical Greenery" loading="lazy">
            <div class="catalog-category-tag landscaping">
              {svg_leaf} <span>Landscaping</span>
            </div>
          </div>
          <div class="catalog-card-body">
            <h3 class="catalog-card-title">Landscaping & Vertical Greenery</h3>
            <p class="catalog-card-desc">Hanging Flowering Vines & Stone Balcony Architecture</p>
          </div>
        </div>

        <!-- Card 3: Landscaping Support -->
        <div class="catalog-card">
          <div class="catalog-img-box">
            <img src="{b64_dict['catalog_3_terrace.jpg']}" alt="Terrace Landscaping" loading="lazy">
            <div class="catalog-category-tag landscaping">
              {svg_leaf} <span>Landscaping</span>
            </div>
          </div>
          <div class="catalog-card-body">
            <h3 class="catalog-card-title">Terrace Landscaping</h3>
            <p class="catalog-card-desc">Potted Bougainvillea & Rooftop Garden with Skyline Views</p>
          </div>
        </div>

        <!-- Card 4: Night Elevation with Address -->
        <div class="catalog-card">
          <div class="catalog-img-box">
            <img src="{b64_dict['catalog_4_night.jpg']}" alt="Front Elevation — Night View" loading="lazy">
            <div class="catalog-category-tag architecture">
              {svg_building} <span>Architecture</span>
            </div>
            <div class="catalog-location-overlay">
              {svg_pin} <span>C3/96, Vibhuti Khand, Gomti Nagar, Lucknow</span>
            </div>
          </div>
          <div class="catalog-card-body">
            <h3 class="catalog-card-title">Front Elevation — Night View</h3>
            <p class="catalog-card-desc">Warm Architectural Lighting & Luxury Exterior Facade</p>
          </div>
        </div>
      </div>
    </div>
  </section>
'''

# 1. Inject section into index.html right before #portfolio
with open(html_path, "r", encoding="utf-8") as f:
    html_content = f.read()

if 'id="project-catalog"' not in html_content:
    target_marker = '<!-- PORTFOLIO / GALLERY SECTION -->'
    if target_marker in html_content:
        html_content = html_content.replace(target_marker, catalog_section_html + "\n\n  " + target_marker)
    else:
        # fallback before #portfolio
        html_content = re.sub(r'(\s*<section class="[^"]*" id="portfolio">)', catalog_section_html + r'\1', html_content)
    
    with open(html_path, "w", encoding="utf-8") as f:
        f.write(html_content)
    print("Injected #project-catalog section into index.html!")
else:
    print("#project-catalog already exists in index.html, updating section...")
    pattern = r'<section class="section-padding bg-navy-dark" id="project-catalog">[\s\S]*?</section>'
    html_content = re.sub(pattern, catalog_section_html.strip(), html_content)
    with open(html_path, "w", encoding="utf-8") as f:
        f.write(html_content)
    print("Updated #project-catalog section in index.html!")

# 2. Add CSS rules for catalog cards to styles.css
catalog_css = '''
/* ==========================================================================
   PROJECT CATALOG / PORTFOLIO SHOWCASE SECTION
   ========================================================================== */
.bg-navy-dark {
  background-color: var(--navy-dark);
}

.text-gold {
  color: var(--primary-gold-light);
}

.text-light {
  color: rgba(255, 255, 255, 0.8);
}

.catalog-grid {
  display: grid;
  grid-template-columns: repeat(2, 1fr);
  gap: 32px;
  margin-top: 40px;
}

.catalog-card {
  background: rgba(27, 42, 74, 0.75);
  border: 1.5px solid rgba(212, 175, 55, 0.35);
  border-radius: 16px;
  overflow: hidden;
  box-shadow: 0 10px 30px rgba(0, 0, 0, 0.35);
  transition: transform 0.35s ease, box-shadow 0.35s ease, border-color 0.35s ease;
  display: flex;
  flex-direction: column;
}

.catalog-card:hover {
  transform: translateY(-6px);
  border-color: var(--primary-gold);
  box-shadow: 0 16px 40px rgba(212, 175, 55, 0.25);
}

.catalog-img-box {
  position: relative;
  width: 100%;
  height: 420px;
  overflow: hidden;
  background-color: var(--navy-blue);
}

.catalog-img-box img {
  width: 100%;
  height: 100%;
  object-fit: cover;
  object-position: center;
  transition: transform 0.5s cubic-bezier(0.25, 1, 0.5, 1);
}

.catalog-card:hover .catalog-img-box img {
  transform: scale(1.06);
}

.catalog-category-tag {
  position: absolute;
  top: 16px;
  left: 16px;
  background: rgba(15, 24, 43, 0.85);
  border: 1px solid var(--primary-gold);
  color: var(--primary-gold-light);
  padding: 6px 14px;
  border-radius: 30px;
  font-size: 0.82rem;
  font-weight: 700;
  letter-spacing: 0.5px;
  display: inline-flex;
  align-items: center;
  gap: 6px;
  backdrop-filter: blur(8px);
  box-shadow: 0 4px 12px rgba(0, 0, 0, 0.4);
  z-index: 2;
}

.catalog-category-tag.landscaping {
  border-color: #4CAF50;
  color: #81C784;
}

.catalog-location-overlay {
  position: absolute;
  bottom: 14px;
  left: 14px;
  right: 14px;
  background: rgba(15, 24, 43, 0.88);
  border: 1px solid rgba(212, 175, 55, 0.5);
  color: #FFFFFF;
  padding: 8px 14px;
  border-radius: 10px;
  font-size: 0.8rem;
  font-weight: 600;
  display: flex;
  align-items: center;
  gap: 8px;
  backdrop-filter: blur(8px);
  box-shadow: 0 4px 15px rgba(0, 0, 0, 0.5);
  z-index: 2;
}

.catalog-location-overlay .pin-icon {
  color: var(--primary-gold);
  flex-shrink: 0;
}

.catalog-card-body {
  padding: 22px 24px;
  display: flex;
  flex-direction: column;
  gap: 6px;
  background: linear-gradient(180deg, rgba(27, 42, 74, 0.9) 0%, rgba(15, 24, 43, 0.95) 100%);
  flex-grow: 1;
}

.catalog-card-title {
  color: #FFFFFF;
  font-family: var(--font-heading);
  font-size: 1.25rem;
  font-weight: 700;
  line-height: 1.35;
  margin: 0;
  transition: color 0.3s ease;
}

.catalog-card:hover .catalog-card-title {
  color: var(--primary-gold-light);
}

.catalog-card-desc {
  color: rgba(255, 255, 255, 0.75);
  font-size: 0.9rem;
  line-height: 1.5;
  margin: 0;
}

.catalog-svg-icon {
  display: inline-block;
  vertical-align: middle;
}

@media (max-width: 992px) {
  .catalog-img-box {
    height: 360px;
  }
}

@media (max-width: 768px) {
  .catalog-grid {
    grid-template-columns: 1fr;
    gap: 24px;
  }
  .catalog-img-box {
    height: 320px;
  }
  .catalog-card-body {
    padding: 18px 20px;
  }
  .catalog-card-title {
    font-size: 1.15rem;
  }
}
'''

with open(css_path, "r", encoding="utf-8") as f:
    css_content = f.read()

if '/* PROJECT CATALOG' not in css_content and '.catalog-grid' not in css_content:
    css_content += "\n\n" + catalog_css
    with open(css_path, "w", encoding="utf-8") as f:
        f.write(css_content)
    print("Added catalog CSS rules to styles.css!")
else:
    print("Catalog CSS already present in styles.css!")

print("Successfully added Project Catalog section!")
