#!/usr/bin/env python3
"""Local gate for the news-image-20261129 poster.

Checks the PNG the way the bounty gate will (size, dimensions, chunk
integrity), the story data (counts, regions, date, scene coverage) and the
entrypoint. One line per check; exits non-zero on any failure.
"""
import json, os, struct, sys, zlib

HERE = os.path.dirname(os.path.abspath(__file__))
fails = []


def check(label, ok, note=""):
    print(f"{'PASS' if ok else 'FAIL'} {label}" + (f" — {note}" if note else ""))
    if not ok:
        fails.append(label)


def png_ok(path):
    blob = open(path, "rb").read()
    if blob[:8] != b"\x89PNG\r\n\x1a\n":
        return False
    pos, end = 8, False
    while pos + 12 <= len(blob):
        size = struct.unpack(">I", blob[pos:pos + 4])[0]
        kind = blob[pos + 4:pos + 8]
        want = zlib.crc32(kind + blob[pos + 8:pos + 8 + size]) & 0xFFFFFFFF
        got = struct.unpack(">I", blob[pos + 8 + size:pos + 12 + size])[0]
        if want != got:
            return False
        if kind == b"IEND":
            end = True
        pos += 12 + size
    return end


def main():
    png = os.path.join(HERE, "entry.png")
    check("image exists", os.path.exists(png))
    if not os.path.exists(png):
        print(f"\n{len(fails)} failures")
        return 1
    size = os.path.getsize(png)
    check("image <= 1 MiB", size <= 1048576, f"{size} bytes")
    head = open(png, "rb").read(33)
    check("PNG signature", head[:8] == b"\x89PNG\r\n\x1a\n")
    w, h = struct.unpack(">II", head[16:24])
    check("dimensions <= 1024x1024", w <= 1024 and h <= 1024, f"{w}x{h}")
    check("PNG chunks whole + CRCs", png_ok(png))

    data = json.load(open(os.path.join(HERE, "stories.json")))
    total = len(data["leads"]) + len(data["mids"]) + len(data["also"])
    check("39 stories", total == 39, f"{total}")
    check("3 leads", len(data["leads"]) == 3)
    check("10 mids", len(data["mids"]) == 10)
    check("26 also-on", len(data["also"]) == 26)
    check("10 regions", len(data["regions"]) == 10,
          f"{len(data['regions'])}")
    check("13 drawn scenes", len(data["leads"]) + len(data["mids"]) == 13)
    check("date is Sunday 29 November 2026",
          data["date"] == "Sunday 29 November 2026", data["date"])
    check("datecheck names the Sunday",
          "29 NOVEMBER 2026" in data["datecheck"].upper())
    check("numbers strip has 5 figures", len(data["numbers"]) == 5)
    check("timeline has 7 points", len(data["timeline"]) == 7)
    check("map has 10 pins", len(data["pins"]) == 10)
    check("sources listed", len(data["sources"]) >= 10,
          f"{len(data['sources'])} sources")
    check("subhead names Spain, Hormuz, Taiwan",
          all(k in data["subhead"] for k in ("Spain", "Hormuz", "Taiwan")))
    known = {"ballot", "tanker", "count", "drones", "wedding", "school",
             "troops", "parliament", "clinic", "flood", "victory", "court",
             "rally"}
    used = {s["scene"] for s in data["leads"] + data["mids"]}
    check("all scenes implemented", used <= known, ",".join(sorted(used)))
    check("scenes are distinct", len(used) == 13, f"{len(used)} distinct")

    entry = open(os.path.join(HERE, "main.ts")).read()
    check("main.ts copies entry.png",
          "entry.png" in entry and "MAKEFUN_OUTPUT_DIR" in entry)

    owner = json.load(open(os.path.join(HERE, ".makefun", "owner.json")))
    check("owner.json names the wallet",
          owner.get("wallet") == "7s7sawBWUkxoGttCLFbrjsYJD8eq81ApX21nQLzskk8k")

    readme = open(os.path.join(HERE, "README.md")).read()
    check("README carries make.fun badges",
          "make.fun/badge/news-image-20261129" in readme)
    check("README links the bounty",
          "make.fun/bounty/news-image-20261129" in readme)
    check("README footer referral", "ref=96p1ekwa" in readme)

    print(f"\n{len(fails)} failures")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
