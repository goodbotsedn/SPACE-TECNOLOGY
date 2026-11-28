const toggle = document.querySelector('.menu-toggle');
const nav = document.querySelector('.nav');
if (toggle && nav) {
  toggle.addEventListener('click', () => {
    const open = nav.classList.toggle('open');
    toggle.setAttribute('aria-expanded', String(open));
  });
  nav.querySelectorAll('a').forEach(link => link.addEventListener('click', () => {
    nav.classList.remove('open');
    toggle.setAttribute('aria-expanded', 'false');
  }));
}

const openModalBtn = document.getElementById('openLicenseModal');
const closeModalBtn = document.getElementById('closeLicenseModal');
const modal = document.getElementById('licenseModal');
const licenseForm = document.getElementById('licenseForm');
const passwordInput = document.getElementById('licensePassword');
const feedback = document.getElementById('licenseFeedback');
const unlockedBox = document.getElementById('downloadUnlocked');

// Cambia estas claves por las contraseñas reales de liberación que uses
const VALID_LICENSE_KEYS = ['SPACE-GB-2026', 'GOODBOTSEND-VIP'];

if (openModalBtn && modal) {
  openModalBtn.addEventListener('click', () => {
    modal.classList.add('open');
    modal.setAttribute('aria-hidden', 'false');
    if (passwordInput) passwordInput.focus();
  });
}

function closeLicenseModal() {
  if (!modal) return;
  modal.classList.remove('open');
  modal.setAttribute('aria-hidden', 'true');
}

if (closeModalBtn) {
  closeModalBtn.addEventListener('click', closeLicenseModal);
}

if (modal) {
  modal.addEventListener('click', (e) => {
    if (e.target === modal) closeLicenseModal();
  });
}

if (licenseForm && passwordInput && feedback && unlockedBox) {
  licenseForm.addEventListener('submit', (e) => {
    e.preventDefault();
    const entered = passwordInput.value.trim();
    if (VALID_LICENSE_KEYS.includes(entered)) {
      feedback.textContent = '';
      unlockedBox.hidden = false;
    } else {
      unlockedBox.hidden = true;
      feedback.textContent = 'Contraseña no válida. Verifica tu clave o solicítala por WhatsApp.';
    }
  });
}
