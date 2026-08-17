/* ==========================================================================
   THINK HOME INFRA — INTERACTIVE VANILLA JS APPLICATION
   ========================================================================== */

document.addEventListener('DOMContentLoaded', () => {
  // --- 1. Universal Navigation Drawer ---
  const menuToggleBtn = document.getElementById('menuToggleBtn');
  const mobileDrawer = document.getElementById('mobileDrawer');
  const closeDrawer = document.getElementById('closeDrawer');
  const drawerBackdrop = document.getElementById('drawerBackdrop');
  const mobileNavLinks = document.querySelectorAll('.mobile-nav-links a');

  function openNavDrawer() {
    mobileDrawer.classList.add('open');
    drawerBackdrop.classList.add('show');
    document.body.style.overflow = 'hidden';
  }

  function closeNavDrawer() {
    mobileDrawer.classList.remove('open');
    drawerBackdrop.classList.remove('show');
    document.body.style.overflow = 'auto';
  }

  if (menuToggleBtn) menuToggleBtn.addEventListener('click', openNavDrawer);
  if (closeDrawer) closeDrawer.addEventListener('click', closeNavDrawer);
  if (drawerBackdrop) drawerBackdrop.addEventListener('click', closeNavDrawer);

  mobileNavLinks.forEach(link => {
    link.addEventListener('click', closeNavDrawer);
  });

  // --- 2. Sticky Header Scroll Effect & Active Nav Link ---
  const header = document.querySelector('header');
  const sections = document.querySelectorAll('section[id]');
  const desktopNavLinks = document.querySelectorAll('.nav-links a');

  window.addEventListener('scroll', () => {
    // Header shadow transition
    if (window.scrollY > 50) {
      header.classList.add('scrolled');
    } else {
      header.classList.remove('scrolled');
    }

    // Active Section Tracking
    let currentSectionId = '';
    sections.forEach(section => {
      const sectionTop = section.offsetTop - 120;
      const sectionHeight = section.offsetHeight;
      if (window.scrollY >= sectionTop && window.scrollY < sectionTop + sectionHeight) {
        currentSectionId = section.getAttribute('id');
      }
    });

    desktopNavLinks.forEach(link => {
      link.classList.remove('active');
      if (link.getAttribute('href') === `#${currentSectionId}`) {
        link.classList.add('active');
      }
    });

    // Back to top button
    const backToTopBtn = document.getElementById('backToTop');
    if (backToTopBtn) {
      if (window.scrollY > 400) {
        backToTopBtn.classList.add('visible');
      } else {
        backToTopBtn.classList.remove('visible');
      }
    }
  });

  // --- 3. Animated Stats Counters ---
  const statNumbers = document.querySelectorAll('.stat-number');
  let animated = false;

  function animateCounters() {
    statNumbers.forEach(stat => {
      const target = parseInt(stat.getAttribute('data-target'));
      const duration = 2000; // ms
      const step = target / (duration / 16);
      let current = 0;

      const timer = setInterval(() => {
        current += step;
        if (current >= target) {
          stat.textContent = target + '+';
          clearInterval(timer);
        } else {
          stat.textContent = Math.floor(current) + '+';
        }
      }, 16);
    });
  }

  const statsSection = document.getElementById('stats');
  if (statsSection) {
    const observer = new IntersectionObserver((entries) => {
      entries.forEach(entry => {
        if (entry.isIntersecting && !animated) {
          animateCounters();
          animated = true;
        }
      });
    }, { threshold: 0.4 });
    observer.observe(statsSection);
  }

  // --- 4. Animated Progress Bars in Why Choose Us ---
  const progressFills = document.querySelectorAll('.progress-bar-fill');
  const whySection = document.getElementById('why-us');
  let progressAnimated = false;

  if (whySection) {
    const progressObserver = new IntersectionObserver((entries) => {
      entries.forEach(entry => {
        if (entry.isIntersecting && !progressAnimated) {
          progressFills.forEach(fill => {
            const width = fill.getAttribute('data-width');
            fill.style.width = width;
          });
          progressAnimated = true;
        }
      });
    }, { threshold: 0.3 });
    progressObserver.observe(whySection);
  }

  // --- 5. Portfolio Filtering ---
  const filterBtns = document.querySelectorAll('.filter-btn');
  const galleryItems = document.querySelectorAll('.gallery-item');

  filterBtns.forEach(btn => {
    btn.addEventListener('click', () => {
      filterBtns.forEach(b => b.classList.remove('active'));
      btn.classList.add('active');

      const filter = btn.getAttribute('data-filter');

      galleryItems.forEach(item => {
        if (filter === 'all' || item.getAttribute('data-category') === filter) {
          item.style.display = 'block';
          setTimeout(() => { item.style.opacity = '1'; }, 50);
        } else {
          item.style.opacity = '0';
          setTimeout(() => { item.style.display = 'none'; }, 300);
        }
      });
    });
  });

  // --- 6. Lightbox View for Portfolio Gallery ---
  const lightboxModal = document.getElementById('lightboxModal');
  const lightboxImg = document.getElementById('lightboxImg');

  galleryItems.forEach(item => {
    item.addEventListener('click', () => {
      const imgSrc = item.querySelector('img').getAttribute('src');
      if (lightboxImg && lightboxModal) {
        lightboxImg.setAttribute('src', imgSrc);
        lightboxModal.classList.add('show');
      }
    });
  });

  if (lightboxModal) {
    lightboxModal.addEventListener('click', () => {
      lightboxModal.classList.remove('show');
    });
  }

  // --- 7. About Read More Modal ---
  const readMoreBtn = document.getElementById('readMoreBtn');
  const aboutModal = document.getElementById('aboutModal');
  const closeModalBtn = document.getElementById('closeModalBtn');

  if (readMoreBtn && aboutModal) {
    readMoreBtn.addEventListener('click', (e) => {
      e.preventDefault();
      aboutModal.classList.add('active');
    });
  }

  if (closeModalBtn && aboutModal) {
    closeModalBtn.addEventListener('click', () => {
      aboutModal.classList.remove('active');
    });
  }

  if (aboutModal) {
    aboutModal.addEventListener('click', (e) => {
      if (e.target === aboutModal) {
        aboutModal.classList.remove('active');
      }
    });
  }

  // --- 8. Cost Estimator Calculator ---
  const projectTypeSelect = document.getElementById('estProjectType');
  const areaInput = document.getElementById('estArea');
  const calcBtn = document.getElementById('estCalculateBtn');
  const resultCard = document.getElementById('estResultCard');
  const resultValue = document.getElementById('estValue');

  if (calcBtn && areaInput && projectTypeSelect) {
    calcBtn.addEventListener('click', () => {
      const area = parseFloat(areaInput.value);
      const type = projectTypeSelect.value;

      if (!area || area <= 0) {
        alert('Please enter a valid plot / constructed area in sq ft.');
        return;
      }

      let minRate = 1800; // Base rate per sq.ft
      let maxRate = 2600;

      if (type === 'commercial') {
        minRate = 2200;
        maxRate = 3200;
      } else if (type === 'interior') {
        minRate = 800;
        maxRate = 1500;
      } else if (type === 'architectural') {
        minRate = 40;
        maxRate = 90;
      }

      const minCost = (area * minRate).toLocaleString('en-IN');
      const maxCost = (area * maxRate).toLocaleString('en-IN');

      resultValue.textContent = `₹${minCost} - ₹${maxCost}*`;
      resultCard.style.display = 'block';
    });
  }

  // --- 9. Lead Inquiry Form Submission to Gmail ---
  const inquiryForm = document.getElementById('inquiryForm');
  if (inquiryForm) {
    inquiryForm.addEventListener('submit', (e) => {
      // Native FormSubmit POST delivers lead details directly to thinkhome2918@gmail.com
      const submitBtn = inquiryForm.querySelector('button[type="submit"]');
      if (submitBtn) {
        submitBtn.innerHTML = '<i class="fas fa-spinner fa-spin"></i> Sending to thinkhome2918@gmail.com...';
      }
    });
  }

  // --- 10. Back to top click action ---
  const backToTopBtn = document.getElementById('backToTop');
  if (backToTopBtn) {
    backToTopBtn.addEventListener('click', () => {
      window.scrollTo({ top: 0, behavior: 'smooth' });
    });
  }

  // --- 11. Video Carousel Controls & Progress Indicator ---
  const videoTrack = document.getElementById('videoCarouselTrack');
  const videoPrevBtn = document.getElementById('videoPrevBtn');
  const videoNextBtn = document.getElementById('videoNextBtn');
  const carouselProgressFill = document.getElementById('carouselProgressFill');

  if (videoTrack) {
    const cardWidth = 310;

    if (videoPrevBtn) {
      videoPrevBtn.addEventListener('click', () => {
        videoTrack.scrollBy({ left: -cardWidth, behavior: 'smooth' });
      });
    }

    if (videoNextBtn) {
      videoNextBtn.addEventListener('click', () => {
        videoTrack.scrollBy({ left: cardWidth, behavior: 'smooth' });
      });
    }

    // Scroll Progress Bar Update
    videoTrack.addEventListener('scroll', () => {
      const scrollTotal = videoTrack.scrollWidth - videoTrack.clientWidth;
      if (scrollTotal > 0) {
        const scrollPercent = (videoTrack.scrollLeft / scrollTotal) * 100;
        if (carouselProgressFill) {
          carouselProgressFill.style.width = `${Math.max(15, scrollPercent)}%`;
        }
      }
    });

    // Mouse Drag-to-Scroll on Desktop
    let isDown = false;
    let startX;
    let scrollLeft;

    videoTrack.addEventListener('mousedown', (e) => {
      isDown = true;
      startX = e.pageX - videoTrack.offsetLeft;
      scrollLeft = videoTrack.scrollLeft;
    });

    videoTrack.addEventListener('mouseleave', () => { isDown = false; });
    videoTrack.addEventListener('mouseup', () => { isDown = false; });

    videoTrack.addEventListener('mousemove', (e) => {
      if (!isDown) return;
      e.preventDefault();
      const x = e.pageX - videoTrack.offsetLeft;
      const walk = (x - startX) * 1.8;
      videoTrack.scrollLeft = scrollLeft - walk;
    });
  }

  // --- 12. Image Error Handler ---
  document.querySelectorAll('img').forEach(img => {
    img.addEventListener('error', function() {
      if (this.classList.contains('logo-img')) {
        this.src = "assets/logo.jpg";
      }
    });
  });
});
