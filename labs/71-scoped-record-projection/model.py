"""Synthetic export policy; identity context and field allowlist are trusted."""
from dataclasses import dataclass
@dataclass(frozen=True)
class Row:
    subject:str
    reference:str
    amount:int
    email:str
FIELDS=frozenset({'reference','amount'})
def export(rows,subject,fields,limit=10,*,check_scope=True):
    if type(subject) is not str or not subject:raise ValueError('trusted subject required')
    fields=tuple(fields)
    if len(set(fields))!=len(fields) or not set(fields)<=FIELDS:raise ValueError('field policy')
    if type(limit) is not int or not 0<=limit<=100:raise ValueError('page limit')
    selected=[r for r in rows if not check_scope or r.subject==subject]
    return {'count':len(selected),'rows':[{f:getattr(r,f) for f in fields} for r in selected[:limit]]}
