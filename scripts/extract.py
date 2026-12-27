"""Extract factual line items from the repository's 2017 US PET. Python 3.10+, pdfplumber."""
import bisect, collections, hashlib, json, re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PET = ROOT / "Stock parts/KAT570_USA_914_76_KATALOG.pdf"
DIGEST = "2b3fa7c12b4083a67f30011760f312e9b69d27036c977d6590e951a618e9b6b0"
GROUPS = ["Tools & labels", "Engine", "Fuel, exhaust & heat", "Clutch & transaxle",
          "Front axle & steering", "Rear axle", "Wheels & brakes", "Controls & pedals",
          "Body, trim & ventilation", "Electrical & accessories"]


def scan():
    import pdfplumber
    assert hashlib.sha256(PET.read_bytes()).hexdigest() == DIGEST, "Review layout before changing PET edition"
    tables = {}
    with pdfplumber.open(PET) as doc:
        assert len(doc.pages) == 460
        for page, pg in enumerate(doc.pages, 1):
            words = pg.extract_words(x_tolerance=1.6)
            if any(w["text"] == "Pos" and 80 < w["top"] < 95 for w in words):
                lines = collections.defaultdict(lambda: [[] for _ in range(7)])
                for w in words:
                    if 97 < w["top"] < 799:
                        col = bisect.bisect([52, 155, 315, 342, 440, 480], w["x0"])
                        lines[round((w["top"] - 101.6) / 10.8)][col].append(w["text"])
                tables[page] = [words[1]["text"], [[" ".join(v) for v in vals] for k, vals in sorted(lines.items())]]
            pg.close()
    return tables


# Whole plates restricted by heading or powertrain. Check mixed plates at line level.
OUT = set("""101-05 101-10 102-00 103-00 103-05 103-10 103-15 104-00 104-05 105-00
105-05 105-10 106-00 107-00 107-05 107-20 116-00 117-05 118-00 201-00 201-15
202-00 202-10 301-00 304-00 307-00 307-05 308-00 309-00 309-05 310-00 403-05
403-07 601-00 701-00 702-05 802-05 802-10 901-10 902-15 903-10 903-15 903-25
904-00 904-10 909-00""".split())


def classify(plate, r):
    remark, model, detail = r["remark"], r["model"], r["detail"]
    # The printed model sometimes wraps into the preceding remark column.
    if "2,0" in remark:
        model += " " + remark
    if "not for (usa)" in detail.lower() or model in ("022.W ,EA/US","039.GB","916"):
        return "outside", "market or model"
    if plate == "001-00" and (r["id"].startswith("P013-") or r["id"] >= "P014-32"):
        return "outside", "earlier tool or spares kit"
    if r["id"] in ("P077-04","P077-05"):
        return "outside", "associated crankcase"
    years = re.findall(r"(?<!\S)(7[0-6]-7[0-6]|-7[0-6]|7[0-6]-?)(?!\S)", remark)
    def includes74(y):
        if "-" not in y:
            return y == "74"
        lo, hi = y.split("-")
        return int(lo or 70) <= 74 <= int(hi or 76)
    if plate in OUT:
        return "outside", "plate"
    if years and not any(map(includes74, years)):
        return "outside", "year"
    if re.search(r"\((?:J|CDN|D|GB|S|F|I|CH|AUS)\)", remark) and not re.search(r"USA|CAL", remark + model):
        return "outside", "market"
    # The two 401-00 arms explicitly say 914-4. Neither is a 914-6 arm.
    if plate == "401-00" and model == "914-4" and r["pos"] == "(11)":
        return "EC+GA", "model"
    # Late four-cylinder pads and piston seal kit, after the chassis break.
    if plate == "602-00" and model == "914-4" and r["pos"] in ("(27)", "(28)") and "47229 19033>>" in detail:
        return "EC+GA", "model"
    engines = set()
    if re.search(r"1[,.]8(?!V)", model):
        engines.add("EC")
    if re.search(r"2[,.]0", model):
        engines.add("GA")
    if not engines and (re.search(r"914-(?:6|4|1,7|1,8V)|901/|SPM", model) or model in ("914.300/01","914.300/11")):
        return "outside", "model"
    # PET USA p.93 position 16 covers two consecutive GA ranges under
    # the same part number. The earlier upper bound applies only to the first.
    if r["id"]=="P093-56" and r["number"]=="039 109 601 G" and "GA0 006 050>> M >>GA0 016 000" in detail:
        return "GA", "engine range"
    # The USA 114-05 and 116-05 ventilation rows list 914-2,0 separately.
    # Their W and EA lower limits qualify the companion 1.7 application.
    if r["id"] in ("P099-35","P099-38","P099-47","P099-52","P099-55","P116-45") and "914-2,0" in model:
        return "GA", "2.0 model alongside 1.7 range"
    limits = re.findall(r"\bM\s*(>>)?\s*([A-Z]{1,2})[0O]\s*(\d{3})\s*(\d{3})\s*(>>)?", detail)
    if limits:
        candidates = engines or {"EC","GA"}
        match = set()
        for code, first, last in [("GA",6766,16000), ("EC",1,37551)]:
            spans = [x for x in limits if x[1] == code]
            if not spans or code not in candidates:
                continue
            if all((int(a+b) >= first if up else int(a+b) <= last) for up, _, a,b,_ in spans):
                match.add(code)
        if not match:
            return "outside", "engine range"
        engines = match
    # A blank model can inherit a kit or prior heading. Never silently mark it common.
    if not engines:
        return "review", "no specific engine"
    return "+".join(sorted(engines)), "engine range" if limits else "model"


def build(tables):
    assert len(tables) == 311
    data, headings = [], {}
    for page, (plate, lines) in tables.items():
        page = int(page)
        if plate not in headings:
            head = []
            for pos, pn, desc, _, rem, qty, model in lines:
                if pos or pn or qty:
                    break
                if desc and desc not in head and len(head) < 2:
                    head.append(desc)
            headings[plate] = " · ".join(head)
        for line, (pos, pn, desc, _, rem, qty, model) in enumerate(lines, 1):
            if pos or pn or qty:
                kind = "line" if pos else ("finish" if pn else "subline")
                if kind == "finish" and data and data[-1]["plate"] == plate:
                    data[-1].setdefault("finishes", []).append([pn, desc, page])
                    continue
                r = dict(id=f"P{page:03d}-{line:02d}", plate=plate, pos=pos, number=pn,
                         name=desc, qty=qty, remark=rem, model=model, detail="", kind=kind)
                data.append(r)
            elif data and data[-1]["plate"] == plate:
                r = data[-1]
                for k,v in (("detail",desc),("model",model),("remark",rem)):
                    if v:
                        r[k] = (r[k]+" "+v).strip()
    assert len(headings) == 138
    dest = ROOT/"bom"
    for r in data:
        r["scope"],r["basis"] = classify(r["plate"], r)
    for g,title in enumerate(GROUPS):
        rows = [r for r in data if int(r["plate"][0]) == g]
        out = dest/f"{g}.jsonl"
        out.write_text("".join(json.dumps(r,ensure_ascii=False)+"\n" for r in rows), encoding="utf-8",newline="\n")
    (dest/"plates.json").write_text(json.dumps(headings,ensure_ascii=False,indent=2)+"\n", encoding="utf-8",newline="\n")
    print(len(data), collections.Counter(r["scope"] for r in data))
    print("Numbered entries incl finishes",sum(bool(r["number"])+len(r.get("finishes",[])) for r in data))


if __name__ == "__main__":
    build(scan())
