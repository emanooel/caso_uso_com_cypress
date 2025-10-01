function initFormValidation() {
  const nome = document.getElementById('nome');
  const sobrenome = document.getElementById('sobrenome');
  const email = document.getElementById('email');
  const cpf = document.getElementById('cpf');
  const telefone = document.getElementById('telefone');
  const senha = document.getElementById('senha');
  const confirmarSenha = document.getElementById('confirmar_senha');
  const botao = document.getElementById('submit-button');

  if (!nome || !sobrenome || !email || !cpf || !telefone || !senha || !confirmarSenha || !botao) return;

  function checkRequireds() {
    let isValid = true;

    // Nome
    if (nome.value.trim() === "") {
      document.getElementById("erro-nome").style.display = "block";
      isValid = false;
    } else {
      document.getElementById("erro-nome").style.display = "none";
    }

    // Sobrenome
    if (sobrenome.value.trim() === "") {
      document.getElementById("erro-sobrenome").style.display = "block";
      isValid = false;
    } else {
      document.getElementById("erro-sobrenome").style.display = "none";
    }

    // Email
    const emailVal = email.value.trim();
    if (emailVal === "" || !/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(emailVal)) {
      document.getElementById("erro-email-js").style.display = "block";
      isValid = false;
    } else {
      document.getElementById("erro-email-js").style.display = "none";
    }

    // CPF
    if (cpf.value.trim() === "") {
      document.getElementById("erro-cpf").style.display = "block";
      isValid = false;
    } else {
      document.getElementById("erro-cpf").style.display = "none";
    }

    // Telefone
    if (telefone.value.trim() === "") {
      document.getElementById("erro-telefone").style.display = "block";
      isValid = false;
    } else {
      document.getElementById("erro-telefone").style.display = "none";
    }

    // Senha
    if (senha.value.trim().length < 6) {
      document.getElementById("erro-senha").style.display = "block";
      isValid = false;
    } else {
      document.getElementById("erro-senha").style.display = "none";
    }

    // Confirmar senha
    if (confirmarSenha.value.trim() !== senha.value.trim() || confirmarSenha.value.trim() === "") {
      document.getElementById("erro-confirmar-senha").style.display = "block";
      isValid = false;
    } else {
      document.getElementById("erro-confirmar-senha").style.display = "none";
    }

    botao.disabled = !isValid;
  }

  // Adiciona eventos
  [nome, sobrenome, email, cpf, telefone, senha, confirmarSenha].forEach(input => {
    input.addEventListener("input", checkRequireds);
  });

  checkRequireds(); // roda logo ao carregar
}


function checkEmail() {
  const emailInput = document.getElementById('email');
  const erroEmail = document.getElementById('erro-email-js');

  if (!emailInput || !erroEmail) return;

  emailInput.addEventListener('input', function () {
    const value = this.value.trim();

    // Regex simples para verificar estrutura básica do email
    const emailRegex = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;

    if (value === '') {
      erroEmail.textContent = '';
      erroEmail.style.display = 'none';
    } else if (!emailRegex.test(value)) {
      erroEmail.textContent = 'Email inválido. Insira algo como exemplo@dominio.com';
      erroEmail.style.display = 'block';
    } else {
      erroEmail.textContent = '';
      erroEmail.style.display = 'none';
    }

    // Opcional: atualizar botão de submit
    checkRequireds();
  });
}

export function formatCPF(digits) {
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

export function initCPFInput() {
  const cpfInput = document.getElementById('cpf');
  if (!cpfInput) return;

  cpfInput.addEventListener('input', function () {
    let digits = this.value.replace(/\D/g, '').slice(0, 11);
    this.value = formatCPF(digits);
  });

  cpfInput.addEventListener('paste', function (e) {
    const pasted = (e.clipboardData || window.clipboardData).getData('text');
    const digits = pasted.replace(/\D/g, '').slice(0, 11);
    this.value = formatCPF(digits);
    e.preventDefault();
  });
}

export function formatTelefone(digits) {
  // Remove qualquer caractere que não seja número
  digits = digits.replace(/\D/g, '');

  const ddd = digits.slice(0, 2);
  const parte1 = digits.slice(2, 7); // primeiros 5 dígitos do número
  const parte2 = digits.slice(7, 11); // últimos 4 dígitos

  let formatted = '';
  if (ddd) formatted += `(${ddd}) `;
  if (parte1) formatted += parte1;
  if (parte2) formatted += `-${parte2}`;

  return formatted;
}

export function initTelefone() {
  const telefoneInput = document.getElementById('telefone');
  if (!telefoneInput) return;

  telefoneInput.addEventListener('input', function () {
    let digits = this.value.replace(/\D/g, ''); // só números
    let cursorPosition = this.selectionStart;

    // conta quantos dígitos havia antes do cursor
    let digitsBeforeCursor = this.value.slice(0, cursorPosition).replace(/\D/g, '').length;

    this.value = formatTelefone(digits);

    // posiciona o cursor depois do mesmo número de dígitos
    let pos = 0;
    let countedDigits = 0;
    for (let i = 0; i < this.value.length; i++) {
      if (/\d/.test(this.value[i])) countedDigits++;
      if (countedDigits >= digitsBeforeCursor) {
        pos = i + 1;
        break;
      }
    }

    this.setSelectionRange(pos, pos);
  });
}

export function initDataNascimentoInput() {
  const dataInput = document.getElementById('data_nascimento');
  if (!dataInput) return;

  dataInput.addEventListener('input', function () {
    let v = this.value.replace(/\D/g, ''); // remove tudo que não for número

    if (v.length > 2) v = v.slice(0, 2) + '/' + v.slice(2);
    if (v.length > 5) v = v.slice(0, 5) + '/' + v.slice(5, 9); // permite até 4 dígitos do ano

    this.value = v;
  });

  dataInput.addEventListener('paste', function (e) {
    const pasted = (e.clipboardData || window.clipboardData).getData('text');
    let digits = pasted.replace(/\D/g, '').slice(0, 8); // ddmmaaaa
    let formatted = digits;
    if (digits.length > 2) formatted = digits.slice(0, 2) + '/' + digits.slice(2);
    if (digits.length > 4) formatted = formatted.slice(0, 5) + '/' + digits.slice(4, 8);
    this.value = formatted;
    e.preventDefault();
  });
}


function clearErrorOnInput(inputId, errorId) {
  const input = document.getElementById(inputId);
  const error = document.getElementById(errorId);

  if (!input || !error) return;

  input.addEventListener('input', () => {
    error.textContent = '';
    error.style.display = 'none';
    input.classList.remove('is-invalid'); 
  });
}

