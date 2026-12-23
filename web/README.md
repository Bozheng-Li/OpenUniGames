English · <a href="README.zh.md">Chinese</a>

# Origami Campus — Web Playtest

This folder is the Unity WebGL export of Origami Campus (Community Edition). It is a static site: no backend, API key, or special response headers are required.

## Play locally

- **Download:** download this branch or folder as a ZIP, unzip it completely, and open `index.html` in desktop Chrome. Keep `Build/`, `StreamingAssets/`, and `Flight.jpg` beside `index.html`.
- **Static server (recommended):** run `python3 -m http.server 8000` in this folder, then open `http://localhost:8000/` in a desktop browser.

The first load is about 174 MiB and needs WebGL 2 and WebAssembly. Keep the relative folder layout and the case of every file name.

Choose a paper cat or paper figure, enter a player ID, and enter Zhejiang Gongshang University. Exploration can visit Xiasha, Jiaogong Road, or Tonglu; the story starts from Xiasha. Controls are listed in the in-game settings. On touch devices, play in landscape. Duo play over the local network is not available in the browser; use the desktop or mobile build for duo.

Progress is stored in the current browser. Open the game from the same folder or URL each time, and avoid private windows. Clearing site data removes local progress.

## Static hosting

Place this folder as-is at the root or a subdirectory of a static site. No application server, external assets, decompression headers, or account is needed. Keep file-name case, and allow the site to run scripts, WebAssembly, and Blob resources. If the browser restricts local files, serve the folder over HTTP.
