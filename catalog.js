async function loadCategory(key) {
  try {
    const res = await fetch(`http://localhost:5000/api/catalog/${key}`);
    const page = await res.json();
    if (!res.ok) throw new Error(page.error);

    document.querySelector('.works h2').textContent = page.title;
    document.querySelector('.works__grid').innerHTML = page.works
      .map(src => `<div class="work-card"><img src="${src}" alt="${page.title}"></div>`)
      .join('');

    const blocks = document.querySelectorAll('.flavors__block');
    const groups = Object.entries(page.flavors);
    blocks.forEach((block, i) => {
      const [name, items] = groups[i] || [];
      if (!name) { block.style.display = 'none'; return; }
      block.style.display = '';
      block.querySelector('h3').textContent = name;
      block.querySelector('.chips').innerHTML =
        items.map(f => `<li>${f}</li>`).join('');
    });
  } catch (e) {
    console.warn('Каталог с сервера недоступен, используется статическая разметка:', e.message);
  }
}