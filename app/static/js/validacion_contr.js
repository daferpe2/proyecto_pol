function validarPassword(password) {
    const errores = [];

    if (!password) {
        errores.push("La contraseña es obligatoria.");
        return {
            valida: false,
            errores
        };
    }

    if (password.length < 8) {
        errores.push("Debe contener al menos 8 caracteres.");
    }

    if (!/[A-Z]/.test(password)) {
        errores.push("Debe contener al menos una letra mayúscula.");
    }

    if (!/[a-z]/.test(password)) {
        errores.push("Debe contener al menos una letra minúscula.");
    }

    if (!/\d/.test(password)) {
        errores.push("Debe contener al menos un número.");
    }

    if (!/[!@#$%^&*()_+\-=\[\]{};':"\\|,.<>/?]/.test(password)) {
        errores.push("Debe contener al menos un carácter especial.");
    }

    return {
        valida: errores.length === 0,
        errores
    };
}

const form = document.getElementById('form-user-create');
const passwordInput = document.getElementById('password');
const erroresContainer = document.getElementById('errores');

passwordInput.addEventListener('input', () => {
    mostrarErrores();
});

form.addEventListener('submit', (e) => {
    const resultado = validarPassword(passwordInput.value);

    if (!resultado.valida) {
        e.preventDefault();
        mostrarErrores();
    }
});

function mostrarErrores() {
    const resultado = validarPassword(passwordInput.value);

    erroresContainer.innerHTML = '';

    if (resultado.valida) {
        erroresContainer.innerHTML =
            '<li style="color:green;">✓ Contraseña válida</li>';
        return;
    }

    resultado.errores.forEach(error => {
        erroresContainer.innerHTML += `<li>${error}</li>`;
    });
}