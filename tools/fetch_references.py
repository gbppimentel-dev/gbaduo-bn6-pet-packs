"""Fetch pinned, public optional authoring references; never downloads ROMs."""
from pathlib import Path
import subprocess
ROOT=Path(__file__).resolve().parents[1]
REFS={
 'bn6f':('https://github.com/dism-exe/bn6f.git','d57c1968d27452de1042eff78b5dfbf124922666'),
 'TextPet':('https://github.com/Prof9/TextPet.git','6c6d70561290b42d8261f6d76b03051d534c7032'),
 'companions':('https://github.com/khumam/gba-duo-companions.git','02abd95fc04749739ef2c3670fcc2ac8123437bb'),
}
for name,(url,commit) in REFS.items():
    dest=ROOT/'references'/name;dest.parent.mkdir(exist_ok=True)
    if dest.exists():
        actual=subprocess.check_output(['git','-C',str(dest),'rev-parse','HEAD'],text=True).strip()
        if actual!=commit:raise SystemExit(f'{name} already exists at another revision; leaving it unchanged')
    else:
        subprocess.run(['git','clone','--no-checkout',url,str(dest)],check=True)
        subprocess.run(['git','-C',str(dest),'checkout','--detach',commit],check=True)
    print(name,commit)
