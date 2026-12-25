import json
import unittest
from pathlib import Path
from copy import deepcopy
from pad_reference import legacy, consolidation, reporting
from pad_reference.common import RuleError, identifier, integer, date_iso, batch_unique

ROOT=Path(__file__).resolve().parents[1]/"demos"
def fixtures(folder):
    base=ROOT/folder
    return base,json.loads((base/"configuration/reference-config.json").read_text()),json.loads((base/"expected-output/result.json").read_text())

class CommonTests(unittest.TestCase):
    def test_identifier_normalization(self): self.assertEqual(identifier({"id":" x-1 "},"id"),"X-1")
    def test_invalid_identifier(self):
        for value in ("=A1","",123,"bad id"):
            with self.subTest(value=value),self.assertRaises(RuleError): identifier({"id":value},"id")
    def test_integer(self):
        for val in (True,False,1.2,"1",-1):
            with self.subTest(val=val),self.assertRaises(RuleError): integer({"n":val},"n")
    def test_zero_allowed(self): self.assertEqual(integer({"n":0},"n"),0)
    def test_invalid_date(self):
        for val in ("2027-02-30","20270101",None):
            with self.subTest(val=val),self.assertRaises(RuleError): date_iso(val)
    def test_leap_date(self): self.assertEqual(date_iso("2028-02-29"),"2028-02-29")
    def test_duplicate(self):
        row={"id":"x","amount":2};self.assertEqual([x[2] for x in batch_unique([row,row],"id")],["PROCESS","EXACT_DUPLICATE"])
    def test_conflict(self):
        self.assertEqual([x[2] for x in batch_unique([{"id":"x","amount":2},{"id":"X","amount":3}],"id")],["ID_CONFLICT","ID_CONFLICT"])
    def test_malformed(self): self.assertEqual(list(batch_unique([None],"id"))[0][2],"INVALID_RECORD")

class LegacyTests(unittest.TestCase):
    def setUp(self):
        base,self.cfg,self.expected=fixtures("legacy-application-automation")
        self.data=json.loads((base/"sample-data/customers.json").read_text())
    def one(self,**changes):
        row=self.data["customers"][0]|changes
        return legacy.run({"existing_records":self.data["existing_records"],"customers":[row]},self.cfg)
    def outcome(self,**changes): return self.one(**changes)["results"][0]
    def test_regression(self): self.assertEqual(legacy.run(self.data,self.cfg),self.expected)
    def test_success(self): self.assertEqual(self.outcome()["status"],"created_simulated")
    def test_prewrite_retry(self): self.assertEqual(self.outcome(script=["prewrite_timeout","success"])["attempts"],2)
    def test_retry_cap(self):
        r=self.one(script=["prewrite_timeout"]*3+["success"])
        self.assertEqual(r["results"][0]["code"],"RETRY_EXHAUSTED");self.assertNotIn("C-001",r["target_register"])
    def test_short_fixture(self): self.assertEqual(self.outcome(script=["prewrite_timeout"])["code"],"FIXTURE_OUTCOMES_EXHAUSTED")
    def test_after_save_timeout(self):
        r=self.one(script=["saved_timeout","success"])
        self.assertEqual(r["results"][0]["code"],"CONFIRMED_AFTER_TIMEOUT");self.assertEqual(r["results"][0]["attempts"],1)
        self.assertIn("C-001",r["target_register"])
    def test_uncertain_save(self):
        r=self.one(script=["uncertain_save","success"])
        self.assertEqual(r["results"][0]["code"],"SAVE_STATUS_UNKNOWN");self.assertNotIn("C-001",r["target_register"])
    def test_selector_error(self): self.assertEqual(self.outcome(script=["selector_error","success"])["attempts"],1)
    def test_invalid_region(self): self.assertEqual(self.outcome(region="UNKNOWN")["code"],"UNKNOWN_REGION")
    def test_bad_email(self): self.assertEqual(self.outcome(email="someone@invalid.test")["code"],"INVALID_EMAIL")
    def test_blank_name(self): self.assertEqual(self.outcome(customer_name=" ")["code"],"INVALID_CUSTOMER_NAME")
    def test_existing_match(self):
        row=self.data["existing_records"][0]|{"script":["success"]}
        self.assertEqual(legacy.run({"existing_records":self.data["existing_records"],"customers":[row]},self.cfg)["results"][0]["code"],"EXISTING_MATCH")
    def test_existing_conflict(self): self.assertEqual(self.outcome(customer_id="C-EX")["code"],"EXISTING_CONFLICT")
    def test_duplicate(self):
        self.data["customers"]=self.data["customers"][:2]
        r=legacy.run(self.data,self.cfg);self.assertEqual(r["results"][1]["code"],"EXACT_DUPLICATE");self.assertEqual(len(r["target_register"]),2)
    def test_duplicate_conflict(self):
        self.data["customers"]=self.data["customers"][-2:]
        self.assertNotIn("C-008",legacy.run(self.data,self.cfg)["target_register"])
    def test_bad_script(self): self.assertEqual(self.outcome(script=["bad"])["code"],"INVALID_SCRIPT")

