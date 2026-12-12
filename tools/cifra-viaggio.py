#!/usr/bin/env python3
"""Mette viaggio dietro una parola d'ordine.

Il repo è pubblico: il quaderno in chiaro non ci deve stare. Questo script
cifra il sorgente (AES-GCM, chiave PBKDF2-SHA256) in viaggio.dat e scrive
viaggio.html come pagina d'ingresso, che decifra nel browser.

Uso:
    uv run --with cryptography tools/cifra-viaggio.py SORGENTE.html PAROLA

Il sorgente in chiaro resta fuori dal repo. La parola non va scritta qui.
"""
import os
import sys
from pathlib import Path

from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC

GIRI = 250_000
RADICE = Path(__file__).resolve().parent.parent

PORTA = """<!doctype html>
<html lang="it">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<meta name="robots" content="noindex">
<meta name="description" content="Un quaderno di Tlon per ripercorrere il 2026 e guardare al 2027, una pagina alla volta.">
<meta property="og:title" content="Il viaggio dell’anno">
<meta property="og:type" content="website">
<meta property="og:url" content="https://www.tlon.it/viaggio">
<title>Il viaggio dell’anno</title>
<style>
* { box-sizing: border-box; }
html, body { height: 100%; margin: 0; }
body { background: #2a6b6b; color: #fff; font: 400 18px/1.5 "IBM Plex Sans Condensed", "Arial Narrow", system-ui, sans-serif; display: grid; place-items: center; padding: 24px; }
main { width: 100%; max-width: 420px; outline: 1px solid #ffffff60; outline-offset: 8px; padding: 28px 24px 32px; }
.sopra { font: 400 11px/1 ui-monospace, Menlo, monospace; letter-spacing: .1em; text-transform: uppercase; color: #FDD721; border-bottom: 1.5px solid #ffffff80; padding-bottom: 12px; margin: 0 0 22px; }
h1 { font-size: clamp(2.4rem, 11vw, 3.4rem); line-height: .95; text-transform: uppercase; margin: 0 0 24px; font-weight: 700; }
h1 span { color: #FDD721; }
label { display: block; font-weight: 600; margin-bottom: 8px; }
input { width: 100%; font: inherit; padding: 12px 14px; border: 1.5px solid #fff; border-radius: 6px; background: #ffffff18; color: #fff; }
input:focus-visible, button:focus-visible { outline: 3px solid #FDD721; outline-offset: 2px; }
button { margin-top: 14px; font: 700 13px/1 ui-monospace, Menlo, monospace; letter-spacing: .1em; text-transform: uppercase; padding: 15px 22px; border: 0; border-radius: 6px; background: #FDD721; color: #1A1918; cursor: pointer; box-shadow: 0 4px 0 #1a4848; }
button:disabled { opacity: .6; cursor: default; }
#esito { min-height: 1.5em; margin: 14px 0 0; font-size: .95rem; color: #FFE9A6; }
</style>
</head>
<body>
<main>
  <p class="sopra">Tlon · Anno 2026 · Da compilare</p>
  <h1>Il <span>viaggio dell’anno</span></h1>
  <form id="porta" autocomplete="off">
    <label for="parola">Parola d’ordine</label>
    <input id="parola" type="password" autocapitalize="off" autocorrect="off" spellcheck="false" autocomplete="off" required>
    <button id="entra" type="submit">Entra</button>
    <p id="esito" role="status"></p>
  </form>
</main>
<script>
(function () {
  var CHIAVE = "viaggio-parola", GIRI = __GIRI__;
  var modulo = document.getElementById("porta"), campo = document.getElementById("parola"),
      tasto = document.getElementById("entra"), esito = document.getElementById("esito"), dati = null;
  function carica() {
    if (!dati) dati = fetch("viaggio.dat", { cache: "no-cache" }).then(function (r) { if (!r.ok) throw new Error("rete"); return r.arrayBuffer(); });
    dati.catch(function () { dati = null; });
    return dati;
  }
  function apri(parola, silenzioso) {
    parola = String(parola || "").trim().toLowerCase();
    if (!parola) return;
    if (!window.crypto || !crypto.subtle) { esito.textContent = "Questo browser non riesce ad aprire la pagina: prova con uno più recente."; return; }
    tasto.disabled = true; if (!silenzioso) esito.textContent = "Apro il quaderno…";
    carica().then(function (buf) {
      var b = new Uint8Array(buf), sale = b.slice(0, 16), iv = b.slice(16, 28), corpo = b.slice(28);
      return crypto.subtle.importKey("raw", new TextEncoder().encode(parola), "PBKDF2", false, ["deriveKey"]).then(function (k) {
        return crypto.subtle.deriveKey({ name: "PBKDF2", salt: sale, iterations: GIRI, hash: "SHA-256" }, k, { name: "AES-GCM", length: 256 }, false, ["decrypt"]);
      }).then(function (k) { return crypto.subtle.decrypt({ name: "AES-GCM", iv: iv }, k, corpo); });
    }).then(function (chiaro) {
      try { localStorage.setItem(CHIAVE, parola); } catch (e) {}
      var html = new TextDecoder().decode(chiaro);
      document.open(); document.write(html); document.close();
    }).catch(function (e) {
      tasto.disabled = false;
      try { localStorage.removeItem(CHIAVE); } catch (e2) {}
      if (e && e.message === "rete") esito.textContent = "Non riesco a scaricare il quaderno: controlla la connessione e riprova.";
      else if (!silenzioso) { esito.textContent = "La parola non è quella giusta. Controlla e riprova."; campo.select(); }
    });
  }
  modulo.addEventListener("submit", function (e) { e.preventDefault(); apri(campo.value, false); });
  var nota = null; try { nota = localStorage.getItem(CHIAVE); } catch (e) {}
  if (nota) apri(nota, true); else { carica(); campo.focus(); }
})();
</script>
</body>
</html>
"""


def main():
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    sorgente, parola = Path(sys.argv[1]), sys.argv[2].strip().lower()
    chiaro = sorgente.read_bytes()
    sale, iv = os.urandom(16), os.urandom(12)
    chiave = PBKDF2HMAC(algorithm=hashes.SHA256(), length=32, salt=sale, iterations=GIRI).derive(parola.encode())
    corpo = AESGCM(chiave).encrypt(iv, chiaro, None)
    (RADICE / "viaggio.dat").write_bytes(sale + iv + corpo)
    (RADICE / "viaggio.html").write_text(PORTA.replace("__GIRI__", str(GIRI)), encoding="utf-8")
    print(f"viaggio.dat {len(corpo) // 1024} KB, viaggio.html riscritta come porta")


if __name__ == "__main__":
    main()
