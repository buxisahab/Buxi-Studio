# Universal AI Agent Prompt — Buxi Studio Asset Access

Copy and paste the prompt below into **any AI coding agent** (Antigravity, Cursor, Claude Code, Codex, Windsurf, Copilot, etc.) when building a game or 3D app:

```text
You have access to 2,488+ CC0 3D models, PBR textures, and HDRIs via https://github.com/buxisahab/polyhaven-scraper.

First, clone or fetch the scraper tool into `.tools/polyhaven-scraper` (if not already present):
  git clone --depth 1 https://github.com/buxisahab/polyhaven-scraper.git .tools/polyhaven-scraper

Whenever my project needs 3D models, PBR materials, or HDRI lighting:
1. Search assets by keyword/type/polycount:
   python3 .tools/polyhaven-scraper/polyhaven_scraper.py -t models -q "<keyword>" -r 2k -n 10 -o /tmp/assets.json
   (Use -t textures for PBR materials, -t hdris for sky/lighting, or -t all for everything.)

2. Choose ONE of these integration modes depending on my project:
   - **Web / Three.js (Zero-Download Streaming)**: Copy `.tools/polyhaven-scraper/polyhaven_loader.js` into my project and call `loadPolyHavenModel('<ASSET_ID>', { resolution: '2k' })` to stream directly from CDN.
   - **CDN-linked .gltf (Godot / Unity / Unreal / Web)**: Run `python3 .tools/polyhaven-scraper/polyhaven_scraper.py --export-gltf <ASSET_ID> -r 2k` to generate a lightweight `.gltf` with CDN texture URLs.
   - **Local Offline Download (All engines)**: Run `python3 .tools/polyhaven-scraper/polyhaven_scraper.py --download <ASSET_ID> --format gltf --res 2k --out-dir ./assets` (supports `--format gltf|fbx|blend|usd|hdr|exr`) to download the model + `.bin` + all textures into `./assets/<ASSET_ID>/` and wire it directly into my game code.
```
