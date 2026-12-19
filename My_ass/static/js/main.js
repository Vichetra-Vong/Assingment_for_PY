/* ServiceFinder KH — Shared Site-Wide JavaScript */

(function () {
  "use strict";

  const isSubPage = window.location.pathname.includes("/pages/");
  const rootPrefix = isSubPage ? "../" : "";
  const pagesPrefix = isSubPage ? "" : "pages/";

  /* -------------------------------------------
     1. Toast Notification Helper (Global)
  ------------------------------------------- */
  function showToast(message, type = "info") {
    let container = document.getElementById("sf-toast-container");
    if (!container) {
      container = document.createElement("div");
      container.id = "sf-toast-container";
      container.className = "sf-toast-container";
      document.body.appendChild(container);
    }

    const toast = document.createElement("div");
    toast.className = `sf-toast sf-toast-${type}`;
    const icon = type === "success" ? "✓" : type === "error" ? "!" : "ℹ";
    toast.innerHTML = `<span class="sf-toast-icon">${icon}</span><span>${message}</span>`;
    container.appendChild(toast);

    requestAnimationFrame(() => toast.classList.add("show"));

    setTimeout(() => {
      toast.classList.remove("show");
      setTimeout(() => toast.remove(), 300);
    }, 3200);
  }
  window.showToast = showToast;

  /* -------------------------------------------
     2. Auth Session State in Navbar
  ------------------------------------------- */
  function initNavbarAuth() {
    const authBox = document.querySelector(".nav-auth");
    if (!authBox) return;

    let user = null;
    try {
      user = JSON.parse(localStorage.getItem("sf_current_user") || "null");
    } catch {
      user = null;
    }

    if (user && user.name) {
      authBox.innerHTML = `
        <span class="sf-user-badge" title="${user.role || "Member"}">👤 ${escapeHtml(user.name)}</span>
        <button type="button" class="btn btn-login sf-logout-btn">Logout</button>
      `;

      const logoutBtn = authBox.querySelector(".sf-logout-btn");
      logoutBtn.addEventListener("click", () => {
        localStorage.removeItem("sf_current_user");
        showToast("Logged out successfully.", "info");
        setTimeout(() => window.location.reload(), 650);
      });
    }
  }

  function escapeHtml(str) {
    return String(str).replace(/[&<>"']/g, (ch) => {
      const map = {
        "&": "&amp;",
        "<": "&lt;",
        ">": "&gt;",
        '"': "&quot;",
        "'": "&#39;",
      };
      return map[ch];
    });
  }

  /* -------------------------------------------
     3. KH / EN Language Toggle (Persisted)
  ------------------------------------------- */
  const KH_DICTIONARY = {
    Home: "ទំព័រដើម",
    "Find Service": "ស្វែងរកសេវាកម្ម",
    Categories: "ប្រភេទសេវាកម្ម",
    "Become a Provider": "ក្លាយជាអ្នកផ្តល់សេវា",
    "About Us": "អំពីយើង",
    Contact: "ទំនាក់ទំនង",
    Login: "ចូលគណនី",
    "Sign Up": "ចុះឈ្មោះ",
    Logout: "ចាកចេញ",
    "Find Trusted Services Near You": "ស្វែងរកសេវាកម្មដែលអាចទុកចិត្តបាននៅជិតអ្នក",
    "Search Service": "ស្វែងរកសេវា",
    "Explore Popular Categories": "ស្វែងរកប្រភេទសេវាកម្មពេញនិយម",
    "Top-Rated Service Provider": "អ្នកផ្តល់សេវាកម្មឆ្នើម",
    "Why Choose ServiceFinder KH": "ហេតុអ្វីត្រូវជ្រើសរើស ServiceFinder KH",
    "Grow Your Business With ServiceFinder KH":
      "ពង្រីកអាជីវកម្មរបស់អ្នកជាមួយ ServiceFinder KH",
    "Service Categories": "ប្រភេទសេវាកម្មទាំងអស់",
    "Find Trusted Local Services": "ស្វែងរកសេវាកម្មក្នុងស្រុកដែលគួរឱ្យទុកចិត្ត",
    "Get in Touch": "ទាក់ទងមកពួកយើង",
  };

  function applyLanguage(lang) {
    const selectors = [
      ".nav-menu a",
      ".nav-auth a",
      ".nav-auth .sf-logout-btn",
      ".header-content h1",
      ".search-btn",
      ".section-title",
      ".cta-content h2",
      ".Hero-section h2",
      ".search-hero h2",
      ".hero h1",
    ];

    document.querySelectorAll(selectors.join(",")).forEach((el) => {
      if (!el.dataset.enText) {
        el.dataset.enText = el.textContent.trim();
      }
      const original = el.dataset.enText;
      if (lang === "kh" && KH_DICTIONARY[original]) {
        el.textContent = KH_DICTIONARY[original];
      } else {
        el.textContent = original;
      }
    });

    const langLink = document.querySelector(".lang a");
    if (langLink) {
      langLink.textContent = lang === "kh" ? "🇰🇭 ខ្មែរ / EN" : "KH / EN";
      langLink.dataset.lang = lang;
    }

    document.documentElement.lang = lang === "kh" ? "km" : "en";
  }

  function initLanguageSwitcher() {
    const langLink = document.querySelector(".lang a");
    const savedLang = localStorage.getItem("sf_lang") || "en";
    applyLanguage(savedLang);

    if (!langLink) return;
    langLink.addEventListener("click", (e) => {
      e.preventDefault();
      const current = localStorage.getItem("sf_lang") || "en";
      const next = current === "en" ? "kh" : "en";
      localStorage.setItem("sf_lang", next);
      applyLanguage(next);
      showToast(
        next === "kh" ? "បានប្តូរទៅភាសាខ្មែរ (KH)" : "Switched to English (EN)",
        "info"
      );
    });
  }

  /* -------------------------------------------
     4. Mobile Hamburger Menu Toggle
  ------------------------------------------- */
  function initMobileNav() {
    const navbar = document.querySelector(".navbar");
    const navMenu = document.querySelector(".nav-menu");
    if (!navbar || !navMenu) return;

    const btn = document.createElement("button");
    btn.type = "button";
    btn.className = "nav-toggle";
    btn.setAttribute("aria-label", "Toggle navigation menu");
    btn.setAttribute("aria-expanded", "false");
    btn.textContent = "☰";

    navbar.insertBefore(btn, navMenu);

    btn.addEventListener("click", () => {
      const open = navbar.classList.toggle("nav-open");
      btn.setAttribute("aria-expanded", String(open));
      btn.textContent = open ? "✕" : "☰";
    });

    navMenu.querySelectorAll("a").forEach((link) => {
      link.addEventListener("click", () => {
        navbar.classList.remove("nav-open");
        btn.setAttribute("aria-expanded", "false");
        btn.textContent = "☰";
      });
    });
  }

  /* -------------------------------------------
     5. Back-to-Top Floating Button
  ------------------------------------------- */
  function initBackToTop() {
    const btn = document.createElement("button");
    btn.type = "button";
    btn.className = "sf-back-top";
    btn.setAttribute("aria-label", "Back to top");
    btn.textContent = "↑";
    document.body.appendChild(btn);

    window.addEventListener(
      "scroll",
      () => {
        btn.classList.toggle("visible", window.scrollY > 320);
      },
      { passive: true }
    );

    btn.addEventListener("click", () => {
      window.scrollTo({ top: 0, behavior: "smooth" });
    });
  }

  /* -------------------------------------------
     6. Home Page Hero Search Form Routing
  ------------------------------------------- */
  function initHomeSearch() {
    const heroForm = document.querySelector(".header .search-bar");
    if (!heroForm) return;

    heroForm.addEventListener("submit", (e) => {
      e.preventDefault();
      const service = (
        heroForm.querySelector('input[name="service"]')?.value || ""
      ).trim();
      const location = (
        heroForm.querySelector('input[name="location"]')?.value || ""
      ).trim();

      const params = new URLSearchParams();
      if (service) params.set("service", service);
      if (location) params.set("location", location);

      const query = params.toString();
      window.location.href = `/search/${query ? "?" + query : ""}`;
    });
  }

  /* -------------------------------------------
     7. Categories Page Live Filter
  ------------------------------------------- */
  function initCategoriesLiveSearch() {
    const grid = document.querySelector(".categories-part .service-grid");
    const input = document.querySelector('.Hero-section input[name="service"]');
    if (!grid || !input) return;

    const cards = Array.from(grid.querySelectorAll(".service-card"));
    const emptyMsg = document.createElement("p");
    emptyMsg.className = "sf-empty-msg";
    emptyMsg.textContent = "No matching categories found. Try another keyword.";
    emptyMsg.hidden = true;
    grid.after(emptyMsg);

    input.addEventListener("input", () => {
      const q = input.value.trim().toLowerCase();
      let visibleCount = 0;

      cards.forEach((card) => {
        const title = (card.querySelector("h3")?.textContent || "").toLowerCase();
        const match = !q || title.includes(q);
        card.style.display = match ? "" : "none";
        if (match) visibleCount++;
      });

      emptyMsg.hidden = visibleCount > 0;
    });
  }

  /* -------------------------------------------
     8. About Page Stat Counter & Smooth Scroll
  ------------------------------------------- */
  function initAboutAnimations() {
    const seeMore = document.querySelector(".see-more");
    const inforSection = document.querySelector(".infor");
    if (seeMore && inforSection) {
      seeMore.addEventListener("click", (e) => {
        e.preventDefault();
        inforSection.scrollIntoView({ behavior: "smooth" });
      });
    }

    const statNumbers = document.querySelectorAll(".stats-section .stat-number");
    if (!statNumbers.length || !("IntersectionObserver" in window)) return;

    const animateValue = (el) => {
      const raw = el.textContent.trim();
      const numMatch = raw.replace(/,/g, "").match(/\d+/);
      if (!numMatch) return;
      const target = parseInt(numMatch[0], 10);
      const suffix = raw.replace(/[\d,\s]/g, "");
      const duration = 1100;
      const start = performance.now();

      function tick(now) {
        const progress = Math.min((now - start) / duration, 1);
        const eased = 1 - Math.pow(1 - progress, 3);
        const val = Math.floor(target * eased);
        el.textContent = val.toLocaleString() + suffix;
        if (progress < 1) requestAnimationFrame(tick);
      }
      requestAnimationFrame(tick);
    };

    const observer = new IntersectionObserver(
      (entries) => {
        entries.forEach((entry) => {
          if (entry.isIntersecting) {
            animateValue(entry.target);
            observer.unobserve(entry.target);
          }
        });
      },
      { threshold: 0.4 }
    );

    statNumbers.forEach((el) => observer.observe(el));
  }

  document.addEventListener("DOMContentLoaded", () => {
    initNavbarAuth();
    initLanguageSwitcher();
    initMobileNav();
    initBackToTop();
    initHomeSearch();
    initCategoriesLiveSearch();
    initAboutAnimations();
  });

  // Keep reference to rootPrefix for debugging/future extensions
  window.SF_CONFIG = { isSubPage, rootPrefix, pagesPrefix };
})();
