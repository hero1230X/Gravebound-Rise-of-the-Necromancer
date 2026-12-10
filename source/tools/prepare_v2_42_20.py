#!/usr/bin/env python3
"""Prepare owner controls, collision bounds and manifests for v2.42.20."""
from __future__ import annotations
import argparse,json
from pathlib import Path
from prepare_v2_42_19 import apply as apply_v219

VERSION=[2,42,20]
def apply(root:Path)->dict:
 result=apply_v219(root)
 bp=root/"src"/"BP";rp=root/"src"/"RP"
 for pack in (bp,rp):
  p=pack/"manifest.json";m=json.loads(p.read_text(encoding="utf-8"))
  m["header"]["version"]=VERSION
  for module in m.get("modules",[]):module["version"]=VERSION
  p.write_text(json.dumps(m,indent=2)+"\n",encoding="utf-8")
 bm=json.loads((bp/"manifest.json").read_text(encoding="utf-8"))
 rm=json.loads((rp/"manifest.json").read_text(encoding="utf-8"))
 for dep in bm.get("dependencies",[]):
  if dep.get("uuid")==rm["header"]["uuid"]:dep["version"]=VERSION
 (bp/"manifest.json").write_text(json.dumps(bm,indent=2)+"\n",encoding="utf-8")
 return result
if __name__=="__main__":
 p=argparse.ArgumentParser();p.add_argument("--root",type=Path,required=True);a=p.parse_args()
 r=apply(a.root);print("Prepared v2.42.20 manifests; Bedrock Script API pins remain 2.11.0 and 2.3.0.")
