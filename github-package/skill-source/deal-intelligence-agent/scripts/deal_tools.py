#!/usr/bin/env python3
"""Helpers Claude runs for the Deal Intelligence Agent skill. The investor never needs to see or run this.

  validate  RECORDS [--saved FILE]             check IDs, dates, totals and links; saved reviews must not change
  score     RECORDS --out FILE [--criteria N] [--deals a,b]   fill score, coverage and rule-based call
  match     RECORDS NEW --out FILE             compare newly found deals with saved deals and team entries
  seal      RECORDS --review ID --out FILE     freeze a new review: recommendations and facts as reported
  docs      RECORDS --out DIR [--only a,b]     one JSON file per record Claude may save, plus manifest.json
  schedule  SCHEDULE [--at TIME]               summary, cron, next runs, and whether a run is due now
  export    RECORDS --review ID --out DIR [--format docx,pdf]   the same Word and PDF the dashboard makes
  reconcile RECORDS INCOMING --out FILE        match another artifact's records; never overwrites
  outgoing  RECORDS --link ID --deals a,b --out FILE   records to offer to another artifact
  workbook  RECORDS --out FILE.xlsx            Excel or Google Sheets backup (needs openpyxl)

RECORDS holds {collection: {id: document}}, exactly as saved in the dashboard. Scoring, schedules and
reports use the code inside assets/dashboard.html, so results match the page. That needs Node.
"""
import argparse, datetime, hashlib, json, os, re, shutil, subprocess, sys, tempfile

FACTORS = ["team", "product", "traction", "market", "economics", "regulation", "valuation", "coinvestor", "mandate"]
CALLS = ["Should have done", "Should have looked closer", "Right to pass"]
RESEARCH = {"checkpoints", "settings", "deals", "reviews", "linkStatus", "facts", "conflicts", "requests", "criteria", "sourceChecks", "runs", "uploads", "audit"}
HUMAN = {"schedules", "controls", "decisions", "approvals", "resolutions", "links", "team", "sources", "manual", "reassessments"}
OUR_SETTINGS = {"meta", "schedule", "driveStatus", "lock", "workspace"}
CHOSEN = None  # a mandate version picked for one run
now = lambda: datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
load = lambda p: json.load(open(p, encoding="utf-8"))


def dump(path, value):
    os.makedirs(os.path.dirname(os.path.abspath(path)), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        json.dump(value, f, ensure_ascii=False, indent=1)


def norm(name):
    s = re.sub(r"\b(private|pvt|limited|ltd|inc|llp|technologies|technology|labs?)\b\.?", " ", str(name or "").lower())
    return re.sub(r"[^a-z0-9]+", "", s) or re.sub(r"[^a-z0-9]+", "", str(name or "").lower())


def domain(u):
    m = re.search(r"(?:https?://)?(?:www\.)?([a-z0-9-]+(?:\.[a-z0-9-]+)+)", str(u or "").lower())
    return m[1] if m else ""


def digest(o):
    return hashlib.sha256(json.dumps(o, sort_keys=True, ensure_ascii=False).encode()).hexdigest()[:16]


def criteria(rec):
    c = sorted(rec.get("criteria", {}).values(), key=lambda c: (c["version"] != CHOSEN, -c["version"]))
    if not c:
        sys.exit("No saved criteria. Save version 1 first.")
    return c[0]


def page(expression, payload):
    """Run one expression with the dashboard's shared code. `DR` is the code and `x` the payload."""
    node = shutil.which("node")
    if not node:
        sys.exit("Node is not available. Follow references/scoring.md and references/weekly.md by hand.")
    here = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "assets")
    if os.path.exists(os.path.join(here, "shared-lib.js")):
        lib = open(os.path.join(here, "shared-lib.js"), encoding="utf-8").read()
    else:
        lib = re.search(r'<script id="shared-lib">(.*?)</script>', open(os.path.join(here, "dashboard.html"), encoding="utf-8").read(), re.S)[1]
    with tempfile.TemporaryDirectory() as d:
        js = os.path.join(d, "run.js")
        with open(js, "w", encoding="utf-8") as f:
            f.write(lib + "\nconst x=JSON.parse(require('fs').readFileSync(0,'utf8'));process.stdout.write(JSON.stringify(" + expression + "))")
        out = subprocess.run([node, js], input=json.dumps(payload), capture_output=True, text=True, encoding="utf-8")
    if out.returncode:
        sys.exit(out.stderr[-1500:])
    return json.loads(out.stdout)


