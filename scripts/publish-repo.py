#!/usr/bin/env python3
"""Collect built extension APKs + keiyoushi-source-info.json into a repo layout.

Produces:
  repo/index.min.json  - extension list (legacy Mihon/Aniyomi format)
  repo/repo.json       - repo metadata (Mihon v2 format, single repo)
  repo/apk/*.apk       - copied APKs
"""
import json
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "repo"
APK_DIR = OUT / "apk"

CONTENT_WARNING = {0: 0, 1: 1, 2: 2}  # SAFE/MIXED/NSFW -> 0/1/2


def main() -> None:
    APK_DIR.mkdir(parents=True, exist_ok=True)
    extensions = []
    for info_path in sorted(ROOT.glob("src/id/*/build/keiyoushi-source-info.json")):
        info = json.loads(info_path.read_text())
        mod = info_path.parent.parent
        apks = list((mod / "build/outputs/apk/release").glob("*.apk"))
        if not apks:
            print(f"skip {info['name']}: no APK")
            continue
        apk = apks[0]
        dest = APK_DIR / apk.name
        shutil.copy2(apk, dest)
        extensions.append({
            "name": info["name"],
            "pkg": info["packageName"],
            "apk": apk.name,
            "lang": info["sources"][0]["lang"],
            "code": info["versionCode"],
            "version": info["versionName"],
            "nsfw": 1 if info["contentWarning"] >= 2 else 0,
            "hasReadme": False,
            "sources": [{
                "id": int(s["id"]),
                "lang": s["lang"],
                "name": s["name"],
                "baseUrl": s["baseUrl"],
            } for s in info["sources"]],
        })
        print(f"{info['name']} {info['versionName']} -> {apk.name}")

    extensions.sort(key=lambda e: e["name"].lower())
    (OUT / "index.min.json").write_text(json.dumps(extensions, separators=(",", ":")))
    (OUT / "repo.json").write_text(json.dumps({
        "name": "Gilbert Indonesian Extensions",
        "badgeLabel": "ID",
        "description": "Manga/manhwa sources in Bahasa Indonesia for Mihon & Aniyomi",
        "extensionList": {"extensions": [
            {
                "name": e["name"],
                "packageName": e["pkg"],
                "resources": {"apkUrl": f"https://raw.githubusercontent.com/TrZilver/mihon-id-extensions/main/repo/{e['apk']}"},
                "meta": {"language": "id", "nsfw": bool(e["nsfw"])},
                "sources": [{"id": s["id"], "name": s["name"], "lang": s["lang"], "baseUrl": s["baseUrl"]} for s in e["sources"]],
            } for e in extensions
        ]},
    }, indent=2))
    print(f"wrote {len(extensions)} extensions to repo/")


if __name__ == "__main__":
    main()