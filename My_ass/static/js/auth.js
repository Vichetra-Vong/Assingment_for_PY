/* ServiceFinder KH — Login & Registration Logic (pages/login.html & pages/register.html) */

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

  // Expose role switcher & password toggle for pages/register.html
  window.selectRole = function (btn) {
    document
      .querySelectorAll(".account-type-button")
      .forEach((b) => b.classList.remove("active"));
    btn.classList.add("active");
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
    /* -------------------------------------------
       1. Register Page (pages/register.html)
    ------------------------------------------- */
    const registerCard = document.querySelector(".register-card");
    if (registerCard) {
      const form = registerCard.querySelector("form");

      // Ensure password toggle buttons are visible even without Font Awesome CDN
      registerCard.querySelectorAll(".password-field").forEach((wrap) => {
        const input = wrap.querySelector("input");
        const icon = wrap.querySelector(".show-password");
        if (input && icon) {
          const btn = document.createElement("button");
          btn.type = "button";
          btn.className = "sf-pass-toggle";
          btn.textContent = "Show";
          btn.addEventListener("click", () =>
            window.togglePassword(input.id, btn)
          );
          icon.replaceWith(btn);
        }
      });

      form?.addEventListener("submit", (e) => {
        e.preventDefault();
        clearFormError(form);

        const fullname = (document.getElementById("fullname")?.value || "").trim();
        const phone = (document.getElementById("phone")?.value || "").trim();
        const email = (document.getElementById("email")?.value || "").trim();
        const password = document.getElementById("password")?.value || "";
        const confirm = document.getElementById("confirm-password")?.value || "";
        const terms = document.getElementById("terms")?.checked;
        const role =
          document.querySelector(".account-type-button.active")?.textContent.trim() ||
          "Customer";

        if (fullname.length < 2) {
          return showFormError(form, "Please enter your full name.");
        }
        if (phone.replace(/\D/g, "").length < 7) {
          return showFormError(form, "Please enter a valid Cambodian phone number.");
        }
        if (password.length < 6) {
          return showFormError(form, "Password must be at least 6 characters long.");
        }
        if (password !== confirm) {
          return showFormError(form, "Passwords do not match. Please check again.");
        }
        if (!terms) {
          return showFormError(form, "Please agree to the Terms and Conditions.");
        }

        // Save registered user locally
        try {
          const users = JSON.parse(localStorage.getItem("sf_users") || "[]");
          users.push({ fullname, phone: "+855 " + phone, email, password, role });
          localStorage.setItem("sf_users", JSON.stringify(users));
        } catch {
          // Ignore storage quota issues
        }

        if (window.showToast) {
          window.showToast("Account created! Redirecting to login...", "success");
        }
        setTimeout(() => {
          window.location.href = "/login/";
        }, 850);
      });
    }

    /* -------------------------------------------
       2. Login Page (pages/login.html)
    ------------------------------------------- */
    const loginForm = document.querySelector(".login-form");
    if (loginForm) {
      // Add Show/Hide toggle to password input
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
        e.preventDefault();
        clearFormError(loginForm);

        const username = (document.getElementById("username")?.value || "").trim();
        const password = document.getElementById("password")?.value || "";

        if (!username || password.length < 4) {
          return showFormError(
            loginForm,
            "Please enter your username and a password (at least 4 characters)."
          );
        }

        // Check registered accounts if present
        let matchedUser = null;
        try {
          const users = JSON.parse(localStorage.getItem("sf_users") || "[]");
          const existing = users.find(
            (u) =>
              u.email.toLowerCase() === username.toLowerCase() ||
              u.fullname.toLowerCase() === username.toLowerCase()
          );
          if (existing) {
            if (existing.password !== password) {
              return showFormError(
                loginForm,
                "Incorrect password for this account. Please try again."
              );
            }
            matchedUser = { name: existing.fullname, role: existing.role };
          }
        } catch {
          // Fallback to demo login
        }

        const sessionUser = matchedUser || { name: username, role: "Customer" };
        try {
          localStorage.setItem("sf_current_user", JSON.stringify(sessionUser));
        } catch {
          // Ignore storage issues
        }

        if (window.showToast) {
          window.showToast(`Welcome back, ${sessionUser.name}!`, "success");
        }
        setTimeout(() => {
          window.location.href = "/";
        }, 700);
      });
    }
  });
})();
