"""Strict fixture validation and batch duplicate preflight."""
import json
import re
from datetime import date
from collections import defaultdict

class RuleError(ValueError):
    pass

def require(condition, code):
    if not condition:
        raise RuleError(code)

def mapping(value):
    require(isinstance(value,dict),"INVALID_RECORD")
    return value

def array(value):
    require(isinstance(value,list),"INVALID_ARRAY")
    return value

def text(row,key):
    value=row.get(key)
    require(isinstance(value,str) and bool(value.strip()),"INVALID_"+key.upper())
    return value.strip()

def identifier(row,key):
    value=text(row,key).upper()
    require(re.fullmatch(r"[A-Z0-9][A-Z0-9_-]{0,39}",value) is not None,"INVALID_"+key.upper())
    return value

def integer(row,key,minimum=0,maximum=100000000):
    value=row.get(key)
    require(type(value) is int and minimum<=value<=maximum,"INVALID_"+key.upper())
    return value

def date_iso(value):
    require(isinstance(value,str),"INVALID_DATE")
    try: d=date.fromisoformat(value)
    except ValueError: raise RuleError("INVALID_DATE") from None
    require(d.isoformat()==value,"INVALID_DATE")
    return value

def canonical(obj):
    return json.dumps(obj,sort_keys=True,separators=(",",":"),allow_nan=False)

def batch_unique(rows,key):
    """All conflicting normalized IDs blocked before effects; exact duplicates ignored."""
    fingerprints=defaultdict(set)
    for row in rows:
        try: rid=identifier(mapping(row),key)
        except RuleError: continue
        fingerprints[rid].add(canonical(row))
    used=set()
    for row in rows:
        try: rid=identifier(mapping(row),key)
        except RuleError as exc:
            yield row,None,str(exc)
            continue
        if len(fingerprints[rid])>1: code="ID_CONFLICT"
        elif rid in used: code="EXACT_DUPLICATE"
        else:
            code="PROCESS"
            used.add(rid)
        yield row,rid,code
