---
name: buxi-3d
description: "Multi-platform 3D asset & environment production skill (Priority 1: Unity, Priority 2: Unreal Engine, Priority 3: Three.js/WebGL). Use whenever a game or 3D project needs 3D models, realistic PBR textures, terrain, environment creation, vegetation, rocks, water, HDRI skyboxes, weather, snow, or environmental lighting. Always search and download CC0 assets through Buxi-Studio first. Never place untextured models or primitive placeholders in the final scene."
metadata:
  category: workflow
  triggers: buxi-3d, 3d-model, pbr-texture, hdri, skybox, fbx, gltf, glb, usd, unity-urp, unreal-engine, ue5, threejs, game-assets, cc0, material, terrain-layer, environment-design, landscape, mountain, snow, snowfall, forest, lake, ocean, biome, volumetric-effects
---

# Buxi-3D: Multi-Platform 3D Assets & Environment Creation

> **Platform Priority**: **1st Unity** → **2nd Unreal Engine** → **3rd Three.js / WebGL** (always match the user's project engine; default to Unity if unspecified).

## 1. Core Philosophy

Buxi-3D is not just an asset downloader — it is a complete **3D environment production workflow**.

Whenever creating or modifying a 3D scene, environment, game level, landscape, or individual 3D object:
1. **Search Buxi-Studio** for suitable real-world CC0 assets first.
2. **Download actual 3D models and PBR texture sets** (or stream via CDN for Web/Three.js).
3. **Create the environment** using real terrain, materials, vegetation, rocks, water, and environmental lighting.
4. **Apply realistic textures to every model** — inspect and wire all PBR maps.
5. **Configure materials correctly** for the target rendering pipeline (Unity URP Lit, TerrainLayer, Three.js, etc.).
6. **Add appropriate weather, atmosphere, lighting, and environmental effects**.
7. **Verify the complete scene visually** before considering it finished.

> **ABSOLUTE RULE: NEVER ADD AN UNTEXTURED 3D MODEL TO THE FINAL SCENE.**
> No grey trees, white rocks, plain buildings, default-material props, untextured terrain, or unfinished placeholder primitives. Every model must have a suitable material and texture before placement. If an exact texture is unavailable, find a visually related PBR texture from Buxi-Studio and use that instead.

---

## 2. Buxi-Studio Asset Library

### Ensure `Buxi-Studio` Exists
Use the bundled `scripts/polyhaven_scraper.py` if running from the installed skill directory, or clone into `.tools/Buxi-Studio` if not present:
```bash
git clone --depth 1 https://github.com/buxisahab/Buxi-Studio.git .tools/Buxi-Studio
```

### Search Assets Before Creating Anything
```bash
# 3D Models
python3 .tools/Buxi-Studio/polyhaven_scraper.py -t models -q "mountain tree rocks forest" -r 2k -n 20 -o .tools/buxi-models.json

# PBR Textures
python3 .tools/Buxi-Studio/polyhaven_scraper.py -t textures -q "grass soil mud stone snow" -r 2k -n 20 -o .tools/buxi-textures.json

# HDRIs & Skyboxes
python3 .tools/Buxi-Studio/polyhaven_scraper.py -t hdris -q "outdoor forest mountain cloudy sky" -r 2k -n 10 -o .tools/buxi-hdris.json
```
Optional filters: `-c <category>` (e.g., `nature`, `outdoor`, `ground`, `furniture`), `--max-polys <N>` for low/mid-poly game models. Always inspect available assets before downloading.

---

## 3. Complete Environment Creation Workflow

Whenever a user requests an environment (**Forest**, **Mountain landscape**, **Snow biome**, **Desert**, **Beach**, **Island**, **Grassland**, **Valley**, **Lakeside**, **Rocky landscape**, **Tropical**), follow this sequence:

### Step 1: Create the Landscape Foundation First
Never start by randomly placing trees, rocks, or props.
1. Create a `Terrain` object sized appropriately for the game level.
2. Configure terrain height and heightmap resolution.
3. Sculpt natural elevation variations: mountains, hills, valleys, slopes, cliffs, and flat areas.
4. Reserve suitable basins/corridors for lakes, rivers, roads, and forests.
5. Avoid perfectly flat landscapes unless explicitly requested.

- **Mountain Environment**: Large terrain foundation with multiple mountain formations, natural slopes/valleys, lower grassland areas, rocky cliff surfaces, and basins for lakes/vegetation.
- **Snow Environment**: Natural mountain/valley elevation sculpted to receive multiple snow and exposed-rock PBR materials.
- **Beach Environment**: Coastal slopes, shoreline geometry, underwater bed, and areas reserved for dry sand, wet sand, rocks, and coastal vegetation.

---

## 4. Realistic Terrain Texture Painting

Never leave terrain with a single repeated texture. Paint using **2–3 complementary PBR texture sets** per major landscape surface, driven by actual elevation, slope, and composition (never random).

### Example: Mountain Environment Surface Mapping
| Surface | Texture |
| --- | --- |
| Lower flat / meadow | Green grass |
| Exposed slopes | Dry yellow grass |
| Lower valleys | Natural dirt or mud |
| Steep slopes & cliffs | Rock or stone |
| High elevation peaks | Grey mountain rock |

### Terrain Layer Requirements
For each terrain material, download and configure:
- Base Color / Albedo (`*_diff_*`)
- Normal Map (`*_nor_gl_*`)
- Roughness / Mask Map (`*_rough_*` / `*_arm_*`)
- Ambient Occlusion (`*_ao_*`)
- Displacement / Height Map (`*_disp_*`) when available

Configure Unity `TerrainLayer` with diffuse texture, normal map, mask map, accurate `tileSize`, `normalScale`, `smoothness`, and soft blending transitions to avoid visible hard seams, stretching, or tiling repetition.

---

## 5. Trees, Rocks, Vegetation & Environmental Props

After terrain sculpting and painting, populate the environment with real CC0 assets (trees, pine trees, dead trees, bushes, grass, plants, rocks, boulders, stones, fallen logs, branches, debris).

### Mandatory Model Texturing Rule
Every downloaded model must be inspected before placement:
1. Inspect its existing materials and identify missing textures.
2. Search Buxi-Studio for matching PBR textures (e.g., bark → aged wood/bark PBR, leaves → foliage PBR, rocks → granite/stone PBR, logs → weathered wood PBR).
3. Download matching textures, create/update the material, and assign all required maps.
4. Verify visually — **never leave models using Unity's default grey material**.

### Natural Vegetation Placement
- Vary scale, rotation, density, species, tint, spacing, and ground elevation.
- Align naturally to terrain slope/elevation.
- Use GPU Instancing, LOD Groups, and distance culling for performance.

---

## 6. Lakes, Rivers & Water Environments

When the environment requires water:
1. Shape the terrain basin/channel to form a natural shoreline and underwater bed.
2. Configure a realistic water shader/material (reflections, depth-based color, transparency, smoothness, surface normal distortion, subtle waves/ripples).
3. For **rivers**, follow terrain elevation with directional flow and bank stones/vegetation.
4. Add shoreline rocks, wet sand/mud transitions, and aquatic/bank grass — never use an ordinary flat blue plane.

---

## 7. Snow Environment: Complete Snow Biome Workflow

Snow must affect the **entire environment**, not just the terrain.

### 7.1 Terrain Preparation
Use 2–3 complementary snow/rock PBR sets from Buxi-Studio:
| Surface | Texture |
| --- | --- |
| Main mountain surface | Clean white snow |
| Hard-packed trails/ridges | Compressed snow |
| Rocky snow areas | Snow-covered rock |
| Rough drifts | Granular snow |
| Exposed cliffs / frozen ground | Ice or dark rock |

Blend by elevation and slope (thick snow on peaks/valleys, mixed snow + rock on slopes, exposed stone on sheer vertical faces).

### 7.2 Snow-Covered Trees
1. Use actual tree prefabs/FBX models — never replace every leaf with flat white.
2. Preserve the original bark material.
3. Apply snow PBR textures selectively to upward-facing branches and upper foliage surfaces using a snow shader, layered material, or vertex-color blending while keeping natural foliage visible underneath.

### 7.3 Snow-Covered Rocks & Ground Props
1. Use actual rock, log, bush, fence, and prop models — preserve original stone/wood textures.
2. Apply snow accumulation mainly to upward-facing surfaces (slope/world-space masking), keeping vertical and underside faces exposed.

---

## 8. Mandatory Volumetric Snowfall

> **ABSOLUTE RULE: NEVER CREATE SNOWFALL USING VISIBLE SQUARE BOXES OR LARGE SQUARE PARTICLES.**

Snowfall must look like realistic atmospheric precipitation:
- **Preferred**: Unity VFX Graph, soft camera-facing Particle System with depth fading, or GPU particles.
- **Particle Requirements**: Soft circular/irregular snowflake alpha textures (no hard square edges), multiple sizes, varied fall speeds, subtle horizontal wind drift, randomized rotation, depth-aware fading, and continuous foreground/background depth.
- **Atmospheric Integration**: Pair with cold ambient lighting, winter fog, appropriate visibility distance, and optional ground snow-blowing effects.

---

## 9. HDRI, Skybox & Environmental Lighting

Search Buxi-Studio for a matching HDRI before creating a skybox:

| Environment | Recommended HDRI |
| --- | --- |
| Mountain | Outdoor mountain sky |
| Forest | Forest or natural daylight |
| Snow | Overcast winter sky |
| Desert | Warm outdoor daylight |
| Beach | Coastal daylight |
| Sunset | Warm sunset environment |
| Night | Dark outdoor or night sky |

### Unity Skybox Configuration
1. Download HDRI in `.exr` or `.hdr` format.
2. Import into Unity and configure texture shape (`2D` for `Skybox/Panoramic` or `Cube` for `Skybox/Cubemap`).
3. Assign to Skybox material and set `RenderSettings.skybox`.
4. Configure ambient lighting, Reflection Probes, Directional Light angle/color temperature, and post-processing exposure.
5. For **Snow Lighting**: use cool overcast ambient lighting with soft shadows and realistic white balance (avoid oversaturated neon blue).

---

## 10. Multi-Platform Downloading & Integration

### Priority 1: Unity (Default Primary Target)
Organize downloaded assets under `Assets/Buxi3D/`:
```text
Assets/
└── Buxi3D/
    ├── Models/      (Trees, Rocks, Vegetation, Props)
    ├── Textures/    (Ground, Grass, Rock, Snow, Wood, Foliage)
    ├── Materials/   (Terrain, Vegetation, Snow, Props)
    ├── HDRIs/
    ├── Prefabs/
    └── VFX/         (Snowfall, Fog, Weather)
```

Use `2k` for most environment assets and `4k` for hero/close-up surfaces:
```bash
# 3D Model (FBX + textures)
python3 .tools/Buxi-Studio/polyhaven_scraper.py --download <ASSET_ID> --format fbx --res 2k --out-dir Assets/Buxi3D/Models

# PBR Texture Set
python3 .tools/Buxi-Studio/polyhaven_scraper.py --download <ASSET_ID> --res 2k --out-dir Assets/Buxi3D/Textures

# HDRI Skybox
python3 .tools/Buxi-Studio/polyhaven_scraper.py --download <ASSET_ID> --format exr --res 2k --out-dir Assets/Buxi3D/HDRIs
```

### Priority 2: Unreal Engine (UE5)
Download `.fbx` or `.usd` models, `2k`/`4k` PBR texture sets, and `.exr`/`.hdr` skies into `Content/Buxi3D/`:
```bash
# 3D Model (FBX or USD)
python3 .tools/Buxi-Studio/polyhaven_scraper.py --download <ASSET_ID> --format fbx --res 2k --out-dir Content/Buxi3D/Models
python3 .tools/Buxi-Studio/polyhaven_scraper.py --download <ASSET_ID> --format usd --res 2k --out-dir Content/Buxi3D/Models

# PBR Textures & HDRI Sky
python3 .tools/Buxi-Studio/polyhaven_scraper.py --download <ASSET_ID> --res 2k --out-dir Content/Buxi3D/Textures
python3 .tools/Buxi-Studio/polyhaven_scraper.py --download <ASSET_ID> --format exr --res 2k --out-dir Content/Buxi3D/HDRIs
```
- **UE5 Materials**: Wire `Base Color` (`*_diff_*`), `Normal` (`*_nor_dx_*` or flip green channel on `*_nor_gl_*`), and packed ORM (`*_arm_*`: **R = AO**, **G = Roughness**, **B = Metallic**, Linear/Masks compression).
- **UE5 Landscape & Lighting**: Use Landscape Material Layers with `LandscapeLayerBlend`, Nanite for high-poly rocks/props, **HDRIBackdrop** / **SkyLight** + **Volumetric Fog**, and **Niagara** for volumetric snowfall/weather.

### Priority 3: Three.js / WebGL (Zero-Download CDN Streaming)
Copy `.tools/Buxi-Studio/polyhaven_loader.js` and stream assets directly from CDN without storing heavy files locally:
```js
import { loadPolyHavenModel } from './polyhaven_loader.js';
const { scene } = await loadPolyHavenModel('<ASSET_ID>', { resolution: '2k' });
threeScene.add(scene);
```
Or generate a lightweight CDN-linked `.gltf` via `--export-gltf <ASSET_ID> -r 2k`, load HDRIs with `RGBELoader` (`scene.environment` + `scene.background`), and use `THREE.InstancedMesh` for foliage/rocks.

---

## 11. Unity FBX Conversion

If a downloaded model is in `.glb`, `.gltf`, or `.blend` format, convert it to `.fbx` via Blender CLI (when available):
```bash
blender --background --python-expr "import bpy; bpy.ops.wm.read_factory_settings(use_empty=True); bpy.ops.import_scene.gltf(filepath=r'<INPUT_GLTF>'); bpy.ops.export_scene.fbx(filepath=r'<OUTPUT_FBX>', use_selection=False, apply_scale_options='FBX_SCALE_ALL', path_mode='COPY', embed_textures=False)"
```
Verify scale (`1 unit = 1 meter`), forward axis, orientation, mesh hierarchy, UVs, materials, texture references, normals, and colliders.

---

## 12. PBR Material Configuration in Unity URP

Use `Universal Render Pipeline/Lit` for standard PBR materials:

| Texture Map | Unity URP Property |
| --- | --- |
| Base Color / Albedo | `_BaseMap` |
| Normal (`*_nor_gl*`) | `_BumpMap` (enable `_NORMALMAP`, set `_BumpScale`) |
| Occlusion (`*_ao*`) | `_OcclusionMap` |
| Metallic / Mask Map | `_MetallicGlossMap` |
| Smoothness | `_Smoothness` |

- Mark normal maps as `TextureImporterType.NormalMap` and reimport.
- Remember roughness vs. smoothness are inverted: **`Smoothness = 1 - Roughness`** — do not plug a raw roughness map directly into Smoothness without inverting.
- Check alpha clipping for foliage and color space (sRGB for BaseMap, Linear for Normal/Roughness/AO).

---

## 13. Performance Optimization

- Add **LOD Groups** on trees, rocks, and detailed props.
- Enable **GPU Instancing** on repeated vegetation/prop materials.
- Optimize terrain detail density, tree draw distance, and heightmap resolution.
- Use **Occlusion Culling**, texture compression, mipmaps, efficient shadow distances, and bounded VFX particle counts.
- Avoid excessive `4K` textures on distant/small objects.

---

## 14. Final Quality Assurance Checklist

- **Terrain**: Natural geometry/slopes, 2–3+ blended PBR textures, no obvious stretching or tiling.
- **Models**: All trees, rocks, and props have complete PBR materials — zero grey/untextured assets, correct scale and orientation.
- **Water**: Realistic reflections, depth color, shoreline blending, and flow/ripples.
- **Snow (if applicable)**: Multi-texture snow terrain, snow on upper tree/rock surfaces, soft volumetric snowfall (no square boxes), cold overcast lighting + fog.
- **Lighting & Final Scene**: Appropriate HDRI skybox, directional/ambient lighting, reflection probes, no pink/missing shaders, solid FPS, and clean camera framing.
