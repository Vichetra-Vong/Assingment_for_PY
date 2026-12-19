/* ServiceFinder KH — Service Detail Interactions (pages/service-detail.html) */

(function () {
  "use strict";

  document.addEventListener("DOMContentLoaded", () => {
    const packageSelect = document.getElementById("package-select");
    const dateInput = document.getElementById("booking-date");
    const priceDisplay = document.querySelector(".starting-price strong");
    const pricingCards = Array.from(document.querySelectorAll(".pricing-card"));
    const timeButtons = Array.from(document.querySelectorAll(".time-slot"));
    const tabLinks = Array.from(document.querySelectorAll(".detail-tabs a"));
    const bookingForm = document.querySelector(".booking-form");

    const PACKAGE_PRICES = {
      basic: "$15.00",
      standard: "$35.00",
      advanced: "$70.00",
    };

    // 1. Set min date = today and default = tomorrow
    if (dateInput) {
      const today = new Date();
      const todayStr = today.toISOString().split("T")[0];
      dateInput.min = todayStr;

      if (!dateInput.value) {
        const tomorrow = new Date(today);
        tomorrow.setDate(today.getDate() + 1);
        dateInput.value = tomorrow.toISOString().split("T")[0];
      }
    }

    // 2. Hidden time input so chosen slot passes into booking.html?time=...
    let timeHidden = document.getElementById("selected-time-input");
    if (bookingForm && !timeHidden) {
      timeHidden = document.createElement("input");
      timeHidden.type = "hidden";
      timeHidden.id = "selected-time-input";
      timeHidden.name = "time";
      const activeSlot = document.querySelector(".time-slot.active");
      timeHidden.value = activeSlot ? activeSlot.textContent.trim() : "09:00 AM";
      bookingForm.appendChild(timeHidden);
    }

    // 3. Time slot selector
    timeButtons.forEach((btn) => {
      btn.addEventListener("click", () => {
        timeButtons.forEach((b) => b.classList.remove("active"));
        btn.classList.add("active");
        if (timeHidden) timeHidden.value = btn.textContent.trim();
      });
    });

    // 4. Sync package select <-> pricing cards <-> price header
    function syncPackage(value) {
      if (packageSelect) packageSelect.value = value;
      if (priceDisplay && PACKAGE_PRICES[value]) {
        priceDisplay.textContent = PACKAGE_PRICES[value];
      }
      const order = ["basic", "standard", "advanced"];
      pricingCards.forEach((card, i) => {
        card.classList.toggle("selected-tier", order[i] === value);
      });
    }

    if (packageSelect) {
      packageSelect.addEventListener("change", () =>
        syncPackage(packageSelect.value)
      );
      syncPackage(packageSelect.value);
    }

    pricingCards.forEach((card, idx) => {
      const keys = ["basic", "standard", "advanced"];
      card.style.cursor = "pointer";
      card.addEventListener("click", () => {
        if (keys[idx]) {
          syncPackage(keys[idx]);
          if (window.showToast) {
            const name = card.querySelector("h3")?.textContent || "Package";
            window.showToast(`Selected ${name}`, "info");
          }
        }
      });
    });

    // 5. Section tab active highlight on click
    tabLinks.forEach((link) => {
      link.addEventListener("click", () => {
        tabLinks.forEach((l) => l.classList.remove("active"));
        link.classList.add("active");
      });
    });
  });
})();
