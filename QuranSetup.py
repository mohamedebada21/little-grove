"""Little Grove 2.4 public Quran setup for macOS."""
import os,sys,subprocess as sp,hashlib,shutil,json
from pathlib import Path

ADB=Path.home()/"Library/Android/sdk/platform-tools/adb"
ADB=next((p for p in (ADB,Path.home()/"Downloads/platform-tools/adb",Path(shutil.which("adb") or "/nonexistent")) if p.is_file()),ADB)
os.umask(0o077)
def adb(*args,check=True):
 r=sp.run([str(ADB),"-d",*map(str,args)],capture_output=True,text=True)
 if check and r.returncode:sys.exit((r.stderr or r.stdout).strip()+"\nConnect and unlock one Android device and authorize USB debugging.")
 return r.stdout.strip()
import zipfile,re,binascii
CACHE=Path.home()/"Library/Application Support/LittleGroveQuran24"
BASE="https://everyayah.com/data/Husary_128kbps/"
COUNTS=list(map(int,'7 286 200 176 120 165 206 75 129 109 123 111 43 52 99 128 111 110 98 135 112 78 118 64 77 227 93 88 69 60 34 30 73 54 45 83 182 88 75 85 54 53 89 59 37 35 38 29 18 45 60 49 62 55 78 96 29 22 24 13 14 11 11 18 12 12 30 52 52 44 28 28 20 56 40 31 50 40 46 42 29 19 36 25 22 17 19 26 30 20 15 21 11 8 8 19 5 8 8 11 11 8 3 9 5 4 7 3 6 3 5 4 5 6'.split()))
if len(COUNTS)!=114 or sum(COUNTS)!=6236:sys.exit("Invalid chapter index")
def fetch(url,p,large=False):
 args=['/usr/bin/curl','-fL','--proto','=https','--proto-redir','=https','--connect-timeout','25','--retry','3','--speed-limit','512','--speed-time','120','-o',str(p)]
 if large:args+=['-#','-C','-']
 else:args+=['-sS']
 sp.run(args+[url],check=True)
def textfiles(data):
 if len(data)!=114:raise ValueError("Missing chapters")
 names=[]
 result={}
 for c,(s,n) in enumerate(zip(data,COUNTS),1):
  if s['id']!=c or len(s['verses'])!=n:raise ValueError("Chapter count mismatch "+str(c))
  names.append(f"{c}   {s['transliteration']}   •   {s['name']}")
  lines=[]
  for i,v in enumerate(s['verses'],1):
   t=v['text']
   if v['id']!=i or not re.search('[ء-ي]',t) or len(t.splitlines())!=1 or '\n' in t or '\r' in t:raise ValueError(f"Unexpected verse {c}/{i}")
   lines.append(t)
  result[f"s{c}.txt"]='\n'.join(lines)
 result['names.txt']='\n'.join(names)
 return result
def texts():
 raw=CACHE/'quran.json'
 if raw.exists():return textfiles(json.loads(raw.read_bytes()))
 for root in ['https://cdn.jsdelivr.net/npm/','https://unpkg.com/']:
  try:
   tmp=CACHE/'text.part'
   fetch(root+'quran-json@3.1.2/dist/quran.json',tmp)
   files=textfiles(json.loads(tmp.read_bytes()))
   tmp.replace(raw)
   return files
  except (sp.CalledProcessError,ValueError,KeyError,TypeError) as e:print(e)
 raise ValueError("Could not verify the Quran text. Check the Mac internet connection and retry.")
def archive():
 p=CACHE/'husary.zip'
 if not p.exists():
  t=CACHE/'husary.part'
  if not zipfile.is_zipfile(t):
   try:fetch(BASE+'000_versebyverse.zip',t,True)
   except sp.CalledProcessError as e:
    if e.returncode not in (33,36):raise
    t.unlink(missing_ok=True)
    fetch(BASE+'000_versebyverse.zip',t,True)
  if not zipfile.is_zipfile(t):
   t.unlink(missing_ok=True)
   raise ValueError("Invalid ZIP. Run setup again.")
  t.replace(p)
 return zipfile.ZipFile(p)
def record(z,entry,name):
 if entry and 2048<entry.file_size<16000000:
  try:
   b=z.read(entry)
   if mp3(b):return b
  except (zipfile.BadZipFile,RuntimeError):pass
 p=CACHE/name
 fetch(BASE+name,p)
 b=p.read_bytes()
 if not mp3(b):raise ValueError("Invalid audio "+name)
 return b
def mp3(b):
 return 2048<len(b)<16000000 and (b.startswith(b'ID3') or (b[0]==255 and b[1]&224==224))
def transfer(pkg,z,files):
 idx={Path(e.filename).name.lower():e for e in z.infolist()}
 if len(idx)<6200:raise ValueError("Incomplete audio archive")
 dest="/sdcard/Android/data/"+pkg+"/files/grove-quran"
 adb("shell","mkdir","-p",dest)
 manifest=[]
 def send(parts):
  paths=[]
  for name,b in parts.items():
   path=CACHE/name
   path.write_bytes(b)
   paths.append(path)
   manifest.append(hashlib.sha256(b).hexdigest()+"  "+name)
  adb('push',*paths,dest+'/')
  for path in paths:path.unlink()
 send({n:t.encode('utf-8') for n,t in files.items()})
 for c,n in enumerate(COUNTS,1):
  print(f"Copying surah {c}/114",flush=True)
  parts={}
  for i in range(1,n+1):
   name=f'{c:03d}{i:03d}.mp3'
   parts[name]=record(z,idx.get(name),name)
  send(parts)
 m=CACHE/'verify.sha256'
 m.write_text('\n'.join(manifest)+'\n')
 adb('push',m,dest+'/')
 print("Checking tablet copies. This may take several minutes.",flush=True)
 out=adb('shell',f'cd {dest} && sha256sum -c verify.sha256')
 if out.count(': OK')!=len(manifest):raise ValueError("Could not verify every file on tablet.")
def main():
 if not ADB.is_file():sys.exit("Android SDK platform-tools missing.")
 print("USB tablet",adb("shell","getprop","ro.product.model"))
 pkg="com.mohamedebada.littlegrove"
 if not adb("shell","pm","path",pkg,check=False).startswith("package:"):
  sys.exit("Install and open the public Little Grove 2.4 APK first.")
 CACHE.mkdir(parents=True,exist_ok=True)
 print("Checking all 114 chapters and 6,236 verses…",flush=True)
 files=texts()
 print("Preparing Al-Husary archive (about 2 GB). Keep the Mac online.",flush=True)
 with archive() as z:
  if adb('shell','pm','path',pkg).startswith('package:') is False:sys.exit("Reconnect the original tablet.")
  free=int(adb('shell','df','-k','/data').splitlines()[-1].split()[3])*1024
  if free<sum(e.file_size for e in z.infolist())+250000000:sys.exit("Free more storage on tablet and rerun.")
  transfer(pkg,z,files)
 print("All 114 surahs verified. Close and reopen Read together.")
 print("Ready. Open Explore → Daily duas → Read together → Surahs.")
if __name__=="__main__":
 try:main()
 except (OSError,ValueError,sp.CalledProcessError,zipfile.BadZipFile) as err:sys.exit(str(err)+"\nReconnect the tablet and retry setup.")
