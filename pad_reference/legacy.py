"""Scripted, in-memory customer migration with readback and bounded retry."""
import re
from .common import RuleError, require, mapping, array, text, identifier, integer, batch_unique

def fields(row,config):
    cid=identifier(row,"customer_id")
    name=text(row,"customer_name")
    require(len(name)<=100,"INVALID_CUSTOMER_NAME")
    email=text(row,"email").lower()
    # Fictional, non-deliverable domains only in this local demonstration.
    require(re.fullmatch(r"[a-z0-9._+-]+@example\.(?:com|org|net)",email) is not None,"INVALID_EMAIL")
    region=identifier(row,"region")
    require(region in config["regions"],"UNKNOWN_REGION")
    return cid,dict(customer_name=name,email=email,region=region)

def run(data,config):
    mapping(data)
    cap=integer(config,"max_attempts",1,10)
    target={}
    for row in array(data.get("existing_records",[])):
        cid,record=fields(mapping(row),config)
        require(cid not in target,"DUPLICATE_TARGET_MASTER")
        target[cid]=record
    audit=[]
    for index,(row,cid,code) in enumerate(batch_unique(array(data.get("customers")),"customer_id"),1):
        def outcome(status,reason,attempts=0):
            audit.append(dict(row=index,customer_id=cid,status=status,code=reason,attempts=attempts))
        if code!="PROCESS":
            outcome("ignored" if code=="EXACT_DUPLICATE" else "review",code)
            continue
        try:
            _,record=fields(row,config)
            script=array(row.get("script"))
            require(bool(script) and all(isinstance(s,str) and s in ("success","prewrite_timeout","saved_timeout","uncertain_save","selector_error") for s in script),"INVALID_SCRIPT")
        except RuleError as exc:
            outcome("review",str(exc)); continue
        if cid in target:
            same=target[cid]==record
            outcome("reconciled" if same else "review","EXISTING_MATCH" if same else "EXISTING_CONFLICT"); continue
        status="review"; reason="RETRY_EXHAUSTED" if len(script)>=cap else "FIXTURE_OUTCOMES_EXHAUSTED"; attempts=0
        for signal in script[:cap]:
            attempts+=1
            if signal=="prewrite_timeout": continue
            if signal=="uncertain_save":
                reason="SAVE_STATUS_UNKNOWN"; break
            if signal=="selector_error":
                reason="SELECTOR_ERROR"; break
            target[cid]=dict(record)
            status="reconciled" if signal=="saved_timeout" else "created_simulated"
            reason="CONFIRMED_AFTER_TIMEOUT" if signal=="saved_timeout" else "CONFIRMED_WRITE"
            break
        outcome(status,reason,attempts)
    return {"target_register":target,"results":audit}
