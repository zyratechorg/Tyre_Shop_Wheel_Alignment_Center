document.addEventListener("DOMContentLoaded", () => {
  // Sticky Navbar
  const navbar = document.querySelector(".navbar-grip");
  if (navbar) {
    window.addEventListener("scroll", () => {
      if (window.scrollY > 50) {
        navbar.classList.add("scrolled");
      } else {
        navbar.classList.remove("scrolled");
      }
    });
  }

  // Theme Toggle
  const themeToggle = document.getElementById("theme-toggle");
  if (themeToggle) {
    const currentTheme = localStorage.getItem("theme") || "light";
    document.documentElement.setAttribute("data-theme", currentTheme);
    updateThemeIcon(currentTheme);

    themeToggle.addEventListener("click", () => {
      let theme = document.documentElement.getAttribute("data-theme");
      let newTheme = theme === "dark" ? "light" : "dark";
      document.documentElement.setAttribute("data-theme", newTheme);
      localStorage.setItem("theme", newTheme);
      updateThemeIcon(newTheme);
    });
  }

  function updateThemeIcon(theme) {
    const icon = themeToggle.querySelector("i");
    if (icon) {
      if (theme === "dark") {
        icon.className = "fas fa-sun";
      } else {
        icon.className = "fas fa-moon";
      }
    }
  }

  // RTL Toggle
  const rtlToggle = document.getElementById("rtl-toggle");
  const rtlStyleLink = document.getElementById("rtl-style");
  if (rtlToggle) {
    const isRtl = localStorage.getItem("rtl") === "true";
    setRtlMode(isRtl);

    rtlToggle.addEventListener("click", () => {
      const currentlyRtl = document.documentElement.getAttribute("dir") === "rtl";
      setRtlMode(!currentlyRtl);
    });
  }

  function setRtlMode(enable) {
    if (enable) {
      document.documentElement.setAttribute("dir", "rtl");
      document.documentElement.setAttribute("lang", "ar");
      localStorage.setItem("rtl", "true");
      if (rtlStyleLink) rtlStyleLink.removeAttribute("disabled");
    } else {
      document.documentElement.removeAttribute("dir");
      document.documentElement.setAttribute("lang", "en");
      localStorage.setItem("rtl", "false");
      if (rtlStyleLink) rtlStyleLink.setAttribute("disabled", "true");
    }
  }

  // Scroll Reveal Animations
  const revealElements = document.querySelectorAll(".fade-up-element, .reveal-left, .reveal-right, .zoom-in-element");
  const observerOptions = {
    threshold: 0.15,
    rootMargin: "0px 0px -50px 0px"
  };

  const revealObserver = new IntersectionObserver((entries, observer) => {
    entries.forEach(entry => {
      if (entry.isIntersecting) {
        entry.target.classList.add("visible");
        observer.unobserve(entry.target);
      }
    });
  }, observerOptions);

  revealElements.forEach(element => {
    revealObserver.observe(element);
  });

  // Animated Counter Logic
  const counters = document.querySelectorAll(".counter-num");
  const counterObserver = new IntersectionObserver((entries, observer) => {
    entries.forEach(entry => {
      if (entry.isIntersecting) {
        const target = entry.target;
        const targetNum = parseInt(target.getAttribute("data-target"), 10);
        let currentNum = 0;
        const increment = Math.ceil(targetNum / 50);
        const timer = setInterval(() => {
          currentNum += increment;
          if (currentNum >= targetNum) {
            target.innerText = targetNum + (target.getAttribute("data-suffix") || "");
            clearInterval(timer);
          } else {
            target.innerText = currentNum + (target.getAttribute("data-suffix") || "");
          }
        }, 30);
        observer.unobserve(target);
      }
    });
  }, observerOptions);

  counters.forEach(counter => {
    counterObserver.observe(counter);
  });

  // Booking Form Submission Handling
  const appointmentForm = document.getElementById("gripnova-booking-form");
  if (appointmentForm) {
    appointmentForm.addEventListener("submit", (e) => {
      e.preventDefault();
      const submitBtn = appointmentForm.querySelector("button[type='submit']");
      const originalText = submitBtn.innerHTML;
      
      submitBtn.disabled = true;
      submitBtn.innerHTML = '<i class="fas fa-spinner fa-spin me-2"></i>Processing...';
 
      setTimeout(() => {
        submitBtn.innerHTML = '<i class="fas fa-check me-2"></i>Booked Successfully!';
        submitBtn.className = "btn btn-success rounded-pill px-5 py-3 w-100";
        alert("Thank you! Your appointment request has been submitted successfully. GripNova team will contact you shortly.");
        appointmentForm.reset();
        
        setTimeout(() => {
          submitBtn.disabled = false;
          submitBtn.innerHTML = originalText;
          submitBtn.className = "btn-premium px-5 py-3 w-100";
        }, 3000);
      }, 2000);
    });
  }

  // Dynamic Back to Top Button
  const backToTopBtn = document.createElement("button");
  backToTopBtn.id = "back-to-top";
  backToTopBtn.setAttribute("aria-label", "Back to top");
  backToTopBtn.innerHTML = '<i class="fas fa-arrow-up"></i>';
  document.body.appendChild(backToTopBtn);

  window.addEventListener("scroll", () => {
    if (window.scrollY > 300) {
      backToTopBtn.classList.add("visible");
    } else {
      backToTopBtn.classList.remove("visible");
    }
  });

  backToTopBtn.addEventListener("click", () => {
    window.scrollTo({
      top: 0,
      behavior: "smooth"
    });
  });
});
