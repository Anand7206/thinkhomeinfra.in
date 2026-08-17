import re

html_path = r"C:\Users\anand singh\.gemini\antigravity\scratch\think-home-infra\index.html"

with open(html_path, "r", encoding="utf-8") as f:
    content = f.read()

old_stats = '''  <!-- STATS COUNTER STRIP -->
  <section class="stats-strip" id="stats">
    <div class="container">
      <div class="stats-grid">
        <div class="stat-item">
          <div class="stat-icon"><i class="fas fa-building-user"></i></div>
          <div class="stat-number" data-target="150">0</div>
          <div class="stat-label">Projects Completed</div>
        </div>
        <div class="stat-item">
          <div class="stat-icon"><i class="fas fa-award"></i></div>
          <div class="stat-number" data-target="12">0</div>
          <div class="stat-label">Years of Experience</div>
        </div>
        <div class="stat-item">
          <div class="stat-icon"><i class="fas fa-smile-beam"></i></div>
          <div class="stat-number" data-target="200">0</div>
          <div class="stat-label">Happy Clients</div>
        </div>
        <div class="stat-item">
          <div class="stat-icon"><i class="fas fa-users-gear"></i></div>
          <div class="stat-number" data-target="25">0</div>
          <div class="stat-label">Skilled Team Members</div>
        </div>
      </div>
    </div>
  </section>'''

new_stats = '''  <!-- STATS COUNTER STRIP -->
  <section class="stats-strip" id="stats">
    <div class="container">
      <div class="stats-grid">
        <div class="stat-item">
          <div class="stat-icon"><i class="fas fa-house-chimney"></i></div>
          <div class="stat-number" data-target="250">0</div>
          <div class="stat-label">Houses Delivered</div>
        </div>
        <div class="stat-item">
          <div class="stat-icon"><i class="fas fa-map-location-dot"></i></div>
          <div class="stat-number" data-target="800">0</div>
          <div class="stat-label">Plots Delivered</div>
        </div>
        <div class="stat-item">
          <div class="stat-icon"><i class="fas fa-smile-beam"></i></div>
          <div class="stat-number" data-target="1000">0</div>
          <div class="stat-label">Happy Clients</div>
        </div>
        <div class="stat-item">
          <div class="stat-icon"><i class="fas fa-award"></i></div>
          <div class="stat-number" data-target="12">0</div>
          <div class="stat-label">Years of Experience</div>
        </div>
      </div>
    </div>
  </section>'''

if old_stats in content:
    content = content.replace(old_stats, new_stats)
    print("Exact stats block replaced!")
else:
    # Regex fallback replacement
    pattern = r'<section class="stats-strip" id="stats">[\s\S]*?</section>'
    replacement = '''<section class="stats-strip" id="stats">
    <div class="container">
      <div class="stats-grid">
        <div class="stat-item">
          <div class="stat-icon"><i class="fas fa-house-chimney"></i></div>
          <div class="stat-number" data-target="250">0</div>
          <div class="stat-label">Houses Delivered</div>
        </div>
        <div class="stat-item">
          <div class="stat-icon"><i class="fas fa-map-location-dot"></i></div>
          <div class="stat-number" data-target="800">0</div>
          <div class="stat-label">Plots Delivered</div>
        </div>
        <div class="stat-item">
          <div class="stat-icon"><i class="fas fa-smile-beam"></i></div>
          <div class="stat-number" data-target="1000">0</div>
          <div class="stat-label">Happy Clients</div>
        </div>
        <div class="stat-item">
          <div class="stat-icon"><i class="fas fa-award"></i></div>
          <div class="stat-number" data-target="12">0</div>
          <div class="stat-label">Years of Experience</div>
        </div>
      </div>
    </div>
  </section>'''
    content = re.sub(pattern, replacement, content)
    print("Regex stats block replaced!")

# Also update the paragraph copy about 150 sites to 250+ houses and 800+ plots
old_copy = "we have successfully transformed over 150 residential and commercial sites across Uttar Pradesh."
new_copy = "we have successfully delivered over 250+ luxury houses and 800+ premium plots across Uttar Pradesh."

if old_copy in content:
    content = content.replace(old_copy, new_copy)
    print("Paragraph copy updated!")

with open(html_path, "w", encoding="utf-8") as f:
    f.write(content)

print("Update complete!")
