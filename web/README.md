English · <a href="README.zh.md">Chinese</a>

# Origami Campus — Web Playtest (v0.5.0)

This folder is the Unity `6000.7.1f1` WebGL export of **Origami Campus (Community Edition v0.5.0)**. It is a pure static site: no backend, API key, or special `Content-Encoding` response headers are required.

## Play locally

- **Static server (recommended — unlocks all 15 campuses):** run `python3 -m http.server 8000` in this folder, then open `http://localhost:8000/` in a desktop browser.
- **Offline ZIP:** download this branch or folder as a ZIP, unzip it completely, and open `index.html` in desktop Chrome (the three built-in ZJSU campuses work offline; on-demand `CampusPacks/` require HTTP/HTTPS). Keep `Build/`, `CampusPacks/`, `StreamingAssets/`, and `Flight.jpg` beside `index.html`.

The initial download is about **241 MiB** (62 base64-chunked gzip blocks covering the cover, 3D soft-vinyl cast, Club Studio, History Hall, Photo Mode, and ZJSU's Xiasha, Jiaogong Road, and Tonglu campuses) and needs WebGL 2 and WebAssembly. The other **12 campuses** (GDUT × 4, YNU × 2, SCUT × 2, GDUFE × 2, XISU × 2) stream on demand from `CampusPacks/` (**31–55 MiB** each) when selected over HTTP/HTTPS. Keep the relative folder layout and exact file-name case.

Choose from 13 built-in paper and 3D soft-vinyl characters, enter a player ID, and explore all 6 universities / 15 campuses. Controls are listed in the in-game settings (on GDUFE campuses press **O** for the day/night postcard album). On touch devices, play in landscape. LAN duo play, LAN Club Studio visits, and local VoiceBridge require the desktop or mobile build.

Progress (stamps, trails, and GDUFE postcards) is stored in the current browser's IndexedDB. Open the game from the same URL each time, and avoid private windows. Clearing site data removes local progress.

## Static hosting

Place this folder as-is at the root or a subdirectory of a static site (e.g. GitHub Pages `web` branch). No application server, external assets, decompression headers, or account is needed. Keep `Build/`, `CampusPacks/`, `StreamingAssets/`, and file-name case intact, and allow the site to run scripts, WebAssembly, and Blob resources.
