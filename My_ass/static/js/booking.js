/* ServiceFinder KH — Live Booking Summary & Client Validation */

(function () {
  "use strict";

  document.addEventListener("DOMContentLoaded", () => {
    const pkgSelect = document.getElementById("package-select");
    const dateInput = document.getElementById("date-input");
    const timeInput = document.getElementById("time-input");
    const sumPkg = document.getElementById("sum-package");
    const sumDate = document.getElementById("sum-date");
    const sumTime = document.getElementById("sum-time");
    const sumFee = document.getElementById("sum-fee");
    const sumTotal = document.getElementById("sum-total");
    const form = document.getElementById("booking-checkout-form");

    if (!form || !pkgSelect) return;

    // 1. Set date min = today and pre-fill from URL params
    const today = new Date();
    const todayStr = today.toISOString().split("T")[0];
    if (dateInput) dateInput.min = todayStr;

    const params = new URLSearchParams(window.location.search);
    if (params.get("package")) {
      const match = Array.from(pkgSelect.options).find(
        (o) => o.value === params.get("package")
      );
      if (match) pkgSelect.value = match.value;
    }

    if (params.get("date") && dateInput) {
      dateInput.value = params.get("date");
    } else if (dateInput && !dateInput.value) {
      const tomorrow = new Date(today);
      tomorrow.setDate(today.getDate() + 1);
      dateInput.value = tomorrow.toISOString().split("T")[0];
    }

    if (params.get("time") && timeInput) {
      const matchTime = Array.from(timeInput.options).find(
        (o) => o.value === params.get("time")
      );
      if (matchTime) timeInput.value = matchTime.value;
    }

    // 2. Sync right-side live summary card
    function syncSummary() {
      const opt = pkgSelect.options[pkgSelect.selectedIndex];
      const price = Number(opt?.dataset.price || 35).toFixed(2);
      if (sumPkg) sumPkg.textContent = opt?.dataset.label || opt?.textContent || "";
      if (sumDate) sumDate.textContent = dateInput?.value || "Select a date";
      if (sumTime) sumTime.textContent = timeInput?.value || "09:00 AM";
      if (sumFee) sumFee.textContent = "$" + price;
      if (sumTotal) sumTotal.textContent = "$" + price;
    }

    pkgSelect.addEventListener("change", syncSummary);
    dateInput?.addEventListener("change", syncSummary);
    timeInput?.addEventListener("change", syncSummary);
    syncSummary();

    // 3. Validate phone before submitting POST to Django backend
    form.addEventListener("submit", (e) => {
      const phone = (
        document.getElementById("customer-phone")?.value || ""
      ).trim();
      const digitsOnly = phone.replace(/\D/g, "");

      if (digitsOnly.length < 8) {
        e.preventDefault();
        if (window.showToast) {
          window.showToast(
            "Please enter a valid phone number (at least 8 digits).",
            "error"
          );
        }
        document.getElementById("customer-phone")?.focus();
      }
    });
  });
})();
