#!/usr/bin/env python3
"""
Poly Haven 3D Model Scraper & Direct-CDN Manifest Generator
----------------------------------------------------------
Fetches 3D model metadata and direct CDN URLs (glTF, .bin, PBR textures)
from Poly Haven's public API so you can stream models directly in your game
without downloading them locally.

API Terms:
  - Assets are CC0 (free for personal & commercial use).
  - Live API usage requires a unique User-Agent and clear attribution
    ("Powered by Poly Haven") in your app/game.
"""

import argparse
import json
import sys
import time
import urllib.error
import urllib.request
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path
from typing import Any

API_BASE = "https://api.polyhaven.com"
USER_AGENT = "PolyHavenGameScraper/1.0 (https://polyhaven.com/our-api; game-asset-loader)"


def api_get(path: str) -> dict[str, Any]:
    url = f"{API_BASE}{path}"
    req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
    with urllib.request.urlopen(req, timeout=20) as resp:
        return json.loads(resp.read().decode("utf-8"))


def fetch_all_assets(asset_type: str = "all") -> dict[str, Any]:
    if asset_type == "all":
        return api_get("/assets")
    return api_get(f"/assets?t={asset_type}")


def fetch_asset_files(asset_id: str, asset_type_num: int, resolution: str = "2k") -> dict[str, Any] | None:
    try:
        files = api_get(f"/files/{asset_id}")
    except urllib.error.HTTPError as e:
        print(f"[warn] HTTP {e.code} for {asset_id}", file=sys.stderr)
        return None
    except Exception as e:
        print(f"[warn] Failed {asset_id}: {e}", file=sys.stderr)
        return None

    # Type 0 = HDRI
    if asset_type_num == 0 or ("hdri" in files and "gltf" not in files):
        hdri_res = files.get("hdri", {})
        if not hdri_res:
            return None
        chosen_res = resolution if resolution in hdri_res else next(
            (r for r in ("2k", "1k", "4k", "8k", "16k") if r in hdri_res),
            next(iter(hdri_res.keys())),
        )
        res_entry = hdri_res[chosen_res]
        hdr_url = res_entry.get("hdr", {}).get("url")
        exr_url = res_entry.get("exr", {}).get("url")
        return {
            "asset_type": "hdri",
            "resolution": chosen_res,
            "available_resolutions": list(hdri_res.keys()),
            "hdr_url": hdr_url,
            "exr_url": exr_url,
            "tonemapped_url": files.get("tonemapped", {}).get("url"),
        }

    # Type 1 = Texture, Type 2 = Model
    gltf_resolutions = files.get("gltf", {})
    if not gltf_resolutions:
        return None

    chosen_res = resolution
    if chosen_res not in gltf_resolutions:
        for fallback in ("2k", "1k", "4k", "8k"):
            if fallback in gltf_resolutions:
                chosen_res = fallback
                break
        else:
            chosen_res = next(iter(gltf_resolutions.keys()))

    gltf_entry = gltf_resolutions[chosen_res].get("gltf", {})
    gltf_url = gltf_entry.get("url")
    if not gltf_url:
        return None

    include_map = {
        rel_path: info.get("url")
        for rel_path, info in gltf_entry.get("include", {}).items()
        if info.get("url")
    }

    total_bytes = gltf_entry.get("size", 0) + sum(
        info.get("size", 0) for info in gltf_entry.get("include", {}).values()
    )

    extra_formats = {}
    for fmt in ("fbx", "blend", "usd", "mtlx"):
        if fmt in files and chosen_res in files[fmt] and fmt in files[fmt][chosen_res]:
            extra_formats[fmt] = files[fmt][chosen_res][fmt].get("url")

    return {
        "asset_type": "texture" if asset_type_num == 1 else "model",
        "resolution": chosen_res,
        "available_resolutions": list(gltf_resolutions.keys()),
        "gltf_url": gltf_url,
        "include": include_map,
        "formats": extra_formats,
        "total_size_mb": round(total_bytes / (1024 * 1024), 2),
    }


