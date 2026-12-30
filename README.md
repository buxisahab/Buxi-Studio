# Buxi Studio — `buxi-3d` Multi-Platform 3D Skill & Asset Studio

An installable **Multi-Platform AI Agent Skill (`buxi-3d`)** + **Web Asset Studio (`https://buxisahab.github.io/Buxi-Studio/`)** for searching, streaming, and downloading **2,488+ CC0 3D models, PBR textures, and HDRIs** with a complete 3D environment production workflow.

> **Platform Priority**: **1st Unity** → **2nd Unreal Engine (UE5)** → **3rd Three.js / WebGL**  
> Powered by **Sahadat Buxi**.

---

## 1. Install the Skill with One Prompt (Any AI Agent)

Copy and paste this prompt into **any AI coding agent** (Antigravity, Claude Code, Cursor, Codex, Windsurf, Copilot, etc.) to install and activate the `buxi-3d` skill:

```text
Install the `buxi-3d` skill from https://github.com/buxisahab/Buxi-Studio into my agent's skills directory (located at `skill/buxi-3d/` in the repo, including `SKILL.md` and `scripts/`).

Clone the repo:
  git clone --depth 1 https://github.com/buxisahab/Buxi-Studio.git /tmp/Buxi-Studio

Then save/copy `/tmp/Buxi-Studio/skill/buxi-3d` as my active `buxi-3d` skill so whenever I ask for 3D models, PBR textures, terrain, snow/forest/mountain biomes, water, or HDRI lighting in Unity, Unreal Engine, or Three.js, you automatically follow the `buxi-3d` production workflow instead of placing untextured models or primitive placeholders.
```

---

## 2. What the `buxi-3d` Skill Does

Defined in [`skill/buxi-3d/SKILL.md`](skill/buxi-3d/SKILL.md), `buxi-3d` is a full **3D asset & environment production standard** (not just a downloader):

1. **Multi-Platform Engine Support**:
   - **Priority 1 — Unity (URP / HDRP)**: Organizes assets in `Assets/Buxi3D/`, downloads `.fbx` (or auto-converts `.gltf`/`.glb`/`.blend` via Blender CLI), configures `Terrain` + multi-texture `TerrainLayer` painting, wires `Universal Render Pipeline/Lit` (`_BaseMap`, `_BumpMap`, `_OcclusionMap`, `Smoothness = 1 - Roughness`), and sets up `Skybox/Panoramic` HDRIs.
   - **Priority 2 — Unreal Engine (UE5)**: Downloads `.fbx` / `.usd` + PBR textures + `.exr` skies into `Content/Buxi3D/`, maps BaseColor / Normal / packed ORM (`*_arm_*`: R=AO, G=Roughness, B=Metallic), Nanite, `LandscapeLayerBlend`, HDRIBackdrop, and Niagara weather.
   - **Priority 3 — Three.js / WebGL**: Zero-download CDN streaming via [`polyhaven_loader.js`](polyhaven_loader.js) (`loadPolyHavenModel()`), `--export-gltf`, `RGBELoader` HDRIs, and `THREE.InstancedMesh`.
2. **Zero Untextured Models Rule**: Never places grey/default-material models or primitive placeholders; every tree, rock, and prop is inspected and textured before placement.
3. **Complete Biome & Environment Workflows**:
   - **Terrain-First Sculpting & Multi-Texture Painting** (2–3 complementary PBR sets per surface, blended by slope and elevation).
   - **Lakes, Rivers & Water** (shoreline sculpting, reflections, depth color, flow/ripples).
   - **Snow Biome & Volumetric Snowfall** (multi-texture snow terrain, upper-surface snow on trees/rocks, soft volumetric snowfall particles — never square boxes).
   - **Optimization & QA Checklist** (LOD Groups, GPU Instancing, Occlusion Culling, visual & shader verification).

### Skill Directory Layout
```text
Buxi-Studio/
├── skill/
│   └── buxi-3d/
│       ├── SKILL.md                  # Multi-platform 3D & environment workflow spec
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

- **Antigravity / Global Skills**:
  ```bash
  git clone --depth 1 https://github.com/buxisahab/Buxi-Studio.git /tmp/Buxi-Studio
  cp -r /tmp/Buxi-Studio/skill/buxi-3d ~/.gemini/config/skills/buxi-3d
  ```
- **Project-Local Tooling**:
  ```bash
  git clone --depth 1 https://github.com/buxisahab/Buxi-Studio.git .tools/Buxi-Studio
  ```

---

## 4. CLI Usage (`polyhaven_scraper.py`)

```bash
# Search 3D models, PBR textures, or HDRIs
python3 polyhaven_scraper.py -t models -q "pine tree rock" -r 2k -n 20 -o models.json
python3 polyhaven_scraper.py -t textures -q "snow mud grass" -r 2k -n 20 -o textures.json
python3 polyhaven_scraper.py -t hdris -q "mountain overcast" -r 2k -n 10 -o hdris.json

# Download an asset + all textures locally (fbx, gltf, blend, usd, hdr, exr)
python3 polyhaven_scraper.py --download ArmChair_01 --format fbx --res 2k --out-dir Assets/Buxi3D/Models

# Export a lightweight CDN-linked .gltf (no texture downloads)
python3 polyhaven_scraper.py --export-gltf ArmChair_01 -r 2k
```

---

## 5. Buxi Studio Web UI (`index.html`)

Live at **https://buxisahab.github.io/Buxi-Studio/** (or open `index.html` locally):
- **Golden-White Glassmorphism UI** — responsive across Desktop (full-width grid + centered modal) and Mobile (2-column grid + floating bottom nav + slide-up bottom sheet).
- **All 2,488 Assets** — infinite scroll + Load More across **Models (522)**, **Textures (878)**, and **HDRIs (1,088)** with **tab-specific category chips** and skeleton loading shimmer.
- **High-Res Multi-Angle Preview Gallery** — view Studio Render, Clay, Front/Side/Top views, or 360°/Scene HDRI renders.
- **Format & Resolution Selector with Live File Sizes** — download complete **`.zip` bundles** (`glTF .zip`, `FBX .zip`, `Blender .zip`, `USD .zip`, `All PBR Maps .zip`), **`.hdr`/`.exr`**, **CDN-linked `.gltf`**, or copy **CDN JSON** & **Game Code**.

---

## 6. Keywords & Supported Ecosystems

`buxi-3d` · `buxi-studio` · `3d-models` · `pbr-textures` · `hdri-skybox` · `cc0-assets` · `unity-urp` · `unreal-engine` · `ue5` · `threejs` · `godot` · `environment-design` · `terrain-layer` · `snow-biome` · `volumetric-effects` · `gltf` · `glb` · `fbx` · `blend` · `usd` · `game-development` · `game-assets` · `ai-agent-skill` · `antigravity-skill` · `claude-code-skill` · `cursor-skill` · `codex-skill` · `zero-download-cdn`
