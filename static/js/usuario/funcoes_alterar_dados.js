// funcoes_perfil.js
// Centraliza formatações e init handlers para tela de alteração de dados

export const ufMap = {
  "AC": "Acre","AL": "Alagoas","AP": "Amapá","AM": "Amazonas","BA": "Bahia",
  "CE": "Ceará","DF": "Distrito Federal","ES": "Espírito Santo","GO": "Goiás",
  "MA": "Maranhão","MT": "Mato Grosso","MS": "Mato Grosso do Sul","MG": "Minas Gerais",
  "PA": "Pará","PB": "Paraíba","PR": "Paraná","PE": "Pernambuco","PI": "Piauí",
  "RJ": "Rio de Janeiro","RN": "Rio Grande do Norte","RS": "Rio Grande do Sul",
  "RO": "Rondônia","RR": "Roraima","SC": "Santa Catarina","SP": "São Paulo",
  "SE": "Sergipe","TO": "Tocantins"
};

/* ------------------ formatadores puros (testáveis) ------------------ */
export function formatCPF(digits) {
  digits = String(digits).replace(/\D/g, '').slice(0, 11);
  const p1 = digits.slice(0, 3);
  const p2 = digits.slice(3, 6);
  const p3 = digits.slice(6, 9);
  const p4 = digits.slice(9, 11);
  let formatted = '';
  if (p1) formatted += p1;
  if (p2) formatted += '.' + p2;
  if (p3) formatted += '.' + p3;
  if (p4) formatted += '-' + p4;
  return formatted;
}

export function formatCEP(digits) {
  digits = String(digits).replace(/\D/g, '').slice(0, 8);
  const p1 = digits.slice(0, 5);
  const p2 = digits.slice(5, 8);
  let formatted = '';
  if (p1) formatted += p1;
  if (p2) formatted += '-' + p2;
  return formatted;
}

export function formatTelefone(digits) {
  digits = String(digits || '').replace(/\D/g, '');
  const ddd = digits.slice(0, 2);
  const parte1 = digits.slice(2, 7);
  const parte2 = digits.slice(7, 11);
  let formatted = '';
  if (ddd) formatted += `(${ddd}) `;
  if (parte1) formatted += parte1;
  if (parte2) formatted += `-${parte2}`;
  return formatted;
}

/* ------------------ inits (cada um auto-attacha em DOMContentLoaded) ------------------ */

export function initCPFInput() {
  document.addEventListener('DOMContentLoaded', () => {
    const cpf = document.getElementById('cpf');
    const erroCpf = document.getElementById('erro-cpf');
    if (!cpf) return;

    cpf.addEventListener('input', function () {
      const digits = this.value.replace(/\D/g, '').slice(0, 11);
      this.value = formatCPF(digits);
      if (erroCpf) { erroCpf.textContent = ''; erroCpf.style.display = 'none'; }
    });
    cpf.addEventListener('paste', function (e) {
      const pasted = (e.clipboardData || window.clipboardData).getData('text');
      const digits = pasted.replace(/\D/g, '').slice(0, 11);
      this.value = formatCPF(digits);
      e.preventDefault();
      if (erroCpf) { erroCpf.textContent = ''; erroCpf.style.display = 'none'; }
    });
  });
}

export function initTelefone() {
  document.addEventListener('DOMContentLoaded', () => {
    const telefone = document.getElementById('telefone');
    if (!telefone) return;
    telefone.addEventListener('input', function () {
      const raw = this.value.replace(/\D/g, '');
      const cursor = this.selectionStart;
      const digitsBeforeCursor = this.value.slice(0, cursor).replace(/\D/g, '').length;
      this.value = formatTelefone(raw);
      // restaurar cursor
      let pos = 0, counted = 0;
      for (let i = 0; i < this.value.length; i++) {
        if (/\d/.test(this.value[i])) counted++;
        if (counted >= digitsBeforeCursor) { pos = i + 1; break; }
      }
      this.setSelectionRange(pos, pos);
    });
  });
}

export function initDataNascimentoInput() {
  document.addEventListener('DOMContentLoaded', () => {
    const dataInput = document.getElementById('data_nascimento');
    if (!dataInput) return;
    dataInput.addEventListener('input', function () {
      let v = this.value.replace(/\D/g, '');
      if (v.length > 2) v = v.slice(0, 2) + '/' + v.slice(2);
      if (v.length > 5) v = v.slice(0, 5) + '/' + v.slice(5, 9);
      this.value = v;
    });
    dataInput.addEventListener('paste', function (e) {
      const pasted = (e.clipboardData || window.clipboardData).getData('text');
      let digits = pasted.replace(/\D/g, '').slice(0, 8);
      let formatted = digits;
      if (digits.length > 2) formatted = digits.slice(0, 2) + '/' + digits.slice(2);
      if (digits.length > 4) formatted = formatted.slice(0, 5) + '/' + digits.slice(4, 8);
      this.value = formatted;
      e.preventDefault();
    });
  });
}

