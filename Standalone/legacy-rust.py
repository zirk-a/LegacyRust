#!/usr/bin/env python3
import argparse, datetime, hashlib, json, os, re, shlex, shutil, subprocess, sys, tempfile
from pathlib import Path
HOME = Path.home()
ENV = dict(os.environ, PATH="/opt/homebrew/bin:/usr/local/bin:/usr/bin:/bin:/usr/sbin:/sbin:"+os.environ.get("PATH",""))
DEV = Path("/Applications/Xcode-13.4.1.app/Contents/Developer")
def configure(xcode):
    global DEV
    DEV = Path(xcode).expanduser().resolve()/"Contents/Developer"
    ENV["DEVELOPER_DIR"] = str(DEV)
def resolve_layout(path):
    path = Path(path).expanduser().resolve()
    data = json.loads(path.read_text())
    return path.parent, data
def check(c, **kw):
    return subprocess.check_output([str(x) for x in c],env=ENV,**kw)
def log(*a):
    print(*a,flush=True)
def stamp():
    return datetime.datetime.now().strftime("%Y%m%d-%H%M%S")+"-"+str(os.getpid())
def run(c,**kw):
    log("EXEC",shlex.join([str(x) for x in c]))
    subprocess.run([str(x) for x in c],env=ENV,check=True,**kw)
def sha(b): return hashlib.sha256(b).hexdigest()

def compile_rust(proj, cfg, records, folder, module, conf):
    if len(records)!=1:
        raise RuntimeError("Expected one Rust crate root (.rs) in Compile Sources; add Rust submodules via mod declarations.")
    src,flags=records[0]
    if flags:
        raise RuntimeError("Rust per-file flags are not supported")
    rustc=Path(conf["rustc"])
    target=Path(conf["target"])
    core=Path(conf["core"])
    builtins=Path(conf["builtins"])
    if not all(p.is_file() for p in (rustc,target,core,builtins)):
        raise RuntimeError("Existing Rust 1.90 files unavailable. Check the compiler and runtime paths.")
    archive=folder/("lib"+module+"_rust.a")
    renv=dict(ENV,RUSTC_BOOTSTRAP="1",IPHONEOS_DEPLOYMENT_TARGET="10.0")
    cmd=[str(rustc),str(src),"--crate-name",module.lower()+"_rust","--edition=2021",
         "--crate-type=staticlib","--target",str(target),"--extern","core="+str(core),
         "--extern","compiler_builtins="+str(builtins),"-L","dependency="+str(core.parent),
         "-C","panic=abort","-C","opt-level="+("1" if cfg=="Debug" else "2"),
         "-C","codegen-units=1","-C","debuginfo=0","--remap-path-prefix",str(src.parent)+"=Sources","-o",str(archive)]
    log("RUST_COMPILE",src,"TARGET",target)
    log("EXEC",shlex.join(cmd))
    subprocess.run(cmd,cwd=proj.parent,env=renv,check=True)
    if not archive.is_file() or archive.stat().st_size==0:
        raise RuntimeError("Rust did not produce its static archive")
    arch=check(["/usr/bin/lipo","-archs",archive],text=True).strip()
    if arch!="armv7":raise RuntimeError("Expected armv7 Rust archive, got "+arch)
    log("RUST_ARCHIVE_READY",archive,"BYTES",archive.stat().st_size,"ARCH",arch)
    return archive

def main():
    p=argparse.ArgumentParser(description="LegacyRust: compile one no_std crate to iOS ARMv7 static archive")
    p.add_argument("source",type=Path);p.add_argument("--layout",type=Path,default=Path(__file__).resolve().parent/"layout.json")
    p.add_argument("--output-dir",required=True,type=Path);p.add_argument("--module",required=True)
    p.add_argument("--debug",action="store_true")
    a=p.parse_args();root,layout=resolve_layout(a.layout)
    if not re.fullmatch(r"[A-Za-z_][A-Za-z0-9_]*",a.module):p.error("Invalid crate name")
    conf={k:str(root/layout[k]) for k in ("rustc","target","core","builtins")}
    out=a.output_dir.expanduser().resolve();out.mkdir(parents=True,exist_ok=True)
    work=out/(a.module+"-"+stamp());work.mkdir()
    src=a.source.expanduser().resolve()
    print(compile_rust(src.parent/"Standalone.xcodeproj","Debug" if a.debug else "Release",[(src,[])],work,a.module,conf))
if __name__=="__main__":main()
