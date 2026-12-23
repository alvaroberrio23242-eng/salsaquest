window.guardarPuntajeConLead = async function (event) {
  event.preventDefault();
  const form = event.target;
  const boton = form.querySelector('[type="submit"]') || form.querySelector('button');
  const valor = (id) => (document.getElementById(id)?.value || '').trim();
  boton.disabled = true;
  try {
    const res = await fetch('/api/leaderboard', {
      method: 'POST',
      headers: {'Content-Type': 'application/json'},
      body: JSON.stringify({
        nombre_jugador: valor('lead-nombre'),
        whatsapp: valor('lead-whatsapp'),
        email: valor('lead-email'),
        puntaje: typeof puntajeActual === 'number' ? puntajeActual : 0,
        acepta_promociones: document.getElementById('lead-consentimiento').checked
      })
    });
    const data = await res.json().catch(() => ({}));
    if (res.ok) { window.location.reload(); return; }
    alert(data.error || 'No se pudo registrar (' + res.status + ').');
  } catch (e) {
    alert('Error de conexi\u00f3n.');
  }
  boton.disabled = false;
};

(function () {
  const s = document.createElement('style');
  s.id = 'estilo-casillas';
  s.textContent = '#modalRegistroLead .form-check-input{appearance:auto;position:static;float:none;opacity:1;width:18px;height:18px;margin:0 8px 0 0;pointer-events:auto;cursor:pointer}';
  document.head.appendChild(s);
})();
(function () {
  const $ = (id) => document.getElementById(id);
  const form = $('form-captura-lead');
  if (!form) return;
  let modo = 'registro';

  const campoClave = document.createElement('div');
  campoClave.className = 'mb-3';
  campoClave.innerHTML = '<label for="lead-clave" class="form-label text-warning small fw-bold">Clave *</label>' +
    '<input type="password" class="form-control bg-secondary text-white border-0" id="lead-clave" minlength="8" required autocomplete="current-password" placeholder="M\u00ednimo 8 caracteres">';
  $('lead-nombre').parentElement.after(campoClave);

  function poner(nuevo) {
    modo = nuevo;
    const entrar = modo === 'entrar';
    ['lead-whatsapp', 'lead-email'].forEach((id) => { $(id).parentElement.hidden = entrar; });
    ['lead-consentimiento', 'lead-datos'].forEach((id) => { $(id).closest('.form-check').hidden = entrar; });
    $('lead-whatsapp').required = !entrar;
    $('lead-datos').required = !entrar;
    document.querySelector('label[for="lead-nombre"]').textContent = 'Usuario *';
    $('modalLeadLabel').textContent = entrar ? 'Inicia sesi\u00f3n' : 'Crea tu cuenta';
    form.querySelector('[type="submit"], button').textContent = entrar ? 'Entrar' : 'Completar Registro';
  }

  function abrir(nuevo) {
    poner(nuevo);
    bootstrap.Modal.getOrCreateInstance($('modalRegistroLead')).show();
  }
  window.abrirModalRegistro = () => abrir('registro');

  const registrar = document.querySelector('button.rounded-pill[onclick="abrirModalRegistro()"]');
  if (registrar) {
    const b = document.createElement('button');
    b.type = 'button';
    b.className = 'btn btn-outline-warning fw-bold px-3 rounded-pill me-2';
    b.textContent = 'Iniciar sesi\u00f3n';
    b.addEventListener('click', () => { window.location.href = '/entrar'; });
    registrar.before(b);
  }

  window.guardarPuntajeConLead = async function (event) {
    event.preventDefault();
    const boton = form.querySelector('[type="submit"], button');
    boton.disabled = true;
    const datos = {usuario: $('lead-nombre').value.trim(), clave: $('lead-clave').value};
    if (modo === 'registro') {
      datos.whatsapp = $('lead-whatsapp').value.trim();
      datos.email = $('lead-email').value.trim();
      datos.acepta_promociones = $('lead-consentimiento').checked;
      datos.puntaje = typeof puntajeActual === 'number' ? puntajeActual : 0;
    }
    try {
      const res = await fetch(modo === 'entrar' ? '/api/entrar' : '/api/cuenta', {
        method: 'POST',
        headers: {'Content-Type': 'application/json'},
        body: JSON.stringify(datos)
      });
      const data = await res.json().catch(() => ({}));
      if (res.ok) {
        if (data.destino) { window.location.href = data.destino; } else { window.location.reload(); }
        return;
      }
      let aviso = document.getElementById('lead-aviso');
      if (!aviso) {
        aviso = document.createElement('div');
        aviso.id = 'lead-aviso';
        aviso.className = 'alert alert-danger py-2 small';
        form.prepend(aviso);
      }
      aviso.textContent = data.error || 'No se pudo completar (' + res.status + ').';
    } catch (e) {
      alert('Error de conexi\u00f3n.');
    }
    boton.disabled = false;
  };
})();

document.addEventListener('click', function (e) {
  const el = e.target.closest('a, button');
  if (!el || el.closest('#modalRegistroLead, [id*="chat"], [class*="chat"]')) return;
  const detalle = (el.textContent || el.getAttribute('aria-label') || '').replace(/\s+/g, ' ').trim().slice(0, 80);
  if (!detalle) return;
  navigator.sendBeacon('/api/clic', new Blob([JSON.stringify({detalle, pagina: location.pathname})], {type: 'application/json'}));
}, true);