def rewrite_gltf_with_cdn_urls(gltf_url: str, include_map: dict[str, str]) -> dict[str, Any]:
    """
    Downloads ONLY the tiny .gltf JSON (a few KB) and rewrites its relative
    buffer/image URIs to absolute dl.polyhaven.org CDN URLs.
    Any standard glTF loader can then load the resulting JSON without 404s!
    """
    req = urllib.request.Request(gltf_url, headers={"User-Agent": USER_AGENT})
    with urllib.request.urlopen(req, timeout=20) as resp:
        gltf_json = json.loads(resp.read().decode("utf-8"))

    for buf in gltf_json.get("buffers", []):
        uri = buf.get("uri")
        if uri and uri in include_map:
            buf["uri"] = include_map[uri]

    for img in gltf_json.get("images", []):
        uri = img.get("uri")
        if uri and uri in include_map:
            img["uri"] = include_map[uri]

    return gltf_json


def filter_models(
    models: dict[str, Any],
    query: str | None = None,
    category: str | None = None,
    max_polys: int | None = None,
    limit: int | None = None,
) -> list[tuple[str, dict[str, Any]]]:
    results = []
    q = query.lower().strip() if query else None
    cat = category.lower().strip() if category else None

    for asset_id, meta in models.items():
        if q:
            haystack = " ".join(
                [
                    asset_id,
                    meta.get("name", ""),
                    meta.get("description", ""),
                    " ".join(meta.get("tags", [])),
                    " ".join(meta.get("categories", [])),
                ]
            ).lower()
            if q not in haystack:
                continue

        if cat:
            cats = [c.lower() for c in meta.get("categories", [])]
            if cat not in cats and cat not in meta.get("category", "").lower():
                continue

        if max_polys is not None and meta.get("polycount", 0) > max_polys:
            continue

        results.append((asset_id, meta))

    # Sort by popularity (download_count descending)
    results.sort(key=lambda item: item[1].get("download_count", 0), reverse=True)
    if limit is not None and limit > 0:
        results = results[:limit]
    return results


def download_file(url: str, dest: Path) -> None:
    dest.parent.mkdir(parents=True, exist_ok=True)
    req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
    with urllib.request.urlopen(req, timeout=60) as resp, dest.open("wb") as f:
        while True:
            chunk = resp.read(65536)
            if not chunk:
                break
            f.write(chunk)


