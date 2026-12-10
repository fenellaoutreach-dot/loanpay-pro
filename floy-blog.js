document.addEventListener("DOMContentLoaded", () => {
  const search = document.querySelector("#fb-search");
  const category = document.querySelector("#fj-category");
  if (!search || !category) return;
  const cards = [...document.querySelectorAll(".fb-card[data-category]")];
  const count = document.querySelector("#fb-count");
  const normalize = value => value.toLowerCase().normalize("NFD").replace(/[\u0300-\u036f]/g, "");
  function refresh() {
    const words = normalize(search.value).trim().split(/\s+/);
    let matches = 0;
    for (const card of cards) {
      const inCategory = category.value === "all" || card.dataset.category === category.value;
      card.hidden = !(inCategory && words.every(word => normalize(card.dataset.search).includes(word)));
      if (!card.hidden) matches++;
    }
    count.textContent = matches ? matches + (matches === 1 ? " article" : " articles") : "Aucun article correspondant";
  }
  search.addEventListener("input", refresh);
  category.addEventListener("change", refresh);
  refresh();
});