def score(rec, only=()):
    c = {"custom": [], **criteria(rec)}
    res = page("Object.fromEntries(Object.entries(x.deals).map(([i,d])=>[i,DR.judge(d,x.c)]))", {"deals": rec["deals"], "c": c})
    for i, d in rec["deals"].items():
        if only and i not in only:
            continue
        j = res[i]
        d["score"], d["coverage"] = (None if j["score"] is None else round(j["score"], 1)), round(j["coverage"])
        d["evidenceNeeded"] = j["open"]
        if not d.get("exception"):
            d["call"] = j["call"]


def validate(rec, saved=None):
    bad, deals, isdate = [], rec.get("deals", {}), lambda s: bool(re.fullmatch(r"\d{4}-\d\d-\d\d", str(s or "")))
    for i, c in rec.get("criteria", {}).items():
        custom = [k for k in c.get("custom") or [] if k["kind"] == "weighted" and k.get("enabled") is not False and not k.get("archived")]
        if set(c["weights"]) != set(FACTORS) or sum(c["weights"].values()) + sum(k["weight"] for k in custom) != 100:
            bad.append(f"{i}: the nine factors and active weighted criteria must total 100")
        if i != f"v{c['version']}":
            bad.append(f"{i}: the ID must match the version")
    known = set(FACTORS) | {k["id"] for c in rec.get("criteria", {}).values() for k in c.get("custom") or []}
    seen = {}
    for i, d in deals.items():
        for k, v in (d.get("rules") or {}).items():
            if k not in known or v[0] not in ("pass", "fail", "unknown", "na") or not v[1]:
                bad.append(f"{i}: rule {k}")
        if not re.fullmatch(r"D-\d{6}-[a-z0-9-]+", i, re.I):
            bad.append(f"{i}: deal ID format")
        if not isdate(d.get("date")):
            bad.append(f"{i}: announcement date")
        if d.get("call") not in CALLS:
            bad.append(f"{i}: needs exactly one call")
        if not d.get("sources") or any(not str(s.get("url", "")).startswith("https://") for s in d["sources"]):
            bad.append(f"{i}: needs at least one https source")
        for k, v in (d.get("ratings") or {}).items():
            if k not in known or not 0 <= v[0] <= 5 or not v[1]:
                bad.append(f"{i}: rating {k}")
        k = (norm(d["company"]), d.get("stage"), d.get("type"), str(d.get("date"))[:7])
        if k in seen:
            bad.append(f"{i}: possible duplicate of {seen[k]}")
        seen[k] = i
    for i, r in ((saved or {}).get("reviews") or {}).items():
        if i in rec.get("reviews", {}) and rec["reviews"][i] != r:
            bad.append(f"{i}: saved reviews never change; make a new version")
    for i, a in rec.get("audit", {}).items():
        if (a.get("actor") or {}).get("type") != "claude" and i not in ((saved or {}).get("audit") or {}):
            bad.append(f"{i}: audit entries you add must name Claude as the actor")
    for i, r in rec.get("reviews", {}).items():
        ids = r.get("dealIds", [])
        if len(ids) != len(set(ids)):
            bad.append(f"{i}: repeated deal")
        for x in ids:
            if x not in deals:
                bad.append(f"{i}: unknown deal {x}")
            elif not r["from"] <= deals[x]["date"] <= r["to"]:
                bad.append(f"{i}: {x} is outside the dates")
        for k in ("newIds", "misses", "passes"):
            if set(r.get(k, [])) - set(ids):
                bad.append(f"{i}: {k} lists a deal that is not in the review")
        if r.get("status") == "Approved":
            bad.append(f"{i}: only a person's approval record can approve a review")
    return bad


