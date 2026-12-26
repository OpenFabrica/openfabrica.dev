(function () {
  "use strict";

  const PAGE_SIZE = 8;
  const catalog = document.getElementById("game-catalog");
  const pagination = document.getElementById("game-pagination");
  const cards = Array.from(catalog.children);
  const filterButtons = Array.from(document.querySelectorAll("[data-category-filter]"));

  function readView() {
    const parameters = new URLSearchParams(location.search);
    const category = parameters.get("category");
    const page = parameters.get("page") || "";
    return {
      category: filterButtons.some((button) => button.dataset.categoryFilter === category) ? category : "all",
      page: /^[1-9]\d{0,3}$/.test(page) ? Number(page) : 1,
    };
  }

  function urlOf({ category, page }) {
    const parameters = new URLSearchParams();
    if (category !== "all") parameters.set("category", category);
    if (page > 1) parameters.set("page", String(page));
    const query = parameters.toString();
    return query ? `?${query}` : location.pathname;
  }

  function createPageButton(label, page, isDisabled) {
    const button = document.createElement("button");
    button.type = "button";
    button.className = "page-btn";
    button.textContent = label;
    button.dataset.page = String(page);
    button.disabled = isDisabled;
    return button;
  }

  function renderPagination(page, pageCount) {
    pagination.hidden = pageCount === 1;
    const numberButtons = Array.from({ length: pageCount }, (_, index) => {
      const button = createPageButton(String(index + 1), index + 1, false);
      if (index + 1 === page) button.setAttribute("aria-current", "page");
      return button;
    });
    pagination.replaceChildren(
      createPageButton(pagination.dataset.previousLabel, page - 1, page === 1),
      ...numberButtons,
      createPageButton(pagination.dataset.nextLabel, page + 1, page === pageCount)
    );
  }

  function render() {
    const view = readView();
    const matches = cards.filter((card) => view.category === "all" || card.dataset.category === view.category);
    const pageCount = Math.max(1, Math.ceil(matches.length / PAGE_SIZE));
    const page = Math.min(view.page, pageCount);
    const visible = new Set(matches.slice((page - 1) * PAGE_SIZE, page * PAGE_SIZE));
    cards.forEach((card) => (card.hidden = !visible.has(card)));
    filterButtons.forEach((button) =>
      button.setAttribute("aria-pressed", String(button.dataset.categoryFilter === view.category))
    );
    renderPagination(page, pageCount);
  }

  function openView(view) {
    history.pushState(null, "", urlOf(view));
    render();
  }

  filterButtons.forEach((button) =>
    button.addEventListener("click", () => openView({ category: button.dataset.categoryFilter, page: 1 }))
  );

  pagination.addEventListener("click", (event) => {
    const button = event.target.closest("[data-page]");
    if (!button) return;
    openView({ category: readView().category, page: Number(button.dataset.page) });
    pagination.querySelector('[aria-current="page"]').focus({ preventScroll: true });
    document.getElementById("game-filters").scrollIntoView();
  });

  window.addEventListener("popstate", render);
  render();
})();
