/* Hira Teknik Servis - Minimal vanilla JS (right-side drawer + FAQ accordion) */
(function () {
  if ("scrollRestoration" in history) {
    history.scrollRestoration = "manual";
  }
  if (!window.location.hash) {
    window.scrollTo({ top: 0, behavior: "auto" });
  }

  var toggle = document.querySelector("[data-menu-toggle]");
  var closeBtn = document.querySelector("[data-menu-close]");
  var drawer = document.querySelector("[data-mobile-nav]");
  var backdrop = document.querySelector("[data-menu-backdrop]");

  function setDrawerOpen(open) {
    if (!drawer || !toggle) return;
    drawer.classList.toggle("is-open", open);
    drawer.setAttribute("aria-hidden", String(!open));
    toggle.setAttribute("aria-expanded", String(open));
    document.body.classList.toggle("menu-open", open);
    if (backdrop) {
      if (open) {
        backdrop.hidden = false;
        requestAnimationFrame(function () {
          backdrop.classList.add("is-open");
        });
      } else {
        backdrop.classList.remove("is-open");
        setTimeout(function () {
          if (!drawer.classList.contains("is-open")) backdrop.hidden = true;
        }, 260);
      }
    }
  }

  if (toggle && drawer) {
    toggle.addEventListener("click", function () {
      setDrawerOpen(!drawer.classList.contains("is-open"));
    });
    if (closeBtn) {
      closeBtn.addEventListener("click", function () {
        setDrawerOpen(false);
      });
    }
    if (backdrop) {
      backdrop.addEventListener("click", function () {
        setDrawerOpen(false);
      });
    }
    drawer.querySelectorAll("a").forEach(function (link) {
      link.addEventListener("click", function () {
        setDrawerOpen(false);
      });
    });
    drawer.querySelectorAll("[data-drawer-acc]").forEach(function (btn) {
      btn.addEventListener("click", function () {
        var group = btn.closest(".drawer-group");
        if (!group) return;
        var willOpen = !group.classList.contains("is-open");
        drawer.querySelectorAll(".drawer-group.is-open").forEach(function (openGroup) {
          openGroup.classList.remove("is-open");
          var openBtn = openGroup.querySelector("[data-drawer-acc]");
          if (openBtn) openBtn.setAttribute("aria-expanded", "false");
        });
        if (willOpen) {
          group.classList.add("is-open");
          btn.setAttribute("aria-expanded", "true");
        }
      });
    });
    document.addEventListener("keydown", function (e) {
      if (e.key === "Escape" && drawer.classList.contains("is-open")) {
        setDrawerOpen(false);
      }
    });
  }

  // WhatsApp quick service form on /iletisim/
  var waForm = document.querySelector("[data-wa-form]");
  if (waForm) {
    waForm.addEventListener("submit", function (e) {
      e.preventDefault();
      var fd = new FormData(waForm);
      var msg =
        "Merhaba, Hira Teknik Servis için servis talebi oluşturmak istiyorum.\n" +
        "Ad Soyad: " + (fd.get("name") || "") + "\n" +
        "Telefon: " + (fd.get("phone") || "") + "\n" +
        "İlçe: " + (fd.get("district") || "") + "\n" +
        "Hizmet: " + (fd.get("service") || "") + "\n" +
        "Not: " + (fd.get("note") || "-");
      window.open("https://wa.me/905492121914?text=" + encodeURIComponent(msg), "_blank", "noopener,noreferrer");
    });
  }

  document.querySelectorAll("[data-faq-trigger]").forEach(function (btn) {
    btn.addEventListener("click", function () {
      var item = btn.closest(".faq-item");
      if (!item) return;
      var willOpen = !item.classList.contains("is-open");

      document.querySelectorAll(".faq-item.is-open").forEach(function (openItem) {
        openItem.classList.remove("is-open");
        var openBtn = openItem.querySelector("[data-faq-trigger]");
        if (openBtn) openBtn.setAttribute("aria-expanded", "false");
      });

      if (willOpen) {
        item.classList.add("is-open");
        btn.setAttribute("aria-expanded", "true");
      }
    });
  });
})();