def compare(rec, new):
    """Each new deal: update an existing one, absorb a team entry, ask about it, or add it."""
    out, clean = {}, lambda u: re.sub(r"[?#].*$", "", str(u or "")).rstrip("/").lower()
    pools = [("deal", rec.get("deals", {})), ("entry", {i: m for i, m in rec.get("manual", {}).items() if not m.get("archived") and not m.get("dealId")})]
    for i, n in new.items():
        best = dict(action="add")
        for kind, pool in pools:
            for j, d in pool.items():
                if kind == "deal" and j == i:
                    best = dict(action="update", id=j, why=["same ID"])
                    break
                why = []
                if domain(n.get("website")) and domain(n.get("website")) == domain(d.get("website")):
                    why.append("same website")
                if {norm(x) for x in [n["company"], *(n.get("aliases") or [])]} & {norm(x) for x in [d["company"], *(d.get("aliases") or [])]}:
                    why.append("same name")
                if {clean(s.get("url")) for s in n.get("sources", [])} & {clean(s.get("url")) for s in d.get("sources", []) if s.get("url")} and why:
                    why.append("same source link")
                if not why:
                    continue
                far = abs((datetime.date.fromisoformat(n["date"]) - datetime.date.fromisoformat(d["date"])).days) if n.get("date") and d.get("date") else None
                same_stage = not d.get("stage") or not n.get("stage") or norm(d["stage"]) == norm(n["stage"])
                sure = (far is None or far <= 45) and same_stage and not d.get("separate")
                found = dict(action=("update" if kind == "deal" else "absorb") if sure else "ask", id=j, why=why + ([f"{far} days apart"] if far is not None else []))
                if best["action"] in ("add", "ask"):
                    best = found
            if best["action"] in ("update", "absorb"):
                break
        out[i] = best
    return out


KEEP = ["company", "business", "sector", "stage", "type", "date", "dateNote", "amount", "currency", "investors", "valuation", "sources", "reason", "confidence", "score", "coverage", "risks", "questions", "action"]


def seal(rec, rid):
    r = rec["reviews"][rid]
    if r.get("snapshot"):
        sys.exit("This review is already sealed. Make a new version instead.")
    r["status"] = "Draft"
    r["calls"] = {i: {k: rec["deals"][i].get(k) for k in ("call", "confidence", "score")} for i in r["dealIds"]}
    r["snapshot"] = {i: {k: rec["deals"][i][k] for k in KEEP if rec["deals"][i].get(k) is not None} for i in r["dealIds"]}
    size = len(json.dumps(r, ensure_ascii=False).encode())
    if size > 240_000:
        for s in r["snapshot"].values():
            s["sources"], s["risks"], s["questions"] = s.get("sources", [])[:2], s.get("risks", [])[:1], s.get("questions", [])[:1]


def export(rec, rid, out, formats):
    r = rec["reviews"][rid]
    team, ap = rec.get("team", {}), rec.get("approvals", {}).get(rid)
    name = lambda x: team.get(x, {}).get("name", x or "")
    dec = rec.get("decisions", {})
    deals = [{**rec.get("deals", {}).get(i, {}), **r.get("snapshot", {}).get(i, {}), "id": i} for i in r["dealIds"]]
    o = dict(owner=name(r.get("owner") or (ap or {}).get("by")), approved=dict(by=name(ap["by"]), at=ap["at"][:16].replace("T", " ") + " UTC") if ap else None,
             final=ap["final"] if ap and ap.get("final") else {i: d["call"] for i, d in dec.items() if d.get("call") and i in r["dealIds"]})
    foot = f"Deal Intelligence Agent | {r['from']} to {r['to']} | version {r.get('version', 1)} | {'Approved' if ap else 'Draft'}"
    js = "(()=>{const B=DR.model({...x.r,id:x.id},x.deals,x.o),b=u=>Buffer.from(u).toString('base64');return{name:DR.fileName(x.r,x.o),docx:b(DR.docx(B,x.t,x.f)),pdf:b(DR.pdf(B,x.t,x.f))}})()"
    res = page(js, dict(r=r, id=rid, deals=deals, o=o, t=f"Deal Intelligence Agent review {r['from']} to {r['to']}", f=foot))
    import base64
    os.makedirs(out, exist_ok=True)
    for k in formats:
        path = os.path.join(out, f"{res['name']}.{k}")
        with open(path, "wb") as f:
            f.write(base64.b64decode(res[k]))
        print(path)


def match(rec, r):
    """(company key, certain). Same website or same name matches; same name with another website is uncertain."""
    names, web = {norm(x) for x in [r.get("company"), r.get("legalName"), *(r.get("aliases") or [])] if x}, domain(r.get("website"))
    hits, unsure = [], []
    for i, d in rec["deals"].items():
        dn, dw = {norm(x) for x in [d["company"], d.get("legalName"), *(d.get("aliases") or [])] if x}, domain(d.get("website"))
        if web and dw and web == dw:
            hits.append(i)
        elif names & dn:
            (unsure if web and dw else hits).append(i)
    return hits, unsure


LABELS = dict(foundOn="First found", shortlisted="Shortlisted", rejected="Rejected", score="Original score", rationale="Original reasoning", reviewed="Reviewed by the team",
              followUp="Follow-up", lastContact="Last contact", founderResponse="Founder response", meetings="Meetings", notes="Notes", commitments="Commitments",
              decision="Decision", rejectionReason="Reason for rejection", owner="Owner", portfolioLink="Portfolio link", comparable="Valuation comparable", research="Research")
