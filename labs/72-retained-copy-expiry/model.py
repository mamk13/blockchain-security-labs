"""Inventory/expiry fixture, not a filesystem erasure or compliance tool."""
from dataclasses import dataclass,replace
@dataclass(frozen=True)
class Copy:
    expiry:int
    removed:bool=False
class Inventory:
    def __init__(self):self.copies={}
    def add(self,key,expiry):
        if type(key) is not str or not key or key in self.copies:raise ValueError('new copy id')
        if type(expiry) is not int or expiry<0:raise ValueError('deadline')
        self.copies[key]=Copy(expiry)
    def clone(self,source,target,now):
        if not self.readable(source,now):raise ValueError('source unavailable')
        self.add(target,self.copies[source].expiry)
    def readable(self,key,now,*,check_expiry=True):
        if type(now) is not int or now<0:raise ValueError('trusted clock')
        item=self.copies[key]
        return not item.removed and (not check_expiry or now<item.expiry)
    def pending(self,now):
        if type(now) is not int or now<0:raise ValueError('trusted clock')
        return sorted(k for k,v in self.copies.items() if not v.removed and now>=v.expiry)
    def acknowledge(self,now,deleted_ids):
        ids=set(deleted_ids);due=set(self.pending(now))
        if not ids<=due:raise ValueError('unexpected deletion receipt')
        # A local receipt marks only its named copies; it cannot erase unknown copies.
        for key in ids:self.copies[key]=replace(self.copies[key],removed=True)