class ExcelTests(unittest.TestCase):
    def setUp(self):
        base,self.cfg,self.expected=fixtures("excel-data-consolidation")
        self.base=base;self.records=consolidation.read_sources(base/"sample-data",self.cfg)
    def one(self,**changes):
        src,n,row,formula=self.records[0];return consolidation.run([(src,n,row|changes,formula)],self.cfg)
    def code(self,**changes): return self.one(**changes)["audit"][0]["code"]
    def test_actual_input_workbooks(self):
        self.assertEqual(len(self.records),11)
        self.assertEqual(self.records[0][2]["order_id"],"O-101")
        self.assertEqual(self.records[5][2]["order_id"],"O-101")
    def test_fixture(self): self.assertEqual(consolidation.run(self.records,self.cfg),self.expected)
    def test_extended_cost(self): self.assertEqual(self.one()["totals"]["extended_cost_cents"],3600)
    def test_zero_unit_cost(self): self.assertEqual(self.one(unit_cost_cents=0)["totals"]["extended_cost_cents"],0)
    def test_zero_qty(self): self.assertEqual(self.code(quantity=0),"INVALID_QUANTITY")
    def test_decimal_qty(self): self.assertEqual(self.code(quantity=2.5),"INVALID_QUANTITY")
    def test_invalid_cost(self): self.assertEqual(self.code(unit_cost_cents=-1),"INVALID_UNIT_COST_CENTS")
    def test_invalid_region(self): self.assertEqual(self.code(region="OTHER"),"UNKNOWN_REGION")
    def test_invalid_date(self): self.assertEqual(self.code(order_date="2027-02-30"),"INVALID_DATE")
    def test_bad_sku(self): self.assertEqual(self.code(sku="=malicious"),"INVALID_SKU")
    def test_formula_rejected(self):
        src,n,row,_=self.records[0];r=consolidation.run([(src,n,row,True)],self.cfg)
        self.assertEqual(r["audit"][0]["code"],"FORMULA_INPUT_NOT_ALLOWED")
    def test_normalized_duplicate(self):
        r=consolidation.run([self.records[0],self.records[5]],self.cfg)
        self.assertEqual(r["totals"]["orders"],1);self.assertIn("EXACT_DUPLICATE",[x["code"] for x in r["audit"]])
    def test_conflict(self):
        r=consolidation.run([self.records[4],self.records[8]],self.cfg)
        self.assertEqual(r["totals"]["orders"],0);self.assertTrue(all(a["code"]=="ID_CONFLICT" for a in r["audit"]))
    def test_invalid_row_taints_valid_id(self):
        src,n,row,_=self.records[0];r=consolidation.run([(src,n,row,False),(src,n+1,row|{"quantity":0},False)],self.cfg)
        self.assertEqual(r["totals"]["orders"],0);self.assertIn("ID_HAS_INVALID_ROW",[x["code"] for x in r["audit"]])
    def test_missing_header(self):
        self.cfg["sources"][0]["columns"]["sku"]="Bad header"
        with self.assertRaisesRegex(RuleError,"MISSING_OR_AMBIGUOUS_HEADER"):consolidation.read_sources(self.base/"sample-data",self.cfg)
    def test_totals(self):
        t=consolidation.run(self.records,self.cfg)["totals"];self.assertEqual(t,{"orders":5,"quantity":12,"extended_cost_cents":11200})

class ReportingTests(unittest.TestCase):
    def setUp(self):
        base,self.cfg,self.expected=fixtures("desktop-business-reporting")
        self.rows=reporting.read_csv(base/"sample-data/operations-export.csv")
    def one(self,**changes): return reporting.run([self.rows[0]|changes],self.cfg)
    def code(self,**changes): return self.one(**changes)["audit"][0]["code"]
    def test_regression(self): self.assertEqual(reporting.run(self.rows,self.cfg),self.expected)
    def test_counts(self):
        r=reporting.run(self.rows,self.cfg)["overall"];self.assertEqual((r["jobs"],r["complete"],r["pending"],r["failed"]),(6,3,2,1))
    def test_avg(self): self.assertEqual(reporting.run(self.rows,self.cfg)["overall"]["avg_complete_minutes"],40.0)
    def test_zero_complete(self): self.assertIsNone(self.one(status="PENDING",duration_minutes="0")["overall"]["avg_complete_minutes"])
    def test_zero_completed_duration(self): self.assertEqual(self.one(duration_minutes="0")["overall"]["avg_complete_minutes"],0.0)
    def test_other_date(self): self.assertEqual(self.code(report_date="2027-01-03"),"OTHER_DATE")
    def test_invalid_date(self): self.assertEqual(self.code(report_date="bad"),"INVALID_DATE")
    def test_bad_team(self): self.assertEqual(self.code(team="UNKNOWN"),"UNKNOWN_TEAM")
    def test_bad_status(self): self.assertEqual(self.code(status="OTHER"),"INVALID_STATUS")
    def test_invalid_duration(self):
        for v in ("bad","-1","1.2","1441",""):
            with self.subTest(v=v):self.assertEqual(self.code(duration_minutes=v),"INVALID_DURATION")
    def test_boundary_minutes(self): self.assertEqual(self.one(duration_minutes="1440")["overall"]["complete_minutes"],1440)
    def test_duplicate(self):
        r=reporting.run([self.rows[0],self.rows[0]],self.cfg);self.assertEqual(r["overall"]["jobs"],1)
    def test_conflict(self):
        r=reporting.run(self.rows[-2:],self.cfg);self.assertEqual(r["overall"]["jobs"],0)
    def test_invalid_taints_id(self):
        r=reporting.run([self.rows[0],self.rows[0]|{"duration_minutes":"bad"}],self.cfg);self.assertEqual(r["overall"]["jobs"],0)
    def test_html(self):
        h=reporting.html_report(reporting.run(self.rows,self.cfg));self.assertIn("Daily operations report",h);self.assertIn("n.a.",h)
    def test_team_breakdown(self):
        d=reporting.run(self.rows,self.cfg)["by_team"];self.assertEqual(d["SUPPORT"]["complete_minutes"],60);self.assertEqual(d["FINANCE"]["pending"],1)

if __name__=="__main__": unittest.main()
