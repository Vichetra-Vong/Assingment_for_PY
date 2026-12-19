/* ServiceFinder KH — Contact & Become a Provider Forms (pages/contact.html & pages/provider-profile.html) */

(function () {
  "use strict";

  function showInlineBanner(form, message, isError = false) {
    let banner = form.querySelector(".sf-form-status");
    if (!banner) {
      banner = document.createElement("div");
      banner.className = "sf-form-status";
      form.prepend(banner);
    }
    banner.className = `sf-form-status ${isError ? "is-error" : "is-success"}`;
    banner.textContent = message;
    banner.hidden = false;
  }

  document.addEventListener("DOMContentLoaded", () => {
    /* -------------------------------------------
       1. Contact Us Form (pages/contact.html)
    ------------------------------------------- */
    const contactForm = document.querySelector(".main .box form");
    if (contactForm) {
      contactForm.addEventListener("submit", (e) => {
        e.preventDefault();

        const nameInput = contactForm.querySelector('input[type="text"]');
        const emailInput = contactForm.querySelector('input[type="email"]');
        const msgInput = contactForm.querySelector("textarea");
        const subjectSelect = contactForm.querySelector("#subject");

        const name = (nameInput?.value || "").trim();
        const email = (emailInput?.value || "").trim();
        const msg = (msgInput?.value || "").trim();

        if (name.length < 2) {
          return showInlineBanner(contactForm, "Please enter your full name.", true);
        }
        if (msg.length < 10) {
          return showInlineBanner(
            contactForm,
            "Please enter a message of at least 10 characters.",
            true
          );
        }

        try {
          const messages = JSON.parse(localStorage.getItem("sf_messages") || "[]");
          messages.push({
            name,
            email,
            subject: subjectSelect?.value || "general",
            message: msg,
            sentAt: new Date().toISOString(),
          });
          localStorage.setItem("sf_messages", JSON.stringify(messages));
        } catch {
          // Ignore storage issues
        }

        showInlineBanner(
          contactForm,
          `✓ Thank you, ${name}! Your message has been sent. Our support team will reply soon.`
        );
        if (window.showToast) {
          window.showToast("Message sent successfully!", "success");
        }
        contactForm.reset();
      });
    }

    /* -------------------------------------------
       2. Provider Registration Form (pages/provider-profile.html)
    ------------------------------------------- */
    const providerForm = document.querySelector(".provider-form");
    if (providerForm) {
      providerForm.addEventListener("submit", (e) => {
        e.preventDefault();

        const name = (document.getElementById("full-name")?.value || "").trim();
        const phone = (document.getElementById("phone")?.value || "").trim();
        const city = document.getElementById("city")?.value || "";
        const category = document.getElementById("category")?.value || "";
        const rate = parseFloat(
          document.getElementById("starting-rate")?.value || "0"
        );

        if (phone.replace(/\D/g, "").length < 8) {
          return showInlineBanner(
            providerForm,
            "Please enter a valid phone number (at least 8 digits).",
            true
          );
        }
        if (!rate || rate < 1) {
          return showInlineBanner(
            providerForm,
            "Please enter a valid starting rate in USD.",
            true
          );
        }

        try {
          const apps = JSON.parse(
            localStorage.getItem("sf_provider_applications") || "[]"
          );
          apps.push({
            name,
            phone,
            city,
            category,
            rate,
            submittedAt: new Date().toISOString(),
          });
          localStorage.setItem("sf_provider_applications", JSON.stringify(apps));
        } catch {
          // Ignore storage issues
        }

        showInlineBanner(
          providerForm,
          `✓ Application received for ${name} (${category} in ${city})! Our onboarding team will contact you within 24 hours.`
        );
        if (window.showToast) {
          window.showToast("Provider application submitted!", "success");
        }
        providerForm.reset();
      });
    }
  });
})();
