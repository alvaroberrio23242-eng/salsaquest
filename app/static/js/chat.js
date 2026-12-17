(function () {
  "use strict";
  var boton = document.createElement("button");
  boton.id = "chat-boton";
  boton.type = "button";
  boton.setAttribute("aria-label", "Abrir chat de Ruta Salsera");
  boton.textContent = "💬";

  var panel = document.createElement("div");
  panel.id = "chat-panel";
  panel.hidden = true;
  panel.setAttribute("role", "dialog");
  panel.setAttribute("aria-label", "Chat de Ruta Salsera");

  var cab = document.createElement("div");
  cab.className = "chat-cab";
  cab.textContent = "Guía de Ruta Salsera";
  var msgs = document.createElement("div");
  msgs.id = "chat-msgs";
  msgs.setAttribute("aria-live", "polite");
  var form = document.createElement("form");
  form.id = "chat-form";
  var entrada = document.createElement("input");
  entrada.type = "text";
  entrada.maxLength = 300;
  entrada.placeholder = "Pregunta sobre salsa en Medellín…";
  entrada.setAttribute("aria-label", "Tu pregunta");
  var enviar = document.createElement("button");
  enviar.type = "submit";
  enviar.textContent = "Enviar";
  form.appendChild(entrada);
  form.appendChild(enviar);
  panel.appendChild(cab);
  panel.appendChild(msgs);
  panel.appendChild(form);

  function agregar(texto, clase, fuentes) {
    var d = document.createElement("div");
    d.className = "chat-msg " + clase;
    d.textContent = texto;
    if (fuentes && fuentes.length) {
      var f = document.createElement("div");
      f.className = "chat-fuentes";
      fuentes.forEach(function (s) {
        if (s.url && /^https?:\/\//i.test(s.url)) {
          var a = document.createElement("a");
          a.href = s.url;
          a.target = "_blank";
          a.rel = "noopener noreferrer";
          a.textContent = s.nombre;
          f.appendChild(a);
        }
      });
      if (f.childNodes.length) d.appendChild(f);
    }
    msgs.appendChild(d);
    msgs.scrollTop = msgs.scrollHeight;
  }

  function abrir(mostrar) {
    panel.hidden = !mostrar;
    if (mostrar) {
      if (!msgs.childNodes.length) {
        agregar("¡Hola! Pregúntame por bares, eventos y lugares salseros.", "chat-bot");
      }
      entrada.focus();
    } else {
      boton.focus();
    }
  }

  boton.addEventListener("click", function () { abrir(panel.hidden); });
  document.addEventListener("keydown", function (e) {
    if (e.key === "Escape" && !panel.hidden) abrir(false);
  });

  form.addEventListener("submit", function (e) {
    e.preventDefault();
    var texto = entrada.value.trim();
    if (!texto) return;
    agregar(texto, "chat-yo");
    entrada.value = "";
    enviar.disabled = true;
    fetch("/api/chat", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ mensaje: texto })
    })
      .then(function (r) {
        return r.json().then(function (d) { return d; });
      })
      .then(function (d) {
        if (d.success) agregar(d.respuesta, "chat-bot", d.fuentes);
        else agregar(d.message || "No pude responder.", "chat-bot");
      })
      .catch(function () {
        agregar("No pude conectar. Intenta de nuevo.", "chat-bot");
      })
      .then(function () {
        enviar.disabled = false;
        entrada.focus();
      });
  });

  document.body.appendChild(boton);
  document.body.appendChild(panel);
})();