def download_asset(asset_id: str, out_dir: Path, fmt: str = "gltf", res: str = "2k") -> Path:
    files = api_get(f"/files/{asset_id}")
    asset_dir = out_dir / asset_id
    asset_dir.mkdir(parents=True, exist_ok=True)

    # HDRI download
    if "hdri" in files and fmt in ("hdr", "exr", "gltf"):
        hdri_res = files["hdri"]
        chosen = res if res in hdri_res else next((r for r in ("2k", "1k", "4k", "8k") if r in hdri_res), next(iter(hdri_res)))
        ext = "exr" if fmt == "exr" else "hdr"
        url = hdri_res[chosen][ext]["url"]
        dest = asset_dir / f"{asset_id}_{chosen}.{ext}"
        download_file(url, dest)
        return dest

    # Model or Texture download (gltf, fbx, blend, usd)
    fmt_map = files.get(fmt)
    if not fmt_map:
        raise ValueError(f"Format '{fmt}' not available for '{asset_id}'. Available: {list(files.keys())}")
    chosen = res if res in fmt_map else next((r for r in ("2k", "1k", "4k", "8k") if r in fmt_map), next(iter(fmt_map)))
    entry = fmt_map[chosen][fmt]
    main_url = entry["url"]
    main_name = Path(main_url.split("?")[0]).name
    main_dest = asset_dir / main_name
    download_file(main_url, main_dest)

    for rel_path, info in entry.get("include", {}).items():
        if info.get("url"):
            safe_rel = Path(rel_path)
            if not safe_rel.is_absolute() and ".." not in safe_rel.parts:
                download_file(info["url"], asset_dir / safe_rel)

    return main_dest


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Buxi Studio — Scrape or download Poly Haven Models, Textures, and HDRIs for games."
    )
    parser.add_argument("-t", "--type", default="all", choices=["all", "models", "textures", "hdris"], help="Asset type to scrape")
    parser.add_argument("-q", "--query", help="Search keyword (e.g. chair, rock, brick, sunset)")
    parser.add_argument("-c", "--category", help="Filter by category (e.g. furniture, nature, outdoor)")
    parser.add_argument("--max-polys", type=int, help="Maximum polygon count (models)")
    parser.add_argument("-r", "--res", default="2k", choices=["1k", "2k", "4k", "8k"], help="Preferred texture/HDRI resolution")
    parser.add_argument("-n", "--limit", type=int, default=20, help="Max assets to resolve (0 = all)")
    parser.add_argument("-o", "--output", default="polyhaven_assets.json", help="Output JSON manifest path")
    parser.add_argument("--workers", type=int, default=8, help="Concurrent API workers")
    parser.add_argument(
        "--export-gltf",
        metavar="ASSET_ID",
        help="Output a single self-contained .gltf JSON with absolute CDN URLs for ASSET_ID",
    )
    parser.add_argument(
        "--download",
        metavar="ASSET_ID",
        help="Download an asset + all its textures/buffers locally into --out-dir",
    )
    parser.add_argument("--format", default="gltf", choices=["gltf", "fbx", "blend", "usd", "hdr", "exr"], help="Format for --download")
    parser.add_argument("--out-dir", default="./assets", help="Target directory for --download")
    args = parser.parse_args()

    if args.download:
        dest = download_asset(args.download, Path(args.out_dir), fmt=args.format, res=args.res)
        print(f"Downloaded {args.download} ({args.format}, {args.res}) -> {dest}")
        return

    if args.export_gltf:
        asset_id = args.export_gltf
        file_info = fetch_asset_files(asset_id, 2, args.res)
        if not file_info or "gltf_url" not in file_info:
            print(f"Error: Could not find glTF files for '{asset_id}'", file=sys.stderr)
            sys.exit(1)
        rewritten = rewrite_gltf_with_cdn_urls(file_info["gltf_url"], file_info["include"])
        out_path = Path(f"{asset_id}_{file_info['resolution']}_cdn.gltf")
        out_path.write_text(json.dumps(rewritten, indent=2), encoding="utf-8")
        print(f"Wrote CDN-linked glTF to {out_path} (no textures or .bin downloaded!)")
        return

    print(f"Fetching Poly Haven catalog ({args.type})...")
    all_assets = fetch_all_assets(args.type)
    filtered = filter_models(
        all_assets,
        query=args.query,
        category=args.category,
        max_polys=args.max_polys,
        limit=None if args.limit == 0 else args.limit,
    )
    print(f"Matched {len(filtered)} assets (out of {len(all_assets)} total). Resolving CDN URLs...")

    manifest: list[dict[str, Any]] = []
    start = time.time()

    with ThreadPoolExecutor(max_workers=args.workers) as pool:
        future_map = {
            pool.submit(fetch_asset_files, asset_id, meta.get("type", 2), args.res): (asset_id, meta)
            for asset_id, meta in filtered
        }
        for fut in as_completed(future_map):
            asset_id, meta = future_map[fut]
            file_info = fut.result()
            if not file_info:
                continue
            manifest.append(
                {
                    "id": asset_id,
                    "name": meta.get("name", asset_id),
                    "categories": meta.get("categories", []),
                    "tags": meta.get("tags", []),
                    "polycount": meta.get("polycount"),
                    "dimensions_mm": meta.get("dimensions"),
                    "thumbnail_url": meta.get("thumbnail_url"),
                    "page_url": f"https://polyhaven.com/a/{asset_id}",
                    "license": "CC0",
                    **file_info,
                }
            )

    manifest.sort(key=lambda m: m["id"])
    out_file = Path(args.output)
    out_file.write_text(json.dumps(manifest, indent=2), encoding="utf-8")
    elapsed = round(time.time() - start, 2)
    print(f"Saved {len(manifest)} models with direct CDN URLs to {out_file} in {elapsed}s.")


if __name__ == "__main__":
    main()
