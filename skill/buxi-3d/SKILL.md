---
name: buxi-3d
description: Use whenever a game or 3D project needs 3D models, PBR textures/materials, or HDRI skyboxes/lighting. Search and download CC0 assets from Poly Haven via polyhaven-scraper instead of creating placeholder primitives, convert non-FBX models to FBX for Unity, and wire/update PBR textures and URP materials.
metadata:
  category: workflow
  triggers: buxi-3d, 3d-model, pbr-texture, hdri, skybox, polyhaven, fbx, gltf, glb, unity-urp, threejs, game-assets, cc0, material, terrain-layer
---

# Poly Haven Assets (Models, PBR Textures & HDRIs)

## Core Rule
Whenever a project needs **3D models** (rocks, trees, props, barriers, vehicles, buildings), **PBR textures/materials** (mud, sand, grass, asphalt, stone, wood), or **HDRIs/skyboxes**:
1. **Search Poly Haven first** via `polyhaven-scraper` instead of building procedural primitives or placeholder boxes.
2. **Download directly** if a suitable CC0 asset exists.
3. **Convert to `.fbx`** if the downloaded model is in `.gltf`/`.glb`/`.blend` format and the target engine is Unity.
4. **Update textures and URP materials** so normal maps, occlusion, roughness/smoothness, and scale render correctly.

---

## 1. Ensure `polyhaven-scraper` is Available
If `.tools/polyhaven-scraper` does not exist in the workspace:
```bash
git clone --depth 1 https://github.com/buxisahab/polyhaven-scraper.git .tools/polyhaven-scraper
```

---

## 2. Search for Assets
Search by type (`models`, `textures`, `hdris`, or `all`), keyword, resolution (`1k`, `2k`, `4k`), and limit:
```bash
python .tools/polyhaven-scraper/polyhaven_scraper.py -t models -q "<keyword>" -r 2k -n 10 -o .tools/polyhaven-assets.json
python .tools/polyhaven-scraper/polyhaven_scraper.py -t textures -q "<keyword>" -r 2k -n 10 -o .tools/polyhaven-textures.json
python .tools/polyhaven-scraper/polyhaven_scraper.py -t hdris -q "<keyword>" -r 2k -n 10 -o .tools/polyhaven-hdris.json
```
Optional filters: `-c <category>` (e.g. `nature`, `outdoor`, `ground`), `--max-polys <N>` for low/mid-poly game models.

---

## 3. Download & Integrate

### Unity (Local Offline Download — Recommended)
Download models directly in `fbx` (or `gltf` if `fbx` is unavailable) and HDRIs in `hdr`/`exr`:
```bash
# 3D Model (FBX + textures)
python .tools/polyhaven-scraper/polyhaven_scraper.py --download <ASSET_ID> --format fbx --res 2k --out-dir Assets/PolyHaven/Models

# PBR Texture Set
python .tools/polyhaven-scraper/polyhaven_scraper.py --download <ASSET_ID> --res 2k --out-dir Assets/PolyHaven/Textures

# HDRI Skybox
python .tools/polyhaven-scraper/polyhaven_scraper.py --download <ASSET_ID> --format exr --res 2k --out-dir Assets/PolyHaven/HDRIs
```

### Web / Three.js
- Copy `.tools/polyhaven-scraper/polyhaven_loader.js` and call `loadPolyHavenModel('<ASSET_ID>', { resolution: '2k' })`, or generate a CDN-linked `.gltf` with `--export-gltf <ASSET_ID> -r 2k`.

---

## 4. Convert Non-FBX Models to FBX (Unity)
If a downloaded model is `.glb`, `.gltf`, or `.blend` instead of `.fbx`, convert it to `.fbx` before wiring it into Unity:
```bash
# Using Blender CLI (if installed) to convert GLTF/GLB -> FBX
blender --background --python-expr "import bpy; bpy.ops.wm.read_factory_settings(use_empty=True); bpy.ops.import_scene.gltf(filepath=r'<INPUT_GLTF>'); bpy.ops.export_scene.fbx(filepath=r'<OUTPUT_FBX>', use_selection=False, apply_scale_options='FBX_SCALE_ALL', path_mode='COPY', embed_textures=False)"
```
- Verify scale (`1 unit = 1 meter`), forward axis, and colliders after importing into Unity.

---

## 5. Update Textures & URP Materials in Unity
After downloading/converting assets into `Assets/PolyHaven/...`:
1. **Normal Maps**: Set `TextureImporter.textureType = TextureImporterType.NormalMap` on `*_nor_gl*` / `*NormalGL*` textures and reimport.
2. **URP Lit Material (`Universal Render Pipeline/Lit`)**:
   - `_BaseMap` ← `*_diff_*` / `*_Color*`
   - `_BumpMap` ← `*_nor_gl_*` (call `mat.EnableKeyword("_NORMALMAP")`, set `_BumpScale`)
   - `_OcclusionMap` ← `*_ao_*`
   - `_Smoothness` ← tune from `*_rough_*` (rough surfaces `0.15–0.35`, wet/glossy `0.70–0.90`)
3. **Terrain Layers (`TerrainLayer`)**:
   - Assign `diffuseTexture` (`*_diff_*`), `normalMapTexture` (`*_nor_gl_*`), `tileSize`, and `normalScale`.
4. **HDRIs / Skyboxes**:
   - Assign `.exr`/`.hdr` to a `Skybox/Panoramic` (or `Skybox/Cubemap` with `TextureImporterShape.TextureCube`) material and set `RenderSettings.skybox`.
