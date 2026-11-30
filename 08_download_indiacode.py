#!/usr/bin/env python3
"""Download Act PDFs from India Code through its public REST API (the new site is a DSpace 7 system: the PDF link you sent is
/server/api/core/bitstreams/<uuid>/content). Endpoint shapes below are the standard DSpace 7 ones - NOT yet confirmed for this site,
so run --probe first and send me what it prints.

  python 08_download_indiacode.py --probe                       # robots check + tree of collections + one sample item; downloads nothing
  python 08_download_indiacode.py --list-collections            # print every collection with its uuid
  python 08_download_indiacode.py --collection "Central Act" --limit 5      # tiny trial download
  python 08_download_indiacode.py --collection "Central Act"                # all central Acts
  python 08_download_indiacode.py --collection-id <uuid>                    # one specific collection (e.g. one state)

Polite by default: 1.5 s between requests, identifies itself, honours robots.txt, backs off on errors, resumable (manifest.jsonl).
"""
import os, sys, re, json, time, argparse, urllib.request, urllib.error, urllib.parse, urllib.robotparser

UA = "BharatLex-research/0.1 (academic dataset building; contact: aadityaparmar9966@gmail.com)"
DELAY = 1.5

def http(url, accept="application/json", timeout=60, retries=4):
    wait = 3
    for attempt in range(retries):
        time.sleep(DELAY)
        req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": accept})
        try:
            with urllib.request.urlopen(req, timeout=timeout) as r:
                return r.status, dict(r.headers), r.read()
        except urllib.error.HTTPError as e:
            if e.code in (429, 500, 502, 503, 504) and attempt < retries - 1:
                ra = e.headers.get("Retry-After") if e.headers else None
                time.sleep(int(ra) if ra and ra.isdigit() else wait); wait *= 2; continue
            return e.code, dict(e.headers or {}), b""
        except Exception as e:
            if attempt < retries - 1: time.sleep(wait); wait *= 2; continue
            return None, {"error": str(e)[:200]}, b""

def jget(base, path, save_dir=None, tag=None):
    url = path if path.startswith("http") else base + path
    st, h, body = http(url)
    if st != 200:
        print(f"  ! {st} {url}", file=sys.stderr); return None
    if save_dir and tag:
        os.makedirs(save_dir, exist_ok=True); open(os.path.join(save_dir, tag + ".json"), "wb").write(body)
    return json.loads(body.decode("utf-8", "replace"))

def check_robots(base):
    st, h, body = http(base + "/robots.txt", accept="text/plain")
    txt = body.decode("utf-8", "replace")
    print(f"robots.txt -> {st}")
    if st == 200 and txt.strip():
        print(txt[:1500])
        rp = urllib.robotparser.RobotFileParser(); rp.parse(txt.splitlines())
        ok = rp.can_fetch(UA, base + "/server/api/core/items") and rp.can_fetch(UA, base + "/server/api/discover/search/objects")
        if not ok:
            print("\nrobots.txt DISALLOWS the API paths for automated access. Stopping. Ask the Legislative Department for bulk access instead."); sys.exit(2)
    elif st is None or (st and st >= 500):
        print("Could not read robots.txt (server error). Not crawling until that is resolved."); sys.exit(2)
    else:
        print("(no robots.txt rules found; still read the site's terms of use before a full crawl)")

def embedded(d, key):
    return ((d or {}).get("_embedded") or {}).get(key) or []

def meta(o, key):
    v = ((o or {}).get("metadata") or {}).get(key) or []
    return v[0].get("value") if v else None

def tree(base, save_dir=None):
    """Return list of (path, uuid, kind) for every collection under every community."""
    out = []
    def walk(cuuid, cname, path):
        cols = jget(base, f"/server/api/core/communities/{cuuid}/collections?size=100", save_dir, f"cols_{cuuid[:8]}")
        for c in embedded(cols, "collections"): out.append((path + " / " + c.get("name", "?"), c["uuid"]))
        subs = jget(base, f"/server/api/core/communities/{cuuid}/subcommunities?size=100", save_dir, f"subs_{cuuid[:8]}")
        for s in embedded(subs, "subcommunities"): walk(s["uuid"], s.get("name", "?"), path + " / " + s.get("name", "?"))
    top = jget(base, "/server/api/core/communities/search/top?size=100", save_dir, "top_communities")
    for c in embedded(top, "communities"): walk(c["uuid"], c.get("name", "?"), c.get("name", "?"))
    return out

def items_in(base, coll_uuid, page_size=50, save_dir=None):
    page = 0
    while True:
        d = jget(base, f"/server/api/discover/search/objects?scope={coll_uuid}&dsoType=ITEM&size={page_size}&page={page}",
                 save_dir if page == 0 else None, f"items_{coll_uuid[:8]}_p0")
        sr = ((d or {}).get("_embedded") or {}).get("searchResult") or {}
        objs = (sr.get("_embedded") or {}).get("objects") or []
        for o in objs:
            io = (o.get("_embedded") or {}).get("indexableObject")
            if io: yield io
        pg = sr.get("page") or {}
        page += 1
        if not objs or page >= (pg.get("totalPages") or 0): break

