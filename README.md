# thingsifound

things I've found since we left Russia: a first-person sea. Swim and dive; each glowing dot under the water is something I found. Open one and it stays drifting in the water where you found it. The **index** link lists everything.

- **Desktop:** drag to look · W A S D to swim (you swim where you look) · Shift / Q to dive · Space / E to rise · scroll to sink
- **Phone:** drag to look · hold ▲ to swim · ⤓ dive · ⤒ rise · tap a dot

Dot colours: warm = photo, pink = video, blue = 3D model. Photos and videos sit from 4 to 95 m, 3D finds from 45 to 170 m; the floor is at 180 m.

## Adding finds

1. Put files in a folder under `finds/` (a new folder works too).
2. Run `python3 build-manifest.py`. It rewrites `finds.json` and adds the new files to `descriptions.json`.

Depth ranges per folder are set in `DEPTHS` at the top of `build-manifest.py`. A file keeps the same spot every time you rebuild.

## Descriptions

Write each description as the value in `descriptions.json`, keyed by file path. An empty string shows nothing. Descriptions appear under the opened find, on hover, and in the index.

## Fonts

`fonts/Cimatics-Base.ttf` is the main font and `fonts/flowstate.otf` is the accent.

## 3D previews

`thumbs/` holds a still of each 3D model, shown in the index and while a model loads. New models need a new still with the same name (`3DModel 20.glb` → `thumbs/3DModel 20.webp`).

## Credits

Cursors: [Lounge](https://www.rw-designer.com/cursor-set/lounge) by juanello, public domain. three.js (MIT) is in `vendor/`.

## Run locally

```
python3 -m http.server 8000
```

then open http://localhost:8000. GitHub Pages works as is (Settings → Pages → deploy from `main`).
