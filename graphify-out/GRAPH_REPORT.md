# Graph Report - polyhaven-scraper  (2026-12-29)

## Corpus Check
- Corpus is ~15,884 words - fits in a single context window. You may not need a graph.

## Summary
- 24 nodes · 39 edges · 5 communities (1 shown, 4 thin omitted)
- Extraction: 100% EXTRACTED · 0% INFERRED · 0% AMBIGUOUS
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- Community 1
- Community 2
- Community 3
- Community 4

## God Nodes (most connected - your core abstractions)
1. `main()` - 9 edges
2. `api_get()` - 5 edges
3. `rewrite_gltf_with_cdn_urls()` - 5 edges
4. `fetch_all_assets()` - 4 edges
5. `fetch_asset_files()` - 4 edges
6. `filter_models()` - 3 edges
7. `getPolyHavenModelUrls()` - 2 edges
8. `loadPolyHavenModel()` - 2 edges
9. `Poly Haven 3D Model Scraper & Direct-CDN Manifest Generator…` - 1 edges
10. `Downloads ONLY the tiny .gltf JSON (a few KB) and rewrites its relative…` - 1 edges

## Surprising Connections (you probably didn't know these)
- `api_get()` --calls--> `json`  [EXTRACTED]
  polyhaven_scraper.py →   _Bridges community 3 → community 4_
- `filter_models()` --references--> `Any`  [EXTRACTED]
  polyhaven_scraper.py →   _Bridges community 3 → community 1_
- `main()` --calls--> `rewrite_gltf_with_cdn_urls()`  [EXTRACTED]
  polyhaven_scraper.py → polyhaven_scraper.py  _Bridges community 4 → community 1_

## Import Cycles
- None detected.

## Communities (5 total, 4 thin omitted)

### Community 3 - "Community 3"
Cohesion: 0.83
Nodes (3): api_get(), fetch_all_assets(), fetch_asset_files()

## Knowledge Gaps
- **4 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `rewrite_gltf_with_cdn_urls()` connect `Community 4` to `Community 0`, `Community 1`, `Community 3`?**
  _High betweenness centrality (0.078) - this node is a cross-community bridge._
- **Why does `main()` connect `Community 1` to `Community 0`, `Community 3`, `Community 4`?**
  _High betweenness centrality (0.063) - this node is a cross-community bridge._
- **Why does `api_get()` connect `Community 3` to `Community 0`, `Community 4`?**
  _High betweenness centrality (0.012) - this node is a cross-community bridge._