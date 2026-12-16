"""Run in the extracted package. Python 3.10+, standard library only."""
from pathlib import Path
import hashlib,json,sys,urllib.request,subprocess,argparse
here=Path(__file__).resolve().parent
def prepare(offline):
    data=json.loads((here/'manifest.json').read_text(encoding='utf8'))
    base=here/'source'
    base.mkdir(exist_ok=True)
    for f in data['books']:
        name=f['path']
        assert Path(name).name==name
        path=base/name
        if path.exists():raw=path.read_bytes()
        elif offline:raw=(offline/name).read_bytes()
        else:
            url='https://raw.githubusercontent.com/morphgnt/sblgnt/'+data['sha']+'/'+name
            with urllib.request.urlopen(url,timeout=60) as resp:raw=resp.read()
        git=hashlib.sha1(b'blob '+str(len(raw)).encode()+b'\0'+raw).hexdigest()
        if git!=f['sha'] or len(raw)!=f['size']:raise ValueError('Check source file '+name)
        if not path.exists():path.write_bytes(raw)
def run():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--source',type=Path,help='Directory with pinned raw text files for offline use.')
    args=p.parse_args()
    prepare(args.source)
    for script in ['source_index.py','screen.py','analyze.py','parallels.py','verify.py']:
        subprocess.run([sys.executable,'-X','utf8','-B',str(here/script)],check=True,cwd=here)
    for line in (here/'checksums.txt').read_text(encoding='utf8').splitlines():
        sha,name=line.split('  ',1)
        if hashlib.sha256((here/name).read_bytes()).hexdigest()!=sha:
            raise ValueError('Reproduction differs for '+name)
    print('Reproduction matches all packaged checksums.')
if __name__=='__main__':run()
