/* ServiceFinder KH — Contact & Provider Form Client Validation */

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
    /* 1. Contact Us Form */
    const contactForm = document.querySelector(".main .box form");
    if (contactForm) {
      contactForm.addEventListener("submit", (e) => {
        const nameInput = contactForm.querySelector('input[name="full_name"]');
        const msgInput = contactForm.querySelector('textarea[name="message"]');
        const name = (nameInput?.value || "").trim();
        const msg = (msgInput?.value || "").trim();

        if (name.length < 2) {
          e.preventDefault();
          return showInlineBanner(contactForm, "Please enter your full name.", true);
        }
        if (msg.length < 10) {
          e.preventDefault();
          return showInlineBanner(
            contactForm,
            "Please enter a message of at least 10 characters.",
            true
          );
        }
      });
    }

    /* 2. Provider Registration Form */
    const providerForm = document.querySelector(".provider-form");
    if (providerForm) {
      providerForm.addEventListener("submit", (e) => {
        const phone = (document.getElementById("phone")?.value || "").trim();
        const rate = parseFloat(
          document.getElementById("starting-rate")?.value || "0"
        );

        if (phone.replace(/\D/g, "").length < 8) {
          e.preventDefault();
          return showInlineBanner(
            providerForm,
            "Please enter a valid phone number (at least 8 digits).",
            true
          );
        }
        if (!rate || rate < 1) {
          e.preventDefault();
          return showInlineBanner(
            providerForm,
            "Please enter a valid starting rate in USD.",
            true
          );
        }
      });
    }
  });
})();