export function initCEPInput() {
  document.addEventListener('DOMContentLoaded', () => {
    const cep = document.getElementById('cep');
    const logradouroInput = document.getElementById('logradouro');
    const bairroInput = document.getElementById('bairro');
    const cidadeInput = document.getElementById('cidade');
    const ufInput = document.getElementById('estado');
    const erroCep = document.getElementById('erro-cep');
    if (!cep) return;

    async function buscarCEP(cepDigits) {
      try {
        const response = await fetch(`https://viacep.com.br/ws/${cepDigits}/json/`);
        const data = await response.json();
        if (data.erro) throw new Error('CEP não encontrado');
        if (logradouroInput) logradouroInput.value = data.logradouro || '';
        if (bairroInput) bairroInput.value = data.bairro || '';
        if (cidadeInput) cidadeInput.value = data.localidade || '';
        if (ufInput) {
          const nomeUF = ufMap[data.uf];
          const option = Array.from(ufInput.options).find(opt => opt.text.trim() === nomeUF);
          if (option) option.selected = true;
          else {
            const optByValue = Array.from(ufInput.options).find(opt => (opt.value || '').toUpperCase() === (data.uf || '').toUpperCase());
            if (optByValue) optByValue.selected = true;
            else ufInput.selectedIndex = 0;
          }
        }
        if (erroCep) { erroCep.textContent = ''; erroCep.style.display = 'none'; }
      } catch (err) {
        console.error(err);
        if (logradouroInput) logradouroInput.value = '';
        if (bairroInput) bairroInput.value = '';
        if (cidadeInput) cidadeInput.value = '';
        if (ufInput) ufInput.selectedIndex = 0;
        if (erroCep) { erroCep.textContent = 'CEP não encontrado.'; erroCep.style.display = 'block'; }
      }
    }

    cep.addEventListener('input', function () {
      let digits = this.value.replace(/\D/g, '').slice(0, 8);
      this.value = formatCEP(digits);
      if (digits.length === 8) buscarCEP(digits);
      else {
        if (logradouroInput) logradouroInput.value = '';
        if (bairroInput) bairroInput.value = '';
        if (cidadeInput) cidadeInput.value = '';
        if (ufInput) ufInput.selectedIndex = 0;
        if (erroCep) { erroCep.textContent = ''; erroCep.style.display = 'none'; }
      }
    });

    cep.addEventListener('paste', function (e) {
      const pasted = (e.clipboardData || window.clipboardData).getData('text');
      const digits = pasted.replace(/\D/g, '').slice(0, 8);
      this.value = formatCEP(digits);
      e.preventDefault();
      if (digits.length === 8) buscarCEP(digits);
    });
  });
}

/* init principal para validações e controle de submit (sem senha) */
export function initProfileEdit() {
  document.addEventListener('DOMContentLoaded', () => {
    const form = document.querySelector('form.formulario') || document.getElementById('form-alterar-dados') || document.querySelector('form');
    if (!form) return;

    const nome = document.getElementById('nome');
    const sobrenome = document.getElementById('sobrenome');
    const nomeUsuario = document.getElementById('nome_usuario');
    const email = document.getElementById('email');
    const submitButton = form.querySelector('button[type="submit"]');
    const erroEmail = document.getElementById('erro-email-js');

    function disableButton() { if (!submitButton) return; submitButton.classList.add('btn-disabled'); submitButton.disabled = true; }
    function enableButton() { if (!submitButton) return; submitButton.classList.remove('btn-disabled'); submitButton.disabled = false; }

    function checkRequireds() {
      const missing = !nome?.value?.trim() || !sobrenome?.value?.trim() || !nomeUsuario?.value?.trim() || !email?.value?.trim();
      if (missing) disableButton(); else enableButton();
    }

    function validateEmailInput() {
      if (!email) return true;
      const value = email.value.trim();
      const emailRegex = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
      if (value === '') { if (erroEmail) { erroEmail.textContent = ''; erroEmail.style.display = 'none'; } return true; }
      if (!emailRegex.test(value)) { if (erroEmail) { erroEmail.textContent = 'Email inválido.'; erroEmail.style.display = 'block'; } return false; }
      if (erroEmail) { erroEmail.textContent = ''; erroEmail.style.display = 'none'; }
      return true;
    }

    // limpa erros quando usuário digita
    function clearErrorOnInput(inputId, errorId) {
      const input = document.getElementById(inputId);
      const error = document.getElementById(errorId);
      if (!input || !error) return;
      input.addEventListener('input', () => { error.textContent = ''; error.style.display = 'none'; input.classList.remove('is-invalid'); });
    }
    clearErrorOnInput('nome', 'erro-nome');
    clearErrorOnInput('sobrenome', 'erro-sobrenome');
    clearErrorOnInput('nome_usuario', 'erro-nome-usuario');
    clearErrorOnInput('email', 'erro-email-backend');

    if (email) email.addEventListener('input', () => { validateEmailInput(); checkRequireds(); });
    if (nome) nome.addEventListener('input', checkRequireds);
    if (sobrenome) sobrenome.addEventListener('input', checkRequireds);
    if (nomeUsuario) nomeUsuario.addEventListener('input', checkRequireds);

    form.addEventListener('submit', function (e) {
      const emailOk = validateEmailInput();
      const missing = !nome?.value?.trim() || !sobrenome?.value?.trim() || !nomeUsuario?.value?.trim() || !email?.value?.trim();
      if (!emailOk || missing) {
        e.preventDefault();
        if (!emailOk && erroEmail) { erroEmail.textContent = 'Corrija o e-mail antes de enviar.'; erroEmail.style.display = 'block'; }
        if (missing) {
          if (!nome.value.trim()) nome.focus();
          else if (!sobrenome.value.trim()) sobrenome.focus();
          else if (!nomeUsuario.value.trim()) nomeUsuario.focus();
          else if (!email.value.trim()) email.focus();
        } else if (!emailOk) email.focus();
        disableButton();
      } else enableButton();
    });

    // checa estado inicial
    checkRequireds();
  });
}