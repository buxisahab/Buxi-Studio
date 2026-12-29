# Buxi Studio — `buxi-3d` Agent Skill & 3D CDN Browser

An installable **AI Agent Skill (`buxi-3d`)** + **Web Asset Studio (`index.html`)** for searching, streaming, and downloading **2,488+ CC0 3D models, PBR textures, and HDRIs** directly into game engines (**Unity**, **Godot**, **Unreal**, **Three.js / WebGL**).

> Powered by **Sahadat Buxi**.

---

## 1. Install the Skill with One Prompt (Any AI Agent)

Copy and paste this prompt into **any AI coding agent** (Antigravity, Claude Code, Cursor, Codex, Windsurf, Copilot, etc.) to automatically install and activate the `buxi-3d` skill:

```text
Install the `buxi-3d` skill from https://github.com/buxisahab/polyhaven-scraper into my agent's skills directory (located at `skill/buxi-3d/` in the repo, including `SKILL.md` and `scripts/`).

Clone the repo:
  git clone --depth 1 https://github.com/buxisahab/polyhaven-scraper.git /tmp/polyhaven-scraper

Then save/copy `/tmp/polyhaven-scraper/skill/buxi-3d` as my active `buxi-3d` skill so whenever I ask for 3D models, PBR textures/materials, or HDRI skyboxes in any game or 3D project, you automatically search, download, convert to FBX (for Unity), and wire materials using this skill instead of creating placeholder primitives.
```

---

## 2. What the `buxi-3d` Skill Does

Defined in [`skill/buxi-3d/SKILL.md`](skill/buxi-3d/SKILL.md), this skill teaches AI coding agents to:

1. **Search 2,488+ CC0 Assets First** — Never build ugly placeholder boxes when a real photorealistic CC0 model, PBR texture set, or HDRI exists (522 Models, 878 PBR Textures, 1,088 HDRIs).
2. **Download Locally or Stream via CDN**:
   - **Unity / Godot / Unreal (Offline)**: Downloads `.fbx`, `.gltf` (+ `.bin` & textures), `.blend`, `.usd`, `.hdr`, or `.exr` straight into `Assets/PolyHaven/...`.
   - **Three.js / Web (Zero-Download)**: Uses [`polyhaven_loader.js`](polyhaven_loader.js) or `--export-gltf` to stream meshes and textures directly from CDN with zero local asset files.
3. **Auto-Convert Non-FBX Models for Unity**: Converts `.gltf` / `.glb` / `.blend` to `.fbx` via Blender CLI when `.fbx` isn't directly available.
4. **Configure Unity URP Materials, TerrainLayers & Skyboxes**:
   - Marks `*_nor_gl*` as `TextureImporterType.NormalMap`.
   - Wires `_BaseMap`, `_BumpMap`, `_OcclusionMap`, and `_Smoothness` on `Universal Render Pipeline/Lit`.
   - Sets up `TerrainLayer` textures and `Skybox/Panoramic` HDRI lighting.

### Skill Directory Layout
```text
polyhaven-scraper/
├── skill/
│   └── buxi-3d/
│       ├── SKILL.md                  # Agent skill instructions & Unity/Three.js workflows
│       └── scripts/
│           ├── polyhaven_scraper.py  # Bundled CLI scraper & downloader
│           └── polyhaven_loader.js   # Bundled Three.js CDN loader
├── index.html                        # Buxi Studio Web UI (2,488 assets, Golden-White Glassmorphism)
├── polyhaven_scraper.py              # Root CLI scraper
├── polyhaven_loader.js               # Root Three.js CDN loader
└── AGENT_PROMPT.md                   # Direct task prompt for agents
```

---

## 3. Manual / CLI Skill Setup

If you prefer installing manually:

- **Antigravity / Global Skills**:
  ```bash
  git clone --depth 1 https://github.com/buxisahab/polyhaven-scraper.git /tmp/polyhaven-scraper
  cp -r /tmp/polyhaven-scraper/skill/buxi-3d ~/.gemini/config/skills/buxi-3d
  ```
- **Project-Local Tooling**:
  ```bash
  git clone --depth 1 https://github.com/buxisahab/polyhaven-scraper.git .tools/polyhaven-scraper
  ```

---

## 4. CLI Usage (`polyhaven_scraper.py`)

```bash
# Search 3D models, textures, or HDRIs
python3 polyhaven_scraper.py -t models -q "barrel" -r 2k -n 10 -o models.json
python3 polyhaven_scraper.py -t textures -q "brick" -r 2k -n 10 -o textures.json
python3 polyhaven_scraper.py -t hdris -q "sunset" -r 2k -n 10 -o hdris.json

# Download an asset + all textures locally (gltf, fbx, blend, usd, hdr, exr)
python3 polyhaven_scraper.py --download ArmChair_01 --format fbx --res 2k --out-dir ./assets

# Export a lightweight CDN-linked .gltf (no texture downloads)
python3 polyhaven_scraper.py --export-gltf ArmChair_01 -r 2k
```

---

## 5. Buxi Studio Web UI (`index.html`)

Open `index.html` in any browser (or host on GitHub Pages) to visually browse all **2,488 assets**:
- **Golden-White Glassmorphism UI** with independent left/right scrolling.
- Filter by **All**, **Models**, **Textures**, **HDRIs**, category, keyword, and resolution (`1K`–`8K`).
- One-click **Download** (`.gltf` CDN-linked, `.fbx`, `.blend`, `.usd`, `.hdr`, `.exr`, `.mtlx`, PBR maps), **Copy CDN JSON**, and **Copy Game Code**.

---

## 6. Keywords & Supported Ecosystems

`buxi-3d` · `buxi-studio` · `3d-models` · `pbr-textures` · `hdri-skybox` · `cc0-assets` · `polyhaven` · `unity-urp` · `threejs` · `godot` · `unreal-engine` · `gltf` · `glb` · `fbx` · `blend` · `usd` · `game-development` · `game-assets` · `ai-agent-skill` · `antigravity-skill` · `claude-code-skill` · `cursor-skill` · `codex-skill` · `zero-download-cdn`
