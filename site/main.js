// Progressive enhancement: everything works and is visible without this file.
(() => {
  const root = document.documentElement;
  root.classList.replace("no-js", "js");
  const reduce = matchMedia("(prefers-reduced-motion: reduce)").matches;

  // Scroll reveal
  const reveals = document.querySelectorAll(".reveal");
  if ("IntersectionObserver" in window && !reduce) {
    const io = new IntersectionObserver((entries) => {
      for (const e of entries) if (e.isIntersecting) { e.target.classList.add("is-in"); io.unobserve(e.target); }
    }, { rootMargin: "0px 0px -8% 0px", threshold: 0.08 });
    reveals.forEach((el) => io.observe(el));
  } else {
    reveals.forEach((el) => el.classList.add("is-in"));
  }

  // Header shadow on scroll
  const header = document.querySelector(".site-header");
  const onScroll = () => header.classList.toggle("is-scrolled", scrollY > 8);
  addEventListener("scroll", onScroll, { passive: true });
  onScroll();

  // Active nav link per section
  const links = [...document.querySelectorAll('.nav-link[href^="#"]')]; // skip language switch link
  const sections = links.map((a) => document.querySelector(a.getAttribute("href")));
  if ("IntersectionObserver" in window) {
    const nav = new IntersectionObserver((entries) => {
      for (const e of entries) {
        if (!e.isIntersecting) continue;
        for (const a of links) {
          if (a.getAttribute("href") === "#" + e.target.id) a.setAttribute("aria-current", "true");
          else a.removeAttribute("aria-current");
        }
      }
    }, { rootMargin: "-45% 0px -50% 0px" });
    sections.forEach((s) => s && nav.observe(s));
  }

  // Mobile menu
  const btn = document.querySelector(".menu-btn");
  const menu = document.getElementById("mobile-nav");
  const setMenu = (open) => {
    btn.setAttribute("aria-expanded", String(open));
    btn.setAttribute("aria-label", open ? "Close menu" : "Open menu");
    menu.hidden = !open;
  };
  btn.addEventListener("click", () => setMenu(btn.getAttribute("aria-expanded") !== "true"));
  menu.addEventListener("click", (e) => e.target.closest("a") && setMenu(false));
  addEventListener("keydown", (e) => {
    if (e.key === "Escape" && !menu.hidden) { setMenu(false); btn.focus(); }
  });
  matchMedia("(min-width: 48rem)").addEventListener("change", (m) => m.matches && setMenu(false));

  // Product tabs
  // Tab roles are added here so the no-JS page is a plain list of all panels.
  const tabs = [...document.querySelectorAll(".tab")];
  const panels = tabs.map((t) => document.getElementById(t.getAttribute("aria-controls")));
  if (tabs.length) tabs[0].parentElement.setAttribute("role", "tablist");
  tabs.forEach((t, i) => {
    t.setAttribute("role", "tab");
    panels[i].setAttribute("role", "tabpanel");
    panels[i].setAttribute("aria-labelledby", t.id);
  });
  const indicator = document.querySelector(".tab-indicator");
  const moveIndicator = (tab) => {
    indicator.style.width = tab.offsetWidth + "px";
    indicator.style.transform = `translateX(${tab.offsetLeft - tab.parentElement.scrollLeft}px)`;
  };
  const select = (i, focus) => {
    tabs.forEach((t, j) => {
      const on = i === j;
      t.setAttribute("aria-selected", String(on));
      t.tabIndex = on ? 0 : -1;
      panels[j].hidden = !on;
      panels[j].classList.toggle("is-active", on);
      if (on) panels[j].querySelectorAll(".reveal").forEach((el) => el.classList.add("is-in"));
    });
    moveIndicator(tabs[i]);
    if (focus) { tabs[i].focus(); tabs[i].scrollIntoView({ block: "nearest", inline: "nearest" }); }
  };
  tabs.forEach((t, i) => {
    t.addEventListener("click", () => select(i));
    t.addEventListener("keydown", (e) => {
      const k = { ArrowRight: 1, ArrowLeft: -1 }[e.key];
      if (k) { e.preventDefault(); select((i + k + tabs.length) % tabs.length, true); }
      if (e.key === "Home") { e.preventDefault(); select(0, true); }
      if (e.key === "End") { e.preventDefault(); select(tabs.length - 1, true); }
    });
  });
  if (tabs.length) {
    select(0);
    tabs[0].parentElement.addEventListener("scroll", () => moveIndicator(tabs.find((t) => t.tabIndex === 0)), { passive: true });
    addEventListener("resize", () => moveIndicator(tabs.find((t) => t.tabIndex === 0)));
    document.fonts && document.fonts.ready.then(() => moveIndicator(tabs.find((t) => t.tabIndex === 0)));
  }

  // Brand tiles open their product tab
  document.querySelectorAll("[data-open-tab]").forEach((a) =>
    a.addEventListener("click", () => {
      const i = tabs.findIndex((t) => t.id === a.dataset.openTab);
      if (i >= 0) select(i);
    })
  );

  // Cursor glow on cards
  if (!reduce && matchMedia("(hover: hover)").matches) {
    document.querySelectorAll(".card").forEach((c) =>
      c.addEventListener("pointermove", (e) => {
        const r = c.getBoundingClientRect();
        c.style.setProperty("--mx", e.clientX - r.left + "px");
        c.style.setProperty("--my", e.clientY - r.top + "px");
      })
    );
  }

  // Re-stagger cards when switching tabs
  tabs.forEach((t, i) => t.addEventListener("click", () => {
    if (reduce) return;
    panels[i].querySelectorAll(".reveal").forEach((el) => { el.classList.remove("is-in"); void el.offsetWidth; el.classList.add("is-in"); });
  }));

  // Skeleton: reveal each image once loaded (or failed), shimmer until then
  document.querySelectorAll(".skel").forEach((box) => {
    const img = box.querySelector("img");
    const done = () => box.classList.add("is-loaded");
    if (!img || (img.complete && img.naturalWidth)) done();
    else { img.addEventListener("load", done, { once: true }); img.addEventListener("error", done, { once: true }); }
  });

  // Endless strip: clone items until each track is at least as wide as the screen (no gap on 2K/4K)
  const tracks = document.querySelectorAll(".conveyor-track");
  const fillTracks = () => tracks.forEach((tr) => {
    const set = [...tr.children].slice(0, 12);
    while (tr.scrollWidth < innerWidth + 200) set.forEach((li) => { const c = li.cloneNode(true); c.querySelector("img").alt = ""; tr.append(c); });
  });
  fillTracks();
  addEventListener("resize", fillTracks, { passive: true });

  // Footer year
  document.querySelectorAll("[data-year]").forEach((el) => (el.textContent = new Date().getFullYear()));

  // Count-up years (real values only; starts 40 below target)
  const counters = document.querySelectorAll("[data-count]");
  if (!reduce && "IntersectionObserver" in window) {
    const co = new IntersectionObserver((entries) => {
      for (const e of entries) {
        if (!e.isIntersecting) continue;
        co.unobserve(e.target);
        const end = +e.target.dataset.count, start = end - 40, t0 = performance.now(), dur = 900;
        const tick = (now) => {
          const p = Math.min(1, (now - t0) / dur);
          e.target.textContent = Math.round(start + (end - start) * (1 - Math.pow(1 - p, 3)));
          if (p < 1) requestAnimationFrame(tick);
        };
        requestAnimationFrame(tick);
      }
    }, { threshold: 0.6 });
    counters.forEach((c) => co.observe(c));
  }
})();
