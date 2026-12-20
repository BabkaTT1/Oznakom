// Открытие/закрытие модального окна заказа
const modal = document.getElementById('orderModal');
const openers = [document.getElementById('openOrder'), document.getElementById('openOrderHero')];

function openModal() {
  modal.classList.add('is-open');
  modal.setAttribute('aria-hidden', 'false');
  document.body.style.overflow = 'hidden';
  modal.querySelector('select').focus();
}
function closeModal() {
  modal.classList.remove('is-open');
  modal.setAttribute('aria-hidden', 'true');
  document.body.style.overflow = '';
}

openers.forEach(btn => btn && btn.addEventListener('click', openModal));
modal.querySelectorAll('[data-close]').forEach(el => el.addEventListener('click', closeModal));
document.addEventListener('keydown', e => {
  if (e.key === 'Escape' && modal.classList.contains('is-open')) closeModal();
});

// Обработка формы
const form = document.getElementById('orderForm');
const status = document.getElementById('formStatus');

form.addEventListener('submit', async (e) => {
  e.preventDefault();
  status.textContent = '';
  status.className = 'form-status';

  const data = Object.fromEntries(new FormData(form));

  // Простая валидация
  if (!data.category || !data.email || !data.phone || !data.description.trim()) {
    status.textContent = 'Пожалуйста, заполните все поля.';
    status.classList.add('is-error');
    return;
  }
  if (!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(data.email)) {
    status.textContent = 'Проверьте адрес электронной почты.';
    status.classList.add('is-error');
    return;
  }
  if (data.phone.replace(/\D/g, '').length < 10) {
    status.textContent = 'Проверьте номер телефона.';
    status.classList.add('is-error');
    return;
  }

  // Здесь можно отправить данные на сервер / в Telegram / на почту
  // Например: await fetch('/api/order', { method: 'POST', body: JSON.stringify(data) });

  console.log('Заявка:', data);

  status.textContent = 'Спасибо! Мы получили заявку и скоро свяжемся с вами.';
  status.classList.add('is-success');
  form.reset();

  setTimeout(closeModal, 2500);
});