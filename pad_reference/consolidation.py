"""Read actual XLSX fixtures (read-only); validate and consolidate canonical rows."""
from pathlib import Path
from openpyxl import load_workbook
from .common import RuleError, require, identifier, integer, date_iso, batch_unique

KEYS=("order_id","region","sku","quantity","unit_cost_cents","order_date")

def read_sources(base,config):
    records=[]
    for source in config["sources"]:
        path=Path(base)/source["filename"]
        wb=load_workbook(path,read_only=True,data_only=False,keep_links=False)
        try:
            ws=wb[source["sheet"]]
            hr=source["header_row"]
            header=[c.value for c in next(ws.iter_rows(min_row=hr,max_row=hr))]
            positions={}
            for canonical, label in source["columns"].items():
                require(header.count(label)==1,"MISSING_OR_AMBIGUOUS_HEADER:"+label)
                positions[canonical]=header.index(label)
            require(set(positions)==set(KEYS),"INVALID_COLUMN_MAPPING")
            for row_n,row in enumerate(ws.iter_rows(min_row=hr+1),hr+1):
                if all(c.value is None for c in row): continue
                values={key:row[pos].value for key,pos in positions.items()}
                formula=any(row[pos].data_type=="f" for pos in positions.values())
                records.append((source["filename"],row_n,values,formula))
        finally: wb.close()
    return records

def normalize(row,config):
    order=identifier(row,"order_id")
    region=identifier(row,"region")
    require(region in config["regions"],"UNKNOWN_REGION")
    sku=identifier(row,"sku")
    qty=integer(row,"quantity",1,100000)
    unit=integer(row,"unit_cost_cents",0,10000000)
    day=date_iso(row.get("order_date"))
    return dict(order_id=order,region=region,sku=sku,quantity=qty,unit_cost_cents=unit,order_date=day)

def run(records,config):
    # Stage valid normalized rows, preserving source provenance; a malformed
    # row with a known ID blocks otherwise valid occurrences of the same ID.
    valid=[]; provenance=[]; audit=[]; tainted=set()
    for filename,row_n,row,formula in records:
        try:
            require(not formula,"FORMULA_INPUT_NOT_ALLOWED")
            item=normalize(row,config)
        except RuleError as exc:
            try: bad=identifier(row,"order_id"); tainted.add(bad)
            except RuleError: bad=None
            audit.append(dict(source=filename,row=row_n,order_id=bad,status="review",code=str(exc)))
            continue
        valid.append(item); provenance.append((filename,row_n))
    accepted=[]
    for (row,rid,code),(filename,row_n) in zip(batch_unique(valid,"order_id"),provenance):
        if rid in tainted: code="ID_HAS_INVALID_ROW"
        if code=="PROCESS":
            accepted.append(dict(row,extended_cost_cents=row["quantity"]*row["unit_cost_cents"]))
            status="accepted"; code="VALIDATED"
        else: status="ignored" if code=="EXACT_DUPLICATE" else "review"
        audit.append(dict(source=filename,row=row_n,order_id=rid,status=status,code=code))
    audit.sort(key=lambda x:(x["source"],x["row"]))
    return {"accepted_rows":accepted,"audit":audit,"totals":{"orders":len(accepted),
        "quantity":sum(r["quantity"] for r in accepted),"extended_cost_cents":sum(r["extended_cost_cents"] for r in accepted)}}
