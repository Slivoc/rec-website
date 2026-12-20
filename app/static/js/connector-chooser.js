(() => {
  const form = document.querySelector(".chooser-layout");
  const search = form.elements.q;
  const selects = form.querySelectorAll("select");
  const results = form.querySelector(".chooser-results");
  const status = form.querySelector('[role="status"]');
  const submit = form.querySelector('button[type="submit"]');
  const applyLabel = submit.textContent;
  const switchLanguage = document.querySelector("[data-language-switch]");
  let timer;
  let request;
  let showResults = false;

  function viewResults() {
    results.focus({ preventScroll: true });
    results.scrollIntoView({ block: "start" });
  }

  async function refresh(signal) {
    const url = new URL(form.action);
    url.search = "";
    url.hash = "";
    for (const [key, value] of new FormData(form)) {
      if (value.trim()) url.searchParams.set(key, value.trim());
    }

    try {
      const response = await fetch(url, { signal });
      if (!response.ok) throw new Error("Chooser request failed");
      // Reuse the server-rendered options and table, keeping the controls
      // themselves in place so focus and the search caret stay put.
      const html = await response.text();
      if (signal.aborted) return;
      const page = new DOMParser().parseFromString(html, "text/html");
      const updated = page.querySelector(".chooser-layout");
      for (const select of selects) {
        const next = updated.elements[select.name];
        const value = next.value;
        select.replaceChildren(...next.children);
        select.value = value;
        select.disabled = next.disabled;
      }
      results.replaceChildren(...updated.querySelector(".chooser-results").children);
      status.textContent = updated.querySelector('[role="status"]').textContent;
      history.replaceState(history.state, "", url);
      switchLanguage.href = page.querySelector("[data-language-switch]").href;
      // Filtering from a later catalogue page also resets the page metadata.
      const metadata = 'title, meta[name="description"], meta[name="robots"], link[rel="canonical"], link[hreflang], meta[property^="og:"], meta[name^="twitter:"], script[type="application/ld+json"]';
      const current = document.head.querySelectorAll(metadata);
      const next = page.head.querySelectorAll(metadata);
      current.forEach((element, index) => element.replaceWith(next[index]));
      if (showResults) viewResults();
    } catch (error) {
      if (signal.aborted) return;
      // Keep the ordinary GET form usable if the live preview fails.
      status.textContent = status.dataset.error;
      submit.textContent = applyLabel;
    } finally {
      if (!signal.aborted) {
        request = null;
        results.removeAttribute("aria-busy");
      }
    }
  }

  function update(delay = 0) {
    clearTimeout(timer);
    request?.abort();
    request = new AbortController();
    showResults = false;
    submit.textContent = submit.dataset.view;
    status.textContent = status.dataset.loading;
    results.setAttribute("aria-busy", "true");
    timer = setTimeout(() => refresh(request.signal), delay);
  }

  submit.textContent = submit.dataset.view;
  for (const select of selects) select.addEventListener("change", () => update());
  search.addEventListener("input", () => update(300));
  form.querySelector("[data-clear]").addEventListener("click", (event) => {
    if (event.ctrlKey || event.metaKey || event.shiftKey || event.altKey) return;
    event.preventDefault();
    search.value = "";
    for (const select of selects) select.value = "";
    update();
  });
  form.addEventListener("submit", (event) => {
    if (submit.textContent === applyLabel) return;
    event.preventDefault();
    if (request) showResults = true;
    else viewResults();
  });
})();
