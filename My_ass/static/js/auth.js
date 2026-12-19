/* ServiceFinder KH — Login & Registration Client Validation */

(function () {
  "use strict";

  function showFormError(form, msg) {
    let errBox = form.querySelector(".sf-form-error");
    if (!errBox) {
      errBox = document.createElement("div");
      errBox.className = "sf-form-error";
      form.prepend(errBox);
    }
    errBox.textContent = msg;
    errBox.hidden = false;
  }

  function clearFormError(form) {
    const errBox = form.querySelector(".sf-form-error");
    if (errBox) errBox.hidden = true;
  }

  // Expose role switcher & password toggle for register.html
  window.selectRole = function (btn) {
    document
      .querySelectorAll(".account-type-button")
      .forEach((b) => b.classList.remove("active"));
    btn.classList.add("active");
    const roleInput = document.getElementById("account-role");
    if (roleInput) roleInput.value = btn.textContent.trim();
  };

  window.togglePassword = function (inputId, trigger) {
    const input = document.getElementById(inputId);
    if (!input) return;
    const isHidden = input.type === "password";
    input.type = isHidden ? "text" : "password";

    if (trigger.tagName === "BUTTON") {
      trigger.textContent = isHidden ? "Hide" : "Show";
    } else {
      trigger.classList.toggle("fa-eye-slash", !isHidden);
      trigger.classList.toggle("fa-eye", isHidden);
    }
  };

  document.addEventListener("DOMContentLoaded", () => {
    /* 1. Register Page */
    const registerCard = document.querySelector(".register-card");
    if (registerCard) {
      const form = registerCard.querySelector("form");

      form?.addEventListener("submit", (e) => {
        clearFormError(form);

        const fullname = (document.getElementById("fullname")?.value || "").trim();
        const phone = (document.getElementById("phone")?.value || "").trim();
        const password = document.getElementById("password")?.value || "";
        const confirm = document.getElementById("confirm-password")?.value || "";
        const terms = document.getElementById("terms")?.checked;

        if (fullname.length < 2) {
          e.preventDefault();
          return showFormError(form, "Please enter your full name.");
        }
        if (phone.replace(/\D/g, "").length < 7) {
          e.preventDefault();
          return showFormError(form, "Please enter a valid Cambodian phone number.");
        }
        if (password.length < 6) {
          e.preventDefault();
          return showFormError(form, "Password must be at least 6 characters long.");
        }
        if (password !== confirm) {
          e.preventDefault();
          return showFormError(form, "Passwords do not match. Please check again.");
        }
        if (!terms) {
          e.preventDefault();
          return showFormError(form, "Please agree to the Terms and Conditions.");
        }
      });
    }

    /* 2. Login Page */
    const loginForm = document.querySelector(".login-form");
    if (loginForm) {
      const passInput = document.getElementById("password");
      if (passInput && !passInput.parentElement.querySelector(".sf-pass-toggle")) {
        const wrapper = document.createElement("div");
        wrapper.className = "sf-pass-wrap";
        passInput.parentNode.insertBefore(wrapper, passInput);
        wrapper.appendChild(passInput);

        const toggleBtn = document.createElement("button");
        toggleBtn.type = "button";
        toggleBtn.className = "sf-pass-toggle";
        toggleBtn.textContent = "Show";
        toggleBtn.addEventListener("click", () =>
          window.togglePassword("password", toggleBtn)
        );
        wrapper.appendChild(toggleBtn);
      }

      loginForm.addEventListener("submit", (e) => {
        clearFormError(loginForm);

        const username = (document.getElementById("username")?.value || "").trim();
        const password = document.getElementById("password")?.value || "";

        if (!username || password.length < 4) {
          e.preventDefault();
          return showFormError(
            loginForm,
            "Please enter your username/email and password."
          );
        }
      });
    }
  });
})();
