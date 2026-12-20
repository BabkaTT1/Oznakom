// ==== Калькулятор примерной стоимости ====

const BASE_PRICES = {
  cake: 900,       // ₽ за 1 кг
  cupcake: 130,    // ₽ за 1 шт.
  cookie: 45       // ₽ за 1 шт.
};

const MIN_ORDER = {
  cake: 1,         // кг
  cupcake: 6,      // шт.
  cookie: 10       // шт.
};

const els = {
  category: document.getElementById('calcCategory'),
  weight: document.getElementById('calcWeight'),
  cupcakeQty: document.getElementById('calcCupcakeQty'),
  cookieQty: document.getElementById('calcCookieQty'),
  price: document.getElementById('calcPrice'),
  breakdown: document.getElementById('calcBreakdown'),
  orderBtn: document.getElementById('calcOrder')
};

const cakeField = document.querySelector('.calc-cake');
const cupcakeField = document.querySelector('.calc-cupcake');
const cookieField = document.querySelector('.calc-cookie');

const checks = {
  decor: document.getElementById('chDecor'),
  inscription: document.getElementById('chInscription'),
  berries: document.getElementById('chBerries'),
  pack: document.getElementById('chPack'),
  urgent: document.getElementById('chUrgent')
};

function formatRub(n) {
  return Math.round(n).toLocaleString('ru-RU') + ' ₽';
}

function getFlavorMultiplier() {
  const checked = document.querySelector('input[name="flavor"]:checked');
  return checked ? parseFloat(checked.value) : 1;
}

function toggleFields() {
  const cat = els.category.value;
  cakeField.style.display = cat === 'cake' ? '' : 'none';
  cupcakeField.style.display = cat === 'cupcake' ? '' : 'none';
  cookieField.style.display = cat === 'cookie' ? '' : 'none';
}

function calculate() {
  const cat = els.category.value;
  let qty, baseLabel;

  if (cat === 'cake') {
    qty = Math.max(MIN_ORDER.cake, parseFloat(els.weight.value) || MIN_ORDER.cake);
    baseLabel = `${qty} кг × ${formatRub(BASE_PRICES.cake)}`;
  } else if (cat === 'cupcake') {
    qty = Math.max(MIN_ORDER.cupcake, parseInt(els.cupcakeQty.value) || MIN_ORDER.cupcake);
    baseLabel = `${qty} шт. × ${formatRub(BASE_PRICES.cupcake)}`;
  } else {
    qty = Math.max(MIN_ORDER.cookie, parseInt(els.cookieQty.value) || MIN_ORDER.cookie);
    baseLabel = `${qty} шт. × ${formatRub(BASE_PRICES.cookie)}`;
  }

  let base = qty * BASE_PRICES[cat];

  const flavorMult = getFlavorMultiplier();
  const flavorAdd = base * (flavorMult - 1);
  base *= flavorMult;

  const breakdown = [];
  breakdown.push(['Основа', baseLabel]);
  if (flavorAdd > 0) breakdown.push(['Насыщенность вкуса', '+' + formatRub(flavorAdd)]);

  let extra = 0;

  // Процентные допы
  const percentExtra = [];
  if (checks.decor.checked) percentExtra.push({ name: 'Сложный декор', pct: 15 });
  if (checks.urgent.checked) percentExtra.push({ name: 'Срочный заказ', pct: 20 });

  percentExtra.forEach(p => {
    const sum = base * p.pct / 100;
    extra += sum;
    breakdown.push([p.name, '+' + formatRub(sum)]);
  });

  // Фиксированные допы
  const fixedExtra = [];
  if (checks.inscription.checked) fixedExtra.push({ name: 'Надпись на заказ', sum: 500 });
  if (checks.berries.checked) fixedExtra.push({ name: 'Свежие ягоды', sum: 700 });
  if (checks.pack.checked) fixedExtra.push({ name: 'Подарочная упаковка', sum: 400 });

  fixedExtra.forEach(f => {
    extra += f.sum;
    breakdown.push([f.name, '+' + formatRub(f.sum)]);
  });

  const total = base + extra;

  els.price.textContent = formatRub(total);

  els.breakdown.innerHTML = breakdown
    .map(([name, val]) => `<li><span>${name}</span><span>${val}</span></li>`)
    .join('');

  return { cat, qty, total, breakdown };
}

// ==== События ====
els.category.addEventListener('change', () => {
  toggleFields();
  calculate();
});

[els.weight, els.cupcakeQty, els.cookieQty].forEach(inp => {
  inp.addEventListener('input', calculate);
});

document.querySelectorAll('input[name="flavor"]').forEach(r => {
  r.addEventListener('change', calculate);
});

Object.values(checks).forEach(c => {
  c.addEventListener('change', calculate);
});

// ==== Перенос расчёта в форму заказа ====
els.orderBtn.addEventListener('click', () => {
  const { cat, qty, total } = calculate();

  // Открываем модальное окно (функция из script.js)
  const modal = document.getElementById('orderModal');
  if (modal) {
    modal.classList.add('is-open');
    modal.setAttribute('aria-hidden', 'false');
    document.body.style.overflow = 'hidden';
  }

  // Предзаполняем форму
  const form = document.getElementById('orderForm');
  if (!form) return;

  const catNames = { cake: 'Торт', cupcake: 'Капкейки', cookie: 'Печенье' };
  form.category.value = catNames[cat] || 'Другое';

  const desc = form.description;
  const summary = cat === 'cake'
    ? `Торт, ${qty} кг`
    : cat === 'cupcake'
      ? `Капкейки, ${qty} шт.`
      : `Печенье, ${qty} шт.`;

  desc.value = `${summary}. Примерная стоимость по калькулятору: ${formatRub(total)}. `;
  desc.focus();
});

// ==== Старт ====
toggleFields();
calculate();