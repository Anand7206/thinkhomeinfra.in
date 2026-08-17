import os

css_path = r"C:\Users\anand singh\.gemini\antigravity\scratch\think-home-infra\styles.css"

mobile_optimization_css = '''
/* ==========================================================================
   UNIVERSAL MOBILE RESPONSIVENESS & TOUCH OPTIMIZATIONS (iOS & ANDROID)
   ========================================================================== */
* {
  -webkit-tap-highlight-color: transparent;
}

button, a, input, select, textarea {
  touch-action: manipulation;
}

html, body {
  overflow-x: hidden;
  width: 100%;
}

.mobile-nav-links a {
  min-height: 44px;
  display: flex;
  align-items: center;
}

@media (max-width: 480px) {
  .hero-title {
    font-size: 2rem !important;
    line-height: 1.25 !important;
  }
  .hero-subtitle {
    font-size: 0.95rem !important;
  }
  .hero-actions {
    flex-direction: column !important;
    width: 100% !important;
  }
  .hero-actions .btn {
    width: 100% !important;
    justify-content: center !important;
  }
  .catalog-location-overlay {
    font-size: 0.75rem !important;
    padding: 6px 10px !important;
  }
  .catalog-img-box {
    height: 280px !important;
  }
}
'''

with open(css_path, "r", encoding="utf-8") as f:
    css_content = f.read()

if 'UNIVERSAL MOBILE RESPONSIVENESS' not in css_content:
    css_content += "\n\n" + mobile_optimization_css
    with open(css_path, "w", encoding="utf-8") as f:
        f.write(css_content)
    print("Appended universal mobile optimization CSS to styles.css!")
else:
    print("Mobile optimizations already present in styles.css!")