PUBLIC = dict(amount="Amount", valuation="Valuation", stage="Stage", business="Business")


def finding(f, deal_date, kind):
    before = lambda k: str(f.get(k) or "9999") <= deal_date
    if f.get("portfolio") is True:
        return "Portfolio", "An existing portfolio company."
    if kind not in ("Deal sourcing", "Investment CRM"):
        return None, None
    if f.get("rejected") or str(f.get("decision", "")).lower() in ("rejected", "passed", "pass"):
        if before("decidedOn") or (not f.get("decidedOn") and before("foundOn")):
            return "Rejected", "An intentional pass. Check whether the original reason still holds."
        return "Evaluated", "Turned down, but the decision date is missing or after the round. Confirm before calling it a pass."
    if f.get("reviewed") or f.get("shortlisted"):
        return "Evaluated", "Evaluated before the round, with no decision recorded. A possible missed opportunity." if before("foundOn") else "Evaluated only after the round."
    if f.get("foundOn"):
        return "Evaluated", "Found before the round but never reviewed. A genuine missed opportunity." if before("foundOn") else "Found only after the round."
    return None, None


def reconcile(rec, inc):
    link, kind = inc["link"], inc["link"].get("type", "Other")
    old = rec.get("linkStatus", {}).get(link["id"], {})
    led, out = dict(old.get("ledger") or {}), dict(facts={}, conflicts={}, unmatched=[], uncertain=[], skipped=0, echoes=0)
    if link.get("access") == "Write only":
        sys.exit("This connection is write only. Do not read from it.")
    t, received, touched = now(), 0, set()
    for r in inc["records"]:
        if r.get("origin") == "deal-review":
            out["echoes"] += 1
            continue
        hits, unsure = match(rec, r)
        touched.update(hits)
        h = digest(r)
        if led.get(r["recordId"]) == h:
            out["skipped"] += 1
            continue
        if unsure and not hits:
            out["uncertain"].append(dict(recordId=r["recordId"], company=r.get("company"), possible=unsure))
            continue
        if not hits:
            out["unmatched"].append(dict(recordId=r["recordId"], company=r.get("company")))
            led[r["recordId"]] = h
            continue
        f, received = r.get("fields", {}), received + 1
        for i in hits:
            d = rec["deals"][i]
            relation, text = finding(f, d["date"], kind)
            items = [dict(label=v, value=("Yes" if f[k] is True else "No" if f[k] is False else str(f[k])), asOf=r.get("modifiedAt")) for k, v in LABELS.items() if f.get(k) not in (None, "")]
            fid = f"{i}--{link['id']}"
            out["facts"][fid] = dict(dealId=i, companyId=d.get("companyId"), linkId=link["id"], **{"from": link["name"]}, recordId=r["recordId"], syncedAt=t, items=items,
                                     **({"relationship": relation, "finding": text} if relation else {}))
            for k, label in PUBLIC.items():
                mine, theirs = d.get(k), f.get(k)
                if theirs in (None, "") or mine in (None, "", "Not disclosed") or norm(mine) == norm(theirs):
                    continue
                cid = f"{i}--{k}--{link['id']}"
                src = (d.get("sources") or [{}])[0]
                newer = str(r.get("modifiedAt") or "")[:10] > str(d.get("updated") or d["date"])
                rec_i = 1 if newer and f.get("sourceUrl") else 0
                out["conflicts"][cid] = dict(dealId=i, field=k, label=label, versions=[
                    dict(value=str(mine), **{"from": src.get("name", "Deal Intelligence Agent")}, url=src.get("url"), asOf=d.get("updated") or d["date"]),
                    dict(value=str(theirs), **{"from": link["name"]}, url=f.get("sourceUrl"), asOf=r.get("modifiedAt"), recordId=r["recordId"])],
                    recommended=rec_i, why="Newer, with a source link." if rec_i else "Backed by the linked public source. The other version has no newer source.")
        led[r["recordId"]] = h
    if inc.get("complete") and kind in ("Deal sourcing", "Investment CRM"):
        for i, d in rec["deals"].items():
            fid = f"{i}--{link['id']}"
            if i not in touched and fid not in rec.get("facts", {}) and not any(i in u["possible"] for u in out["uncertain"]):
                out["facts"][fid] = dict(dealId=i, companyId=d.get("companyId"), linkId=link["id"], **{"from": link["name"]}, syncedAt=t, items=[], relationship="Previously unknown",
                                         finding=f"Not found in {link['name']}, so there is no record that we evaluated it.")
    out["linkStatus"] = {link["id"]: {**old, "result": "ok", "method": inc.get("method", "records"), "testedAt": t, "lastSync": t, "received": old.get("received", 0) + received, "sent": old.get("sent", 0),
                                      "skipped": out["skipped"] + out["echoes"], "conflicts": len(out["conflicts"]), "ledger": led,
                                      "message": f"{received} record{'s' if received != 1 else ''} matched. {len(out['unmatched'])} had no matching deal here."}}
    return out


