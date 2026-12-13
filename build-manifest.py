#!/usr/bin/env python3
import hashlib, json, math, os

ROOT = os.path.dirname(os.path.abspath(__file__))
FINDS = os.path.join(ROOT, "finds")

KINDS = {
    ".jpg": "image", ".jpeg": "image", ".png": "image", ".gif": "image", ".webp": "image",
    ".mp4": "video", ".webm": "video", ".mov": "video",
    ".mp3": "audio", ".wav": "audio", ".ogg": "audio", ".m4a": "audio",
    ".glb": "model", ".gltf": "model",
    ".pdf": "pdf",
}

DEPTHS = {"thingsIfound": (4, 95), "3dfinds": (45, 170)}
DEFAULT = (10, 160)

OVERRIDES = {
    "3dfinds/3DModel 20.glb": (3, 12),
    "3dfinds/3DModel 21.glb": (3, 12),
    "3dfinds/3DModel 22.glb": (3, 12),
}


def rand(name, salt):
    h = hashlib.sha1(f"{salt}:{name}".encode()).hexdigest()
    return int(h[:8], 16) / 0xFFFFFFFF


items = []
for group in sorted(os.listdir(FINDS)):
    gdir = os.path.join(FINDS, group)
    if not os.path.isdir(gdir):
        continue
    lo, hi = DEPTHS.get(group, DEFAULT)
    for name in sorted(os.listdir(gdir)):
        kind = KINDS.get(os.path.splitext(name)[1].lower())
        if not kind:
            continue
        key = f"{group}/{name}"
        flo, fhi = OVERRIDES.get(key, (lo, hi))
        depth = flo + (fhi - flo) * rand(key, "d")
        ang = rand(key, "a") * math.tau
        r = 6 + 64 * math.sqrt(rand(key, "r"))
        items.append({
            "src": f"finds/{group}/{name}",
            "name": name,
            "group": group,
            "kind": kind,
            "pos": [round(math.cos(ang) * r, 2), round(-depth, 2), round(math.sin(ang) * r, 2)],
        })

with open(os.path.join(ROOT, "finds.json"), "w") as f:
    json.dump(items, f, indent=1, ensure_ascii=False)

dpath = os.path.join(ROOT, "descriptions.json")
old = {}
if os.path.exists(dpath):
    with open(dpath) as f:
        old = json.load(f)
desc = {it["src"]: old.get(it["src"], "") for it in items}
gone = [k for k in old if k not in desc and old[k]]
if gone:
    print("kept descriptions for files no longer in finds/:", *gone, sep="\n  ")
    desc.update({k: old[k] for k in gone})
with open(dpath, "w") as f:
    json.dump(desc, f, indent=1, ensure_ascii=False)
print(f"wrote {len(items)} finds")
