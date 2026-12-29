/**
 * Poly Haven Direct-Stream 3D Model Loader for Three.js
 * ----------------------------------------------------
 * Streams Poly Haven CC0 3D models directly from dl.polyhaven.org
 * without downloading files locally. Handles Poly Haven's split
 * CDN paths (where textures live in Models/jpg/<res>/<id>/ instead
 * of relative to the .gltf file) via LoadingManager.setURLModifier.
 *
 * Usage:
 *   import { loadPolyHavenModel, searchPolyHavenModels } from './polyhaven_loader.js';
 *
 *   const { scene, meta } = await loadPolyHavenModel('ArmChair_01', { resolution: '2k' });
 *   threeScene.add(scene);
 */

import * as THREE from 'three';
import { GLTFLoader } from 'three/addons/loaders/GLTFLoader.js';

const API_BASE = 'https://api.polyhaven.com';

/**
 * Search Poly Haven 3D models via the live public API.
 * @param {string} [query] - Optional search text
 * @param {object} [opts]
 * @param {string} [opts.category] - Filter by category
 * @param {number} [opts.maxPolys] - Maximum polygon count
 * @returns {Promise<Array>}
 */
export async function searchPolyHavenModels(query = '', opts = {}) {
  const res = await fetch(`${API_BASE}/assets?t=models`);
  if (!res.ok) throw new Error(`Poly Haven API error: ${res.status}`);
  const data = await res.json();

  const q = query.trim().toLowerCase();
  const cat = opts.category?.trim().toLowerCase();

  return Object.entries(data)
    .filter(([id, meta]) => {
      if (q) {
        const text = `${id} ${meta.name ?? ''} ${(meta.tags ?? []).join(' ')} ${(meta.categories ?? []).join(' ')}`.toLowerCase();
        if (!text.includes(q)) return false;
      }
      if (cat && !(meta.categories ?? []).some((c) => c.toLowerCase() === cat)) {
        return false;
      }
      if (opts.maxPolys && (meta.polycount ?? 0) > opts.maxPolys) {
        return false;
      }
      return true;
    })
    .map(([id, meta]) => ({ id, ...meta }))
    .sort((a, b) => (b.download_count ?? 0) - (a.download_count ?? 0));
}

/**
 * Resolve the glTF URL and dependency CDN map for a Poly Haven model ID.
 * @param {string} assetId
 * @param {'1k'|'2k'|'4k'|'8k'} [resolution='2k']
 */
export async function getPolyHavenModelUrls(assetId, resolution = '2k') {
  const res = await fetch(`${API_BASE}/files/${encodeURIComponent(assetId)}`);
  if (!res.ok) throw new Error(`Failed to fetch files for ${assetId}: ${res.status}`);
  const files = await res.json();

  const gltfRes = files.gltf;
  if (!gltfRes) throw new Error(`No glTF format available for ${assetId}`);

  const chosenRes = gltfRes[resolution]
    ? resolution
    : ['2k', '1k', '4k', '8k'].find((r) => gltfRes[r]) ?? Object.keys(gltfRes)[0];

  const entry = gltfRes[chosenRes]?.gltf;
  if (!entry?.url) throw new Error(`Missing glTF URL for ${assetId} (${chosenRes})`);

  const includeMap = {};
  for (const [relPath, info] of Object.entries(entry.include ?? {})) {
    if (info?.url) includeMap[relPath] = info.url;
  }

  return {
    id: assetId,
    resolution: chosenRes,
    gltfUrl: entry.url,
    includeMap,
  };
}

/**
 * Load a Poly Haven 3D model directly into Three.js from CDN (zero local files).
 * You can pass either an assetId string (e.g. 'ArmChair_01') OR a pre-scraped
 * manifest entry from polyhaven_scraper.py.
 *
 * @param {string|object} assetOrManifest
 * @param {object} [options]
 * @param {'1k'|'2k'|'4k'|'8k'} [options.resolution='2k']
 * @param {(progress: ProgressEvent) => void} [options.onProgress]
 * @returns {Promise<{ scene: THREE.Group, gltf: object, meta: object }>}
 */
export async function loadPolyHavenModel(assetOrManifest, options = {}) {
  const resolution = options.resolution ?? '2k';

  const resolved =
    typeof assetOrManifest === 'string'
      ? await getPolyHavenModelUrls(assetOrManifest, resolution)
      : {
          id: assetOrManifest.id,
          resolution: assetOrManifest.resolution,
          gltfUrl: assetOrManifest.gltf_url,
          includeMap: assetOrManifest.include ?? {},
        };

  const baseDir = resolved.gltfUrl.substring(0, resolved.gltfUrl.lastIndexOf('/') + 1);

  const manager = new THREE.LoadingManager();
  manager.setURLModifier((url) => {
    // Three.js resolves relative paths against baseDir; strip baseDir to match includeMap keys
    const rel = url.startsWith(baseDir) ? url.slice(baseDir.length) : url;
    if (resolved.includeMap[rel]) {
      return resolved.includeMap[rel];
    }
    return url;
  });

  const loader = new GLTFLoader(manager);
  loader.setCrossOrigin('anonymous');

  const gltf = await loader.loadAsync(resolved.gltfUrl, options.onProgress);
  return {
    scene: gltf.scene,
    gltf,
    meta: resolved,
  };
}
