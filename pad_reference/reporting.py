"""Read local operational CSV export; generate date-specific KPIs and safe HTML."""
from decimal import Decimal, ROUND_HALF_UP
from html import escape
import csv
from .common import RuleError, require, identifier, date_iso, batch_unique

FIELDS=("job_id","report_date","team","status","duration_minutes")
STATUSES=("COMPLETE","PENDING","FAILED")

def read_csv(path):
    with open(path,encoding="utf-8-sig",newline="") as f:
        reader=csv.DictReader(f)
        require(reader.fieldnames is not None and len(reader.fieldnames)==len(FIELDS) and set(reader.fieldnames)==set(FIELDS),"INVALID_CSV_HEADERS")
        result=[]
        for row in reader:
            require(None not in row and all(v is not None for v in row.values()),"MALFORMED_CSV_ROW")
            result.append(row)
        return result

def normalize(row,config):
    rid=identifier(row,"job_id")
    day=date_iso(row.get("report_date"))
    team=identifier(row,"team")
    require(team in config["teams"],"UNKNOWN_TEAM")
    status=identifier(row,"status")
    require(status in STATUSES,"INVALID_STATUS")
    duration=row.get("duration_minutes")
    require(isinstance(duration,str) and duration.isascii() and duration.isdigit() and len(duration)<=6 and int(duration)<=1440,"INVALID_DURATION")
    return dict(job_id=rid,report_date=day,team=team,status=status,duration_minutes=int(duration))

def metrics(rows):
    counts={s.lower():sum(r["status"]==s for r in rows) for s in STATUSES}
    minutes=sum(r["duration_minutes"] for r in rows if r["status"]=="COMPLETE")
    n=counts["complete"]
    return dict(jobs=len(rows),**counts,complete_minutes=minutes,
        avg_complete_minutes=float((Decimal(minutes)/Decimal(n)).quantize(Decimal("0.1"),rounding=ROUND_HALF_UP)) if n else None)

def run(rows,config):
    target=date_iso(config["report_date"])
    normalized=[]; provenance=[]; audit=[]; tainted=set()
    for n,row in enumerate(rows,2):
        try: item=normalize(row,config)
        except RuleError as exc:
            try: rid=identifier(row,"job_id"); tainted.add(rid)
            except RuleError: rid=None
            audit.append(dict(row=n,job_id=rid,status="review",code=str(exc))); continue
        normalized.append(item); provenance.append(n)
    accepted=[]
    for (row,rid,code),n in zip(batch_unique(normalized,"job_id"),provenance):
        if rid in tainted: code="ID_HAS_INVALID_ROW"
        if code=="PROCESS" and row["report_date"]!=target:
            status="excluded"; code="OTHER_DATE"
        elif code=="PROCESS":
            accepted.append(row); status="accepted"; code="VALIDATED"
        else: status="ignored" if code=="EXACT_DUPLICATE" else "review"
        audit.append(dict(row=n,job_id=rid,status=status,code=code))
    audit.sort(key=lambda x:x["row"])
    return {"report_date":target,"details":accepted,"audit":audit,"overall":metrics(accepted),
            "by_team":{team:metrics([r for r in accepted if r["team"]==team]) for team in config["teams"]}}

def html_report(report):
    fmt=lambda v:"n.a." if v is None else str(v)
    headers=("Team","Jobs","Complete","Pending","Failed","Complete minutes","Avg complete minutes")
    rows=[("Overall",report["overall"]),*report["by_team"].items()]
    body="".join("<tr>"+"".join("<td>"+escape(fmt(v))+"</td>" for v in [team,*[m[k] for k in ("jobs","complete","pending","failed","complete_minutes","avg_complete_minutes")]])+"</tr>" for team,m in rows)
    return """<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width"><title>Daily operations report</title><style>body{font:16px Arial,sans-serif;color:#142e48;margin:40px;max-width:1000px}h1{margin-bottom:4px}p{color:#526880}table{border-collapse:collapse;width:100%%}th{background:#133b60;color:white;text-align:left;padding:12px}td{padding:12px;border-bottom:1px solid #dce7ef}tr:first-child{font-weight:bold;background:#e8f3f8}td:not(:first-child){text-align:right}caption{text-align:left;margin:16px 0}</style><h1>Daily operations report</h1><p>TechGiantInfo Private Limited | Fictional sample data | %s</p><table><caption>Validated jobs only. Average duration applies to completed jobs.</caption><thead><tr>%s</tr></thead><tbody>%s</tbody></table><p>Review, duplicate and out-of-date rows are excluded. See the JSON audit report for details.</p></html>""" % (escape(report["report_date"]),"".join("<th>"+escape(h)+"</th>" for h in headers),body)
