# 🦜 Pepe habla inglés

Juego web gratuito para que niños aprendan **inglés** jugando, con la mascota **Pepe el loro**. Estilo Lingokids: colorido, con pronunciación en voz, animaciones y estrellitas de recompensa.

## ✨ Características

- **6 temas:** Animales, Colores, Números, Comida, Familia y Cuerpo.
- **Modo Aprender** 📖 — tarjetas con imagen, palabra en inglés y en español. El juego *pronuncia* cada palabra en voz alta.
- **Modo Jugar** 🎮 — escucha la palabra en inglés y toca la imagen correcta. Da estrellas, sonidos, confeti y ánimo en español.
- **Instalable (PWA):** se agrega a la pantalla de inicio del celular y **funciona sin conexión** tras la primera carga.
- Diseño pensado para niños: botones grandes, colores tropicales y respeto por *reducir movimiento*.

## 🚀 Publicar en Vercel (recomendado)

Es un sitio **estático de un solo archivo**, no requiere build.

1. Subí este contenido a un repositorio de GitHub (con `index.html` en la raíz).
2. En [vercel.com/new](https://vercel.com/new) importá el repo.
3. Deploy sin configurar nada. Queda en `https://<tu-proyecto>.vercel.app`.

Cada `git push` redespliega automáticamente.

### Alternativa: GitHub Pages

Settings → Pages → Source: `main` / `root`. Queda en `https://<usuario>.github.io/<repo>`.

## 💻 Correr localmente

El service worker necesita un servidor (no abrir el archivo con `file://`):

```bash
python3 -m http.server 8000
# abrir http://localhost:8000
```

## 🛠️ Tecnología

- HTML, CSS y JavaScript puro (sin frameworks ni dependencias).
- Voz con la **Web Speech API** del navegador (suena mejor en Chrome/Safari con voces en inglés instaladas).
- Efectos de sonido con **Web Audio API** (generados, sin archivos).
- Tipografías: Fredoka + Nunito (Google Fonts).

## 📁 Estructura

```
index.html        # el juego completo
manifest.json     # configuración PWA
sw.js             # service worker (offline)
icons/            # íconos de la app
```

## 📄 Licencia

Uso libre educativo. Los emojis son del sistema operativo de cada dispositivo.

## Novedades v12

- Camino de 12 lecciones guiadas y 6 charlas con guion (`TALK` en `index.html`).
- Repaso espaciado: cada palabra sube o baja de nivel y vuelve cuando toca.
- Estrellas guardadas, ropa para Pepe y álbum de stickers.
- Zona de papás (⚙️): progreso, palabras difíciles y ajustes.
- El progreso se guarda en `localStorage`, solo en el dispositivo.
- La página se carga primero de la red, así que las versiones nuevas aparecen al recargar.

## Voz y charlas (v16)

- `audio/`: frases grabadas de Pepe. Se regeneran con `tools/voces.py` si cambian los textos.
- `tools/charlas.txt`: las 40 charlas con guion (pregunta, opciones y respuesta de Pepe). Van incrustadas en `index.html`.
- El juego no usa IA en línea ni servidor.

## Escenario, juegos y vocabulario (v17)

- Pepe animado en SVG (`pepeSVG`) sobre 11 escenarios (`SCENES`). Al escuchar se acerca a la pantalla (`#play.ear`).
- 20 temas y 216 palabras. Los 14 temas nuevos salen de `tools/vocabulario.txt`.
- Juegos: atrapar, escondidas, sombras, armar palabras, sí o no, burbujas, parejas y carrera (`GAMES`).
