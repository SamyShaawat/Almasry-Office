/* Host: mounts the one figure into [data-hairline-host] (the bench's job, minus slider and controls). */
window.hairline = (figure) => {
  const stage = document.querySelector("[data-hairline-host]");
  if (!stage) return;
  stage.querySelectorAll(".figure-fallback").forEach((n) => n.remove());
  HL.inject(document);
  stage.setAttribute("data-hairline", figure.name);
  stage.setAttribute("role", "img");
  stage.setAttribute("aria-label", figure.means);
  const svg = HL.mk("svg", { viewBox: "0 0 400 320", "aria-hidden": "true" }, stage);
  const out = document.querySelector("[data-hairline-read]");
  const read = { set textContent(v) { if (out) out.textContent = v; }, get textContent() { return out ? out.textContent : ""; } };
  figure.mount({ stage, svg, read }, figure.range[1]);
};
