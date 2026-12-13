# Created and owned by Shoukhin.
import json,re,math
from pathlib import Path
def ident(x):
    if not isinstance(x,str) or not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9_.-]{0,63}",x):raise ValueError("invalid identifier")
    return x
def integer(x,lo=0,hi=10**9):
    if type(x) is not int or not lo<=x<=hi:raise ValueError("integer outside bounds")
    return x
def rows(x,n=256):
    if not isinstance(x,list) or len(x)>n:raise ValueError("invalid array")
    return x
def text(x,n=200):
    if not isinstance(x,str) or not x.strip() or len(x)>n or any(ord(c)<32 for c in x):raise ValueError("invalid text")
    return x
def resolve_app():
    import DaVinciResolveScript as sdk
    app=sdk.scriptapp("Resolve")
    if not app:raise RuntimeError("Resolve scripting unavailable")
    return app
def project(app):
    pm=app.GetProjectManager();p=pm.GetCurrentProject() if pm else None
    if not p:raise RuntimeError("no active project")
    return p
def sha(x):
    if not isinstance(x,str) or not re.fullmatch(r"[a-f0-9]{64}",x):raise ValueError("invalid digest")
    return x
def table(xs):
    out={}
    for x in rows(xs,1000):
        i=ident(x["id"])
        if i in out:raise ValueError("duplicate asset")
        out[i]=sha(x["sha256"])
    return out
def run(d):
    local=table(d["local"]);proxies=table(d["proxies"]);seen=set();out=[]
    for x in rows(d["assets"],1000):
        i=ident(x["id"]);a=sha(x["original_sha256"]);b=sha(x["proxy_sha256"])
        if i in seen:raise ValueError("duplicate expected asset")
        seen.add(i);issues=[]
        for v,h,label in ((local,a,"original"),(proxies,b,"proxy")):
            if i not in v:issues.append(label+"_missing")
            elif v[i]!=h:issues.append(label+"_mismatch")
        out.append({"id":i,"issues":issues})
    extra=sorted((set(local)|set(proxies))-seen)
    return {"assets":out,"extra":extra,"manifest_complete":bool(out) and not extra and not any(x["issues"] for x in out),"cloud_sync_verified":False}
def kind(d):
    t=d.get("DbType") if isinstance(d,dict) else None
    return {"Disk":"disk","PostgreSQL":"postgresql","Cloud":"cloud"}.get(t,"unknown")
def inspect(app):
    pm=app.GetProjectManager()
    if not pm:raise RuntimeError("project manager unavailable")
    current=kind(pm.GetCurrentDatabase());libs=pm.GetDatabaseList()
    counts={}
    for v in rows(libs,500):
        k=kind(v);counts[k]=counts.get(k,0)+1
    return {"current_library_type":current,"library_counts":counts,"cloud_sync_verified":False}