def outgoing(rec, link_id, ids):
    l, s = rec.get("links", {}).get(link_id), rec.get("linkStatus", {}).get(link_id, {})
    if not l:
        sys.exit("Unknown connection.")
    if l.get("enabled") is False or l["access"] == "Read only":
        sys.exit("This connection does not allow sending.")
    led, out, skipped = dict(s.get("sentLedger") or {}), {}, 0
    for i in ids:
        d, e = rec["deals"][i], rec.get("decisions", {}).get(i, {})
        doc = dict(origin="deal-review", originId=i, companyId=d.get("companyId"), company=d["company"], business=d["business"], sector=d["sector"], stage=d["stage"], announced=d["date"],
                   amount=d.get("amount"), currency=d.get("currency"), valuation=d.get("valuation"), investors=d.get("investors"), recommendation=d["call"], reason=d["reason"],
                   nextAction=d["action"], sources=[x["url"] for x in d["sources"]], status="Suggested by Deal Intelligence Agent")
        if l.get("private") and e:
            doc["ourDecision"] = {k: e.get(k) for k in ("call", "reason", "owner")}
        h = digest(doc)
        if led.get(i) == h:
            skipped += 1
            continue
        led[i], out["deal-review--" + i] = h, doc
    return dict(records=out, skipped=skipped, sentLedger=led)


