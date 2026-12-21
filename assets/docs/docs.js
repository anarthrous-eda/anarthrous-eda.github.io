// Use a local index so the same pages can be opened from disk and on GitHub Pages.
(() => {
  const root = document.body.dataset.root;
  const dialog = document.querySelector("dialog");
  const input = document.querySelector("#query");
  const results = document.querySelector("#results");
  const photos = document.querySelectorAll(".prose .zoom, .result .zoom");
  const viewer = document.createElement("dialog");
  if (photos.length && viewer.showModal) {
    viewer.className = "viewer";
    viewer.setAttribute("aria-label", "Enlarged image");
    viewer.innerHTML = `<div class="viewport"></div>
      <div class="caption"><p></p><button type="button">Zoom in</button>
      <button type="button" autofocus>Close</button></div>`;
    document.body.append(viewer);
    const viewport = viewer.querySelector(".viewport");
    viewport.tabIndex = 0;
    viewport.setAttribute("role", "region");
    viewport.setAttribute("aria-label", "Image. Use the arrow keys to pan when zoomed.");
    const [zoom, close] = viewer.querySelectorAll("button");
    function setSize(fit) {
      viewport.classList.toggle("fit", fit);
      zoom.textContent = fit ? "Zoom in" : "Fit image";
      // Start over the first highlighted control on narrow screens.
      const target = viewport.querySelector("i") || viewport.querySelector("img");
      viewport.scrollLeft = target.offsetLeft + (target.offsetWidth - viewport.clientWidth) / 2;
      viewport.scrollTop = target.offsetTop + (target.offsetHeight - viewport.clientHeight) / 2;
    }
    zoom.onclick = () => setSize(!viewport.classList.contains("fit"));
    viewport.onclick = () => zoom.click();
    close.onclick = () => viewer.close();
    viewer.addEventListener("click", e => {
      if (e.target === viewer) viewer.close();
    });
    for (const photo of photos) {
      photo.setAttribute("aria-haspopup", "dialog");
      photo.addEventListener("click", event => {
        if (event.button || event.ctrlKey || event.metaKey || event.shiftKey || event.altKey) return;
        const original = photo.querySelector("img");
        if (!original.naturalWidth) return;
        event.preventDefault();
        const picture = document.createElement("div");
        picture.className = "zoom";
        picture.append(...Array.from(photo.children, child => child.cloneNode(true)));
        const img = picture.querySelector("img");
        img.loading = "eager";
        img.width = original.naturalWidth;
        img.height = original.naturalHeight;
        img.style.setProperty("--zoom-width", Math.min(1800, original.naturalWidth * 1.5) + "px");
        viewport.replaceChildren(picture);
        viewer.querySelector("p").textContent = img.alt;
        viewer.showModal();
        setSize(innerWidth > 760 && original.width < original.naturalWidth * .85);
      });
    }
  }

  // Engineers often type the Greek letters in a parameter name on a Latin keyboard.
  function searchable(text) {
    return text.toLowerCase().replaceAll("ψ", "psi").replaceAll("θ", "theta")
      .replaceAll("ω", "ohm").replace(/[μµ]/g, "u");
  }

  function renderResults() {
    const query = searchable(input.value).trim();
    const terms = query.split(/\s+/).filter(Boolean);
    const matches = [];
    for (const [path, title, heading, text] of guideIndex) {
      if (!query && heading) continue;
      const label = searchable(heading + " " + title);
      const content = searchable(text);
      if (!terms.every(word => label.includes(word) || content.includes(word))) continue;
      // A rail name such as VIN should outrank the same letters inside “moving”.
      const words = new Set((label + " " + content).split(/[^\p{L}\p{N}]+/u));
      const score = terms.reduce((n, word) =>
        n + 2 * Number(words.has(word)) + Number(label.includes(word)), 0);
      matches.push({path, title, heading, text, score});
    }
    matches.sort((a, b) => b.score - a.score);
    results.replaceChildren();
    for (const {path, title, heading, text} of matches.slice(0, 12)) {
      const link = document.createElement("a");
      const name = document.createElement("b");
      const detail = document.createElement("span");
      const url = new URL(root + path, location.href);
      if (url.protocol === "file:") url.pathname += "index.html";
      link.href = url;
      link.addEventListener("click", () => dialog.close());
      name.textContent = heading || title;
      detail.textContent = heading ? title : text.split(". ")[0];
      link.append(name, detail);
      results.append(link);
    }
    results.scrollTop = 0;
    if (!matches.length) {
      const empty = document.createElement("p");
      empty.textContent = "No matches. Try a component name, a menu item or a shorter search.";
      results.append(empty);
    }
  }

  function search() {
    if (viewer.open) viewer.close();
    input.value = "";
    renderResults();
    dialog.showModal();
    input.focus();
  }

  input.addEventListener("input", renderResults);
  document.querySelector("#open-search").addEventListener("click", search);
  document.querySelector("#close-search").addEventListener("click", () => dialog.close());
  document.addEventListener("keydown", event => {
    if ((event.ctrlKey || event.metaKey) && event.key.toLowerCase() === "k") {
      event.preventDefault();
      search();
    }
  });
  dialog.addEventListener("keydown", event => {
    if (event.key === "Escape") {
      event.preventDefault();
      dialog.close();
      return;
    }
    if (event.key === "Enter" && event.target === input) {
      event.preventDefault();
      results.querySelector("a")?.click();
    }
    if (event.key === "ArrowDown" || event.key === "ArrowUp") {
      event.preventDefault();
      const next = event.key === "ArrowDown" ? "nextElementSibling" : "previousElementSibling";
      if (event.target === input) results.querySelector("a")?.focus();
      else (event.target[next] || input).focus();
    }
  });

  const filters = document.querySelectorAll(".filters button");
  for (const button of filters) {
    button.addEventListener("click", () => {
      filters.forEach(item => item.setAttribute("aria-pressed", item === button));
      document.querySelectorAll("[data-level]").forEach(card => {
        card.hidden = button.textContent !== "All" && card.dataset.level !== button.textContent;
      });
    });
  }

  const side = document.querySelector(".side");
  const currentPage = side?.querySelector('[aria-current="page"]');
  if (currentPage && currentPage.offsetTop + currentPage.offsetHeight > side.clientHeight) {
    side.scrollTop = currentPage.offsetTop - side.clientHeight / 2;
  }

  const links = [...document.querySelectorAll(".toc a")];
  if (links.length) {
    const headings = links.map(link => document.getElementById(link.hash.slice(1)));
    function highlightSection() {
      const index = headings.findLastIndex(heading => heading.getBoundingClientRect().top <= 150);
      const end = window.scrollY + window.innerHeight >= document.documentElement.scrollHeight - 2;
      const current = end ? links.length - 1 : index;
      links.forEach((link, i) => {
        if (i === current) link.setAttribute("aria-current", "location");
        else link.removeAttribute("aria-current");
      });
    }
    window.addEventListener("scroll", highlightSection, {passive: true});
    highlightSection();
  }
})();