def bitstreams_of(base, item_uuid, save_dir=None):
    b = jget(base, f"/server/api/core/items/{item_uuid}/bundles", save_dir, f"bundles_{item_uuid[:8]}")
    for bundle in embedded(b, "bundles"):
        if (bundle.get("name") or "").upper() != "ORIGINAL": continue
        bs = jget(base, f"/server/api/core/bundles/{bundle['uuid']}/bitstreams?size=50", save_dir, f"bits_{item_uuid[:8]}")
        for x in embedded(bs, "bitstreams"): yield x

def safe(s, n=90): return re.sub(r"[^A-Za-z0-9._-]+", "_", s or "")[:n].strip("_") or "untitled"

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--base", default="https://indiacode.gov.in")
    ap.add_argument("--probe", action="store_true"); ap.add_argument("--list-collections", action="store_true")
    ap.add_argument("--collection", help="download collections whose path contains this text, e.g. 'Central Act'")
    ap.add_argument("--collection-id"); ap.add_argument("--limit", type=int, default=0)
    ap.add_argument("--out", default="indiacode_pdfs"); ap.add_argument("--delay", type=float, default=1.5)
    a = ap.parse_args()
    global DELAY; DELAY = max(a.delay, 1.0)
    base = a.base.rstrip("/")
    check_robots(base)
    dbg = os.path.join(a.out, "_probe_json") if a.probe else None
    cols = tree(base, dbg)
    if a.probe or a.list_collections:
        print(f"\n{len(cols)} collections:")
        for p, u in cols: print(f"  {u}  {p}")
    if a.probe and cols:
        coll = next((u for p, u in cols if "central" in p.lower()), cols[0][1])
        for i, it in enumerate(items_in(base, coll, 5, dbg)):
            print("\nSAMPLE ITEM:", it.get("uuid"), "|", it.get("name"), "|", {k: meta(it, k) for k in ("dc.title", "dc.date.issued", "dc.language.iso", "dc.identifier.other")})
            for b in bitstreams_of(base, it["uuid"], dbg):
                print("   bitstream:", b.get("uuid"), b.get("name"), b.get("sizeBytes"), "->", f"{base}/server/api/core/bitstreams/{b['uuid']}/content")
            if i >= 1: break
        print(f"\nRaw JSON saved in {dbg} - paste the printed output above, and if something looks wrong, one of those .json files.")
        return
    if a.list_collections: return
    targets = [(p, u) for p, u in cols if a.collection and a.collection.lower() in p.lower()]
    if a.collection_id: targets = [(a.collection_id, a.collection_id)]
    if not targets: print("No collection selected. Use --collection 'Central Act' or --collection-id <uuid>."); return
    os.makedirs(a.out, exist_ok=True)
    manifest = os.path.join(a.out, "manifest.jsonl")
    done = set()
    if os.path.exists(manifest):
        for l in open(manifest, encoding="utf-8"):
            try: done.add(json.loads(l)["bitstream_uuid"])
            except Exception: pass
    n = 0
    with open(manifest, "a", encoding="utf-8") as mf:
        for path, cu in targets:
            print("collection:", path)
            for it in items_in(base, cu):
                for b in bitstreams_of(base, it["uuid"]):
                    if b["uuid"] in done: continue
                    name = b.get("name") or ""
                    if not name.lower().endswith(".pdf") and "pdf" not in str((b.get("metadata") or {}).get("dc.format.mimetype", "")).lower(): continue
                    fn = f"{safe(meta(it, 'dc.title') or it.get('name'))}__{b['uuid'][:8]}.pdf"
                    dest = os.path.join(a.out, safe(path.split(" / ")[1] if " / " in path else path, 40)); os.makedirs(dest, exist_ok=True)
                    st, h, body = http(f"{base}/server/api/core/bitstreams/{b['uuid']}/content", accept="application/pdf", timeout=180)
                    if st != 200 or not body.startswith(b"%PDF"):
                        print("  ! failed", st, it.get("name")); continue
                    open(os.path.join(dest, fn), "wb").write(body)
                    mf.write(json.dumps({"bitstream_uuid": b["uuid"], "item_uuid": it["uuid"], "collection": path, "title": it.get("name"),
                        "file": os.path.join(dest, fn), "bytes": len(body), "original_name": name,
                        "metadata": {k: [x.get("value") for x in v] for k, v in (it.get("metadata") or {}).items()},
                        "source_url": f"{base}/server/api/core/bitstreams/{b['uuid']}/content",
                        "page_url": f"{base}/act/{it['uuid']}/sections", "fetched": time.strftime("%Y-%m-%dT%H:%M:%S")}, ensure_ascii=False) + "\n")
                    mf.flush(); n += 1
                    if n % 25 == 0: print(f"  {n} PDFs saved")
                    if a.limit and n >= a.limit: print("limit reached"); return
    print(f"done: {n} new PDFs")

if __name__ == "__main__":
    main()