/* ServiceFinder KH — Live Booking Checkout & Confirmation (pages/booking.html) */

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
    const modal = document.getElementById("confirm-modal");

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

    // 3. Submit checkout + validation + localStorage record + confirmation modal
    form.addEventListener("submit", (e) => {
      e.preventDefault();

      const customerName = (
        document.getElementById("customer-name")?.value || ""
      ).trim();
      const phone = (
        document.getElementById("customer-phone")?.value || ""
      ).trim();
      const digitsOnly = phone.replace(/\D/g, "");

      if (digitsOnly.length < 8) {
        if (window.showToast) {
          window.showToast("Please enter a valid phone number (at least 8 digits).", "error");
        }
        document.getElementById("customer-phone")?.focus();
        return;
      }

      const refId = "#SF-" + Math.floor(1000 + Math.random() * 9000);
      const paymentMethod =
        form.querySelector('input[name="payment_method"]:checked')?.value ||
        "Cash After Service";

      // Save booking history locally
      try {
        const list = JSON.parse(localStorage.getItem("sf_bookings") || "[]");
        list.push({
          refId,
          customerName,
          phone,
          packageName: sumPkg?.textContent,
          date: sumDate?.textContent,
          time: sumTime?.textContent,
          total: sumTotal?.textContent,
          paymentMethod,
          createdAt: new Date().toISOString(),
        });
        localStorage.setItem("sf_bookings", JSON.stringify(list));
      } catch {
        // Ignore storage quota issues
      }

      // Advance top progress stepper to Step 3 Confirmation
      const pills = document.querySelectorAll(".booking-steps .step-pill");
      if (pills.length >= 3) {
        pills[1].classList.remove("current");
        pills[1].classList.add("done");
        const numEl = pills[1].querySelector(".num");
        if (numEl) numEl.textContent = "✓";
        pills[2].classList.add("current");
      }

      // Fill modal & display
      const modalCustomer = document.getElementById("modal-customer");
      const modalRef = document.getElementById("modal-ref");
      const modalPkg = document.getElementById("modal-pkg");
      const modalWhen = document.getElementById("modal-when");
      const modalPrice = document.getElementById("modal-price");

      if (modalCustomer) modalCustomer.textContent = customerName || "Customer";
      if (modalRef) modalRef.textContent = refId;
      if (modalPkg) modalPkg.textContent = sumPkg?.textContent || "";
      if (modalWhen) {
        modalWhen.textContent = `${sumDate?.textContent} at ${sumTime?.textContent}`;
      }
      if (modalPrice) modalPrice.textContent = sumTotal?.textContent || "";

      if (modal) modal.hidden = false;
      if (window.showToast) {
        window.showToast(`Booking ${refId} confirmed!`, "success");
      }
    });

    // Close modal on backdrop click or Escape key
    modal?.addEventListener("click", (e) => {
      if (e.target === modal) modal.hidden = true;
    });
    document.addEventListener("keydown", (e) => {
      if (e.key === "Escape" && modal && !modal.hidden) {
        modal.hidden = true;
      }
    });
  });
})();