def workbook(rec, path):
    from openpyxl import Workbook
    from openpyxl.styles import Alignment, Font, PatternFill
    from openpyxl.utils import get_column_letter
    j = lambda v: "\n".join(map(str, v)) if isinstance(v, list) else v
    dec, wb = rec.get("decisions", {}), Workbook()
    tabs = {
        "Deals": (["Deal ID", "Company", "Business", "Sector", "Stage", "Type", "Announced", "Amount", "Currency", "Investors or buyer", "Valuation", "Recommendation", "Confidence", "Mandate fit", "Score", "Evidence %", "Reason", "Next action", "Human call", "Human reason", "Owner", "Sources"],
                  [[i, d["company"], d["business"], d["sector"], d["stage"], d["type"], d["date"], d.get("amount", "Not disclosed") if d.get("amount") is not None else "Not disclosed", d.get("currency"), d.get("investors"), d.get("valuation"), d["call"], d["confidence"], d["fit"], d.get("score") if d.get("score") is not None else "Unscored", d.get("coverage"), d["reason"], d["action"], dec.get(i, {}).get("call"), dec.get(i, {}).get("reason"), dec.get(i, {}).get("owner"), "\n".join(s["url"] for s in d["sources"])] for i, d in sorted(rec.get("deals", {}).items(), key=lambda x: x[1]["date"])]),
        "Criteria": (["Version", "Effective", "What we look for", "Stages", "Cheque US$m", "Ownership %", "Holding period", "Target multiple", "Hard exclusions", "Watchlist"] + FACTORS,
                     [[c["version"], c.get("effective"), c["text"], c["stages"], f"{c['chequeMin']} to {c['chequeMax']}", f"{c['ownMin']} to {c['ownMax']}", c["horizon"], c["moic"], c["exclusions"], c["watchlist"]] + [c["weights"][k] for k in FACTORS] for c in sorted(rec.get("criteria", {}).values(), key=lambda c: c["version"])]),
        "Reviews": (["Review ID", "From", "To", "Criteria", "Status", "Approved by", "Deals", "New", "Lessons", "Coverage"],
                    [[i, r["from"], r["to"], r["criteria"], "Approved" if i in rec.get("approvals", {}) else "Draft", rec.get("approvals", {}).get(i, {}).get("by"), len(r["dealIds"]), len(r.get("newIds", [])), j(r.get("lessons")), "\n".join(f"{c['sector']}: {c['level']}. {c['why']}" for c in r.get("coverage", []))] for i, r in rec.get("reviews", {}).items()]),
        "Connections": (["Connection ID", "Artifact", "Type", "Purpose", "Access", "Synchronise", "Last sync", "Received", "Sent"],
                        [[i, l["name"], l["type"], l["purpose"], l["access"], l["frequency"], rec.get("linkStatus", {}).get(i, {}).get("lastSync"), rec.get("linkStatus", {}).get(i, {}).get("received"), rec.get("linkStatus", {}).get(i, {}).get("sent")] for i, l in rec.get("links", {}).items()]),
    }
    wb.remove(wb.active)
    for name, (head, rows) in tabs.items():
        ws = wb.create_sheet(name)
        ws.append(head)
        for r in rows:
            ws.append([("'" + v if isinstance(v, str) and v[:1] in "=+-@" else v) for v in r])
        for c in ws[1]:
            c.font, c.fill = Font(bold=True, color="FFFFFF"), PatternFill("solid", fgColor="23282E")
        for n, h in enumerate(head, 1):
            ws.column_dimensions[get_column_letter(n)].width = 40 if h in ("Reason", "Sources", "Business", "Lessons", "Coverage", "What we look for", "Investors or buyer", "Next action") else 18
        for row in ws.iter_rows():
            for c in row:
                c.alignment = Alignment(wrap_text=True, vertical="top")
        ws.freeze_panes, ws.auto_filter.ref = "C2", ws.dimensions
    wb.save(path)


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("command", choices=["validate", "score", "match", "seal", "docs", "schedule", "export", "reconcile", "outgoing", "workbook"])
    p.add_argument("records")
    p.add_argument("incoming", nargs="?")
    p.add_argument("--out")
    p.add_argument("--only", default="")
    p.add_argument("--link")
    p.add_argument("--deals", default="")
    p.add_argument("--saved")
    p.add_argument("--review")
    p.add_argument("--at")
    p.add_argument("--criteria", type=int, help="mandate version chosen for this run")
    p.add_argument("--format", default="docx,pdf")
    a = p.parse_args()
    rec = load(a.records)
    global CHOSEN
    CHOSEN = a.criteria
    if a.command == "validate":
        bad = validate(rec, load(a.saved) if a.saved else None)
        print("\n".join(bad) if bad else f"OK: {len(rec.get('deals', {}))} deals, {len(rec.get('reviews', {}))} reviews")
        sys.exit(bool(bad))
    if a.command == "schedule":
        t = datetime.datetime.fromisoformat((a.at or now()).replace("Z", "+00:00")).timestamp() * 1000
        print(json.dumps(page("({summary:DR.say(x.s),...DR.cron(x.s),next:DR.nextRuns(x.s,x.t,3).map(n=>new Date(n).toISOString()),due:DR.isDue(x.s,x.t)})", dict(s=rec, t=t)), indent=1))
        return
    if not a.out:
        sys.exit("--out is required")
    if a.command == "score":
        score(rec, [x for x in a.deals.split(",") if x])
        dump(a.out, rec)
    elif a.command == "match":
        res = compare(rec, load(a.incoming))
        dump(a.out, res)
        print(json.dumps(res, indent=1))
    elif a.command == "seal":
        seal(rec, a.review)
        dump(a.out, rec)
    elif a.command == "export":
        export(rec, a.review, a.out, a.format.split(","))
    elif a.command == "docs":
        only, man = set(filter(None, a.only.split(","))) or RESEARCH, []
        if only & HUMAN:
            sys.exit("These records belong to people and are not written by research: " + ", ".join(sorted(only & HUMAN)))
        for col in sorted(only):
            for i, d in rec.get(col, {}).items():
                if col == "settings" and i not in OUR_SETTINGS:
                    continue
                f = os.path.abspath(os.path.join(a.out, col, i + ".json"))
                dump(f, d)
                man.append(dict(op="set", path=f"{col}/{i}", file_path=f))
        dump(os.path.join(a.out, "manifest.json"), man)
        print(len(man), "records")
    elif a.command == "reconcile":
        r = reconcile(rec, load(a.incoming))
        dump(a.out, r)
        print({k: len(v) if hasattr(v, "__len__") else v for k, v in r.items()})
    elif a.command == "outgoing":
        r = outgoing(rec, a.link, [x for x in a.deals.split(",") if x])
        dump(a.out, r)
        print(len(r["records"]), "to send,", r["skipped"], "already up to date")
    else:
        workbook(rec, a.out)


if __name__ == "__main__":
    main()
