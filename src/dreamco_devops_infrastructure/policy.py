"""Fail-closed policy checks for infrastructure manifests; never deploys resources."""
from __future__ import annotations
from dataclasses import asdict,dataclass
import hashlib,hmac,json
from typing import Any
SCHEMA="dreamco.buddy_envelope.v1"
@dataclass(frozen=True)
class PolicyResult:
    passed:bool
    blockers:tuple[str,...]
    resource_count:int
@dataclass(frozen=True)
class BuddyEnvelope:
    task_id:str;target_repository:str;objective:str;issued_at:str;inputs:dict[str,Any];signature:str="";schema:str=SCHEMA
def _canonical(e:BuddyEnvelope)->bytes:
    d=asdict(e);d.pop("signature",None);return json.dumps(d,sort_keys=True,separators=(",",":"),ensure_ascii=False).encode()
def sign_envelope(e:BuddyEnvelope,key:bytes)->BuddyEnvelope:
    if not key:raise ValueError("HMAC key is required")
    return BuddyEnvelope(**{**asdict(e),"signature":hmac.new(key,_canonical(e),hashlib.sha256).hexdigest()})
def verify_envelope(e:BuddyEnvelope,key:bytes,repo:str)->bool:
    if not key or e.schema!=SCHEMA or e.target_repository!=repo:return False
    return hmac.compare_digest(hmac.new(key,_canonical(e),hashlib.sha256).hexdigest(),e.signature)
def validate_manifest(manifest:dict[str,Any])->PolicyResult:
    blockers=[]
    if manifest.get("schema")!="dreamco.infrastructure_manifest.v1":blockers.append("unsupported manifest schema")
    resources=manifest.get("resources")
    if not isinstance(resources,list):return PolicyResult(False,tuple(blockers+["resources must be a list"]),0)
    seen=set()
    for i,item in enumerate(resources):
        if not isinstance(item,dict):blockers.append(f"resource {i} must be an object");continue
        name=str(item.get("name","")).strip()
        if not name:blockers.append(f"resource {i} requires a name")
        if name in seen:blockers.append(f"duplicate resource name: {name}")
        seen.add(name)
        if item.get("owner") is None or not str(item.get("owner","")).strip():blockers.append(f"{name or i}: owner is required")
        if item.get("environment") not in {"development","staging","production"}:blockers.append(f"{name or i}: invalid environment")
        if item.get("network_exposure","private")=="public" and item.get("public_exposure_approved") is not True:blockers.append(f"{name or i}: public exposure requires explicit approval")
        permissions=item.get("permissions",[])
        if not isinstance(permissions,list):blockers.append(f"{name or i}: permissions must be a list")
        elif "*" in permissions or "admin" in permissions:blockers.append(f"{name or i}: wildcard/admin permissions are prohibited")
        if item.get("kind") in {"bucket","database","volume"} and item.get("encryption")!="enabled":blockers.append(f"{name or i}: storage encryption must be enabled")
        if item.get("rollback_plan") is not True:blockers.append(f"{name or i}: rollback plan is required")
    return PolicyResult(not blockers,tuple(blockers),len(resources))
