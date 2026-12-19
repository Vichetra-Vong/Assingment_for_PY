/* ServiceFinder KH — Live Search, Filter & Sort (pages/search.html) */

(function () {
  "use strict";

  document.addEventListener("DOMContentLoaded", () => {
    const grid = document.querySelector(".provider-service-grid");
    if (!grid) return;

    const searchForm = document.querySelector(".search-box");
    const keywordInput = searchForm?.querySelector('input[name="service"]');
    const locationSelect = searchForm?.querySelector('select[name="location"]');
    const filterForm = document.querySelector(".filter-sidebar form");
    const categoryBoxes = Array.from(
      document.querySelectorAll('.filter-sidebar input[name="category"]')
    );
    const minPriceInput = document.querySelector('input[name="min_price"]');
    const maxPriceInput = document.querySelector('input[name="max_price"]');
    const ratingRadios = Array.from(
      document.querySelectorAll('input[name="rating"]')
    );
    const verifiedBox = document.querySelector('input[name="verified"]');
    const sortSelect = document.getElementById("sort-select");
    const countLabel = document.querySelector(".results-count");

    // Extract structured data from every service card in the DOM
    const cardData = Array.from(grid.querySelectorAll(".service-item-card")).map(
      (el, index) => {
        const category = (
          el.querySelector(".badge-category")?.textContent || ""
        ).trim();
        const title = (
          el.querySelector(".service-name")?.textContent || ""
        ).trim();
        const desc = (
          el.querySelector(".service-desc")?.textContent || ""
        ).trim();
        const provider = (
          el.querySelector(".provider-title")?.textContent || ""
        ).trim();
        const city = (el.querySelector(".provider-city")?.textContent || "")
          .replace("📍", "")
          .trim();
        const ratingText = el.querySelector(".rating-pill")?.textContent || "0";
        const rating = parseFloat(ratingText.match(/[\d.]+/)?.[0] || "0");
        const priceText =
          el.querySelector(".service-price strong")?.textContent || "0";
        const price = parseFloat(priceText.replace(/[^\d.]/g, "") || "0");
        const verified = Boolean(el.querySelector(".badge-verified"));

        // Enhance Details & Book Now links to carry service info
        const bookLink = el.querySelector(".btn-book");
        if (bookLink) {
          const pkgKey = mapCategoryToPackage(category);
          bookLink.href = `/booking/?package=${encodeURIComponent(pkgKey)}`;
        }

        return {
          el,
          index,
          category,
          title,
          desc,
          provider,
          city,
          rating,
          price,
          verified,
          searchable: `${category} ${title} ${desc} ${provider} ${city}`.toLowerCase(),
        };
      }
    );

    function mapCategoryToPackage(cat) {
      const lower = cat.toLowerCase();
      if (lower.includes("plumb")) return "plumbing";
      if (lower.includes("clean")) return "cleaning";
      return "standard";
    }

    // Create empty-state box
    const emptyState = document.createElement("div");
    emptyState.className = "sf-no-results";
    emptyState.hidden = true;
    emptyState.innerHTML = `
      <h3>No matching services found</h3>
      <p>Try adjusting your search keyword, city, or filter selections.</p>
      <button type="button" class="btn-apply sf-clear-all">Reset All Filters</button>
    `;
    grid.after(emptyState);

    function normalizeKeyword(raw) {
      const q = raw.trim().toLowerCase();
      if (q === "plumbing") return "plumb";
      if (q === "home cleaning") return "clean";
      return q;
    }

    function applyFiltersAndSort() {
      const keyword = normalizeKeyword(keywordInput?.value || "");
      const location = (locationSelect?.value || "").trim().toLowerCase();
      const selectedCategories = categoryBoxes
        .filter((cb) => cb.checked)
        .map((cb) => cb.value.toLowerCase());
      const minPrice =
        minPriceInput && minPriceInput.value !== ""
          ? parseFloat(minPriceInput.value)
          : null;
      const maxPrice =
        maxPriceInput && maxPriceInput.value !== ""
          ? parseFloat(maxPriceInput.value)
          : null;
      const selectedRating =
        ratingRadios.find((r) => r.checked)?.value || "all";
      const minRating =
        selectedRating === "all" ? 0 : parseFloat(selectedRating);
      const onlyVerified = Boolean(verifiedBox?.checked);
      const sortBy = sortSelect?.value || "recommended";

      // Filter
      const matched = cardData.filter((item) => {
        if (keyword && !item.searchable.includes(keyword)) return false;
        if (location && !item.city.toLowerCase().includes(location)) return false;
        if (
          selectedCategories.length > 0 &&
          !selectedCategories.some((cat) =>
            item.category.toLowerCase().includes(cat)
          )
        ) {
          return false;
        }
        if (minPrice !== null && item.price < minPrice) return false;
        if (maxPrice !== null && item.price > maxPrice) return false;
        if (item.rating < minRating) return false;
        if (onlyVerified && !item.verified) return false;
        return true;
      });

      // Sort
      matched.sort((a, b) => {
        if (sortBy === "rating") return b.rating - a.rating;
        if (sortBy === "price-low") return a.price - b.price;
        if (sortBy === "price-high") return b.price - a.price;
        return a.index - b.index;
      });

      // Hide all, then append matched in sorted order
      const matchedSet = new Set(matched.map((m) => m.el));
      cardData.forEach((item) => {
        item.el.style.display = matchedSet.has(item.el) ? "" : "none";
      });
      matched.forEach((item) => grid.appendChild(item.el));

      if (countLabel) {
        countLabel.innerHTML = `Showing <strong>${matched.length}</strong> available service${matched.length === 1 ? "" : "s"}`;
      }

      emptyState.hidden = matched.length > 0;
    }

    function resetAll() {
      if (keywordInput) keywordInput.value = "";
      if (locationSelect) locationSelect.value = "";
      categoryBoxes.forEach((cb) => (cb.checked = false));
      if (minPriceInput) minPriceInput.value = "";
      if (maxPriceInput) maxPriceInput.value = "";
      const allRadio = ratingRadios.find((r) => r.value === "all");
      if (allRadio) allRadio.checked = true;
      if (verifiedBox) verifiedBox.checked = false;
      if (sortSelect) sortSelect.value = "recommended";
      applyFiltersAndSort();
    }

    // Read initial URL query params (?service=...&location=...)
    const params = new URLSearchParams(window.location.search);
    const paramService = params.get("service");
    const paramLocation = params.get("location");

    if (paramService && keywordInput) {
      keywordInput.value = paramService;
      const lower = paramService.toLowerCase();
      categoryBoxes.forEach((cb) => {
        if (
          lower.includes(cb.value.toLowerCase()) ||
          (lower.includes("plumb") && cb.value.toLowerCase().includes("plumb"))
        ) {
          cb.checked = true;
        }
      });
    }

    if (paramLocation && locationSelect) {
      const matchOption = Array.from(locationSelect.options).find(
        (opt) => opt.value.toLowerCase() === paramLocation.toLowerCase()
      );
      if (matchOption) {
        locationSelect.value = matchOption.value;
      } else if (keywordInput && !keywordInput.value) {
        keywordInput.value = paramLocation;
      }
    }

    // Bind events
    searchForm?.addEventListener("submit", (e) => {
      e.preventDefault();
      applyFiltersAndSort();
    });
    keywordInput?.addEventListener("input", applyFiltersAndSort);
    locationSelect?.addEventListener("change", applyFiltersAndSort);

    filterForm?.addEventListener("submit", (e) => {
      e.preventDefault();
      applyFiltersAndSort();
      if (window.showToast) window.showToast("Filters applied.", "info");
    });

    filterForm?.addEventListener("reset", () => {
      setTimeout(resetAll, 0);
    });

    categoryBoxes.forEach((cb) =>
      cb.addEventListener("change", applyFiltersAndSort)
    );
    minPriceInput?.addEventListener("input", applyFiltersAndSort);
    maxPriceInput?.addEventListener("input", applyFiltersAndSort);
    ratingRadios.forEach((r) =>
      r.addEventListener("change", applyFiltersAndSort)
    );
    verifiedBox?.addEventListener("change", applyFiltersAndSort);
    sortSelect?.addEventListener("change", applyFiltersAndSort);

    emptyState
      .querySelector(".sf-clear-all")
      ?.addEventListener("click", resetAll);

    // Pagination visual active toggle
    const pageLinks = document.querySelectorAll(".pagination .page-link");
    pageLinks.forEach((link) => {
      link.addEventListener("click", (e) => {
        e.preventDefault();
        if (link.textContent.includes("Prev") || link.textContent.includes("Next")) {
          window.scrollTo({ top: 0, behavior: "smooth" });
          return;
        }
        pageLinks.forEach((l) => l.classList.remove("active"));
        link.classList.add("active");
        window.scrollTo({ top: 0, behavior: "smooth" });
      });
    });

    // Initial run
    applyFiltersAndSort();
  });
})();
