"""Run the reference models; write JSON or generated CSV / HTML to a new directory."""
import argparse
import csv
import json
from pathlib import Path
from . import legacy, consolidation, reporting

FOLDERS={"legacy":"legacy-application-automation","excel":"excel-data-consolidation","reporting":"desktop-business-reporting"}
def csv_out(path,rows,fields):
    with path.open("w",encoding="utf-8",newline="") as f:
        w=csv.DictWriter(f,fieldnames=fields,lineterminator="\n")
        w.writeheader(); w.writerows(rows)

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("demo",choices=FOLDERS)
    parser.add_argument("--input-dir",type=Path)
    parser.add_argument("--config",type=Path)
    parser.add_argument("--output-dir",type=Path,help="New directory; never replaces existing output")
    args=parser.parse_args()
    base=Path(__file__).resolve().parent.parent/"demos"/FOLDERS[args.demo]
    inputs=args.input_dir or base/"sample-data"
    config=json.loads((args.config or base/"configuration/reference-config.json").read_text(encoding="utf-8"))
    if args.demo=="legacy":
        result=legacy.run(json.loads((inputs/"customers.json").read_text(encoding="utf-8")),config)
    elif args.demo=="excel": result=consolidation.run(consolidation.read_sources(inputs,config),config)
    else: result=reporting.run(reporting.read_csv(inputs/"operations-export.csv"),config)
    content=json.dumps(result,indent=2,sort_keys=True)+"\n"
    if not args.output_dir: print(content,end=""); return
    out=args.output_dir; out.mkdir(parents=True,exist_ok=False)
    (out/"result.json").write_text(content,encoding="utf-8")
    if args.demo=="excel":
        csv_out(out/"consolidated.csv",result["accepted_rows"],[*consolidation.KEYS,"extended_cost_cents"])
    if args.demo=="reporting":
        csv_out(out/"validated-jobs.csv",result["details"],reporting.FIELDS)
        (out/"daily-operations-report.html").write_text(reporting.html_report(result),encoding="utf-8")
if __name__=="__main__": main()
