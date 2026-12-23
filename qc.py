#!/usr/bin/env python3
"""Periksa bukti, rencana dan media lokal. Tidak mengunggah atau mengubah sumber."""
import argparse, hashlib, json, math, re, shutil, subprocess, sys, tempfile
from pathlib import Path
from fractions import Fraction
from datetime import datetime, timezone

EDISI = 'publik'
VERSI = '1.0.0'
# Profil Animasein tetap ketat: tiga episode, minimal 60 detik, dan VO.
PRIVAT = True
ATURAN = 'e6f970056813c26d032c7d4745fd7abc9e461831f126d3c933fcff31fd9afef7'
MASTER = ('skills/animasein/assets/watermark-animasein.png', '6713e9ad553911beff45dd1cf5db7a87906d6ce358a0999c220d705985404037')
TEMPLATE = {'edisi': 'publik', 'aturan': '1.0.0', 'judul': '', 'versi': '', 'pemeriksa': '', 'episode': 1, 'jumlah': 3, 'min_detik': 60, 'suara': 'vo', 'cek': {'A1': 'belum', 'A2': 'belum', 'A3': 'belum', 'A4': 'belum', 'B1': 'belum', 'B2': 'belum', 'B3': 'belum', 'B4': 'belum', 'C1': 'belum', 'C2': 'belum', 'C3': 'belum', 'C4': 'belum', 'D1': 'belum', 'D2': 'belum', 'D3': 'belum', 'D4': 'belum', 'E1': 'belum', 'E2': 'belum', 'E3': 'belum', 'E4': 'belum', 'F1': 'belum', 'F2': 'belum', 'F3': 'belum', 'F4': 'belum'}, 'bukti': {'A': '', 'B': '', 'C': '', 'D': '', 'E': '', 'F': ''}, 'kode_audit': '', 'catatan': ''}
ROOT = Path(__file__).resolve().parent
TAHAP = ["Hook", "Masalah", "Eskalasi", "Klimaks", "Punchline"]

def wajib(condition, detail):
    if not condition:
        raise ValueError(detail)

def load(path):
    def unique(pairs):
        obj={}
        for k,v in pairs:
            wajib(k not in obj, "Kunci JSON ganda "+k)
            obj[k]=v
        return obj
    return json.loads(path.read_text(encoding="utf-8-sig"),object_pairs_hook=unique)

def tulis(path,data):
    with path.open("x",encoding="utf-8") as f:
        json.dump(data,f,ensure_ascii=False,indent=2)
        f.write("\n")

def sha(p):
    h=hashlib.sha256()
    with p.open('rb') as f:
        for piece in iter(lambda:f.read(1048576),b""):
            h.update(piece)
    return h.hexdigest()

def sidik(d):
    return hashlib.sha256(json.dumps(d,ensure_ascii=False,sort_keys=True).encode()).hexdigest()

def bermakna(s,n=1):
    return (isinstance(s,str) and len(s.strip())>=n and any(c.isalnum() for c in s)
            and s.strip().lower() not in ('ya','ok','n/a','na','tes','tbd','todo','belum','contoh','lulus','isi di sini','kosong'))

def run(*args):
    p=subprocess.run([str(x) for x in args],capture_output=True,text=True,errors="replace",timeout=900)
    wajib(p.returncode==0,p.stderr[-900:] or "Alat berhenti")
    return p

def source(kerja,name):
    p=kerja/name
    wajib(p.is_file() and not p.is_symlink() and p.stat().st_size>0,"Berkas kosong atau belum ada di folder episode • "+name)
    return p

def forms(kerja,akhir=False):
    b=load(source(kerja,"bukti.json"))
    wajib(set(b)==set(TEMPLATE) and b['edisi']==EDISI and b['aturan']==VERSI, "Gunakan templat bukti edisi dan versi yang sama")
    for key in ("judul","versi","pemeriksa"):
        wajib(bermakna(b[key]),"Lengkapi "+key)
    i,k=b['episode'],b['jumlah']
    wajib(type(k)==type(i)==int and 1<=i<=k<=999, "Nomor atau jumlah episode keliru")
    m=b['min_detik']
    wajib(type(m)==int and 1<=m<=86400 and b['suara'] in ("vo","efek","bisu"), "Periksa minimum detik atau mode suara")
    if PRIVAT:
        wajib((k,m,b['suara'])==(3,60,'vo'),"Profil pribadi wajib tiga episode, minimal 60 detik dan VO")
    for key in ("cek","bukti"):
        wajib(set(b[key])==set(TEMPLATE[key]),"Daftar "+key+" berubah atau tidak lengkap")
    grup="ABCDEF" if akhir else "ABC"
    kurang=[x for x,v in b["cek"].items() if x[0] in grup and v!="lulus"]
    wajib(not kurang,"Tinjau ulang "+", ".join(sorted(kurang)))
    notes=[b['bukti'][g] for g in grup]
    for g,t in zip(grup,notes):
        wajib(bermakna(t,12) and len(t.split())>=2,"Rincikan bukti kelompok "+g)
    wajib(len({t.strip().casefold() for t in notes})==len(notes),"Beri bukti yang spesifik untuk tiap kelompok")
    return b

def plan(kerja,b):
    p=load(source(kerja,"rencana.json"))
    if not PRIVAT and isinstance(p,dict):
        p=p['episodes']
    wajib(type(p)==list and len(p)==b['jumlah'],"Jumlah episode pada rencana tidak sesuai")
    ids=set()
    for index,e in enumerate(p,1):
        ep="E"+str(index)
        wajib(type(e['fps'])==int and e['fps']==30 and type(e['frames'])==int and e['frames']>=30*b['min_detik'],ep+" • Periksa 30 fps dan durasi minimum")
        wajib(isinstance(e['shots'],list) and e['shots'], ep+" • Shot kosong")
        cursor,stages=0,[]
        for n,s in enumerate(e['shots'],1):
            loc=f"{ep} shot {n}"
            wajib(type(s)==dict,loc+" • Gunakan objek berisi ID, tahap dan keadaan")
            for col in ("id","tahap","aksi","masuk","keluar","penutur","id_dialog"):
                wajib(bermakna(s.get(col)),loc+" • Isi "+col+" atau gunakan 'hening' / 'tanpa dialog' bila tepat")
            if index==b["episode"]:
                for col in ("kamera","properti","cahaya","tatapan","sumbu","tangan","suara"):
                    wajib(bermakna(s.get(col)),loc+" • Isi "+col+" sesuai adegan")
                agreed="terukur" if b["suara"]=="vo" else "terkunci"
                wajib(s.get("timing")==agreed,loc+" • Timing harus "+agreed)
            wajib(s["id"] not in ids,loc+" • ID ganda")
            ids.add(s["id"])
            x,y=s['start'],s['end']
            wajib(type(x)==type(y)==int and x==cursor and y>x,loc+f" • Batas frame salah, harus mulai {cursor}")
            cursor=y
            if not stages or s['tahap']!=stages[-1]:
                stages.append(s['tahap'])
        wajib(cursor==e['frames'],ep+" • Durasi rencana tidak tertutup")
        wajib(stages==TAHAP or (not PRIVAT and stages==TAHAP[:-1]+["Penyelesaian"]),ep+" • Lima tahap hilang atau berubah urutan")
    return p[b["episode"]-1]

def pre(kerja,harus_ada=True):
    b=forms(kerja)
    e=plan(kerja,b)
    snapshot={k:v for k,v in b.items() if k not in ('bukti','cek','kode_audit','catatan')}
    snapshot['bukti']={k:b['bukti'][k] for k in "ABC"}
    snapshot['rencana']=sha(source(kerja,"rencana.json"))
    snapshot['aturan_sha256']=ATURAN
    snapshot['alat']=sha(Path(__file__))
    if b['suara']=='vo':
        records=[x for x in kerja.iterdir() if x.stem=="vo" and x.suffix.lower() in ('.wav','.m4a','.aac','.flac','.mp3','.ogg','.opus')]
        wajib(len(records)==1,"Sediakan satu berkas VO acuan bernama vo.wav, vo.mp3 atau format audio yang didukung")
        p=source(kerja,records[0].name)
        snapshot['vo']=sha(p)
        sound=run('ffmpeg','-nostdin','-hide_banner','-nostats','-xerror','-i',p,'-map','0:a:0','-af','volumedetect','-f','null','-').stderr
        level=re.search(r'max_volume:\s*(-?[\d.]+) dB',sound)
        wajib(level and float(level[1])>-91,"VO belum bisa dibaca atau sepenuhnya hening")
    if harus_ada:
        wajib(load(source(kerja,'pra.json'))==snapshot, "Sumber atau bukti pra berubah. Ulangi dari pra di folder versi baru")
    return b,e,snapshot

def srt(p,seconds):
    blocks=re.split(r'\n[ \t]*\n',p.read_text(encoding='utf-8-sig').strip())
    last=0
    def stamp(x):
        h,m,s,ms=map(int,re.split(r'[:,]',x))
        wajib(m<60 and s<60,"Format menit atau detik SRT salah")
        return ((h*60+m)*60+s)*1000+ms
    for i,block in enumerate(blocks,1):
        r=block.splitlines()
        msg=f"Cue SRT {i} • Periksa nomor, rentang dan satu baris teks"
        wajib(len(r)==3 and r[0].strip()==str(i) and bermakna(r[2]) and not re.search(r'<br|\\[Nn]',r[2],re.I),msg)
        match=re.fullmatch(r'(\d{2}:\d{2}:\d{2},\d{3}) --> (\d{2}:\d{2}:\d{2},\d{3})',r[1].strip())
        wajib(match,msg)
        x,y=map(stamp,match.groups())
        wajib(last<=x<y<=round(seconds*1000),msg)
        last=y

def assets(kerja,b,e):
    items={"kandidat.mp4":sha(source(kerja,"kandidat.mp4"))}
    if b["suara"]=="vo" or (kerja/"teks.srt").exists():
        p=source(kerja,"teks.srt")
        srt(p,e['frames']/30)
        items[p.name]=sha(p)
    return items

def metadata(video,e,mode):
    info=json.loads(run('ffprobe','-v','error','-show_streams','-show_format','-of','json',video).stdout)
    wajib("mp4" in info['format']['format_name'].split(',') and info['format'].get("tags",{}).get("major_brand","").strip()!='qt',"Perlu MP4")
    v=[x for x in info['streams'] if x['codec_type']=='video']
    a=[x for x in info['streams'] if x['codec_type']=='audio']
    wajib(len(v)==1 and len(a)==int(mode!='bisu'),"Periksa jumlah jalur video dan audio")
    v=v[0]
    wajib((v['width'],v['height'],v['codec_name'])==(1080,1920,"h264"), "Wajib H.264 1080 × 1920")
    wajib(all(abs(float(z.get("rotation",0)))%360==0 for z in v.get('side_data_list',[])),"Orientasi video tidak sesuai")
    wajib(Fraction(v["avg_frame_rate"])==Fraction(v["r_frame_rate"])==30 and int(v['nb_frames'])==e['frames'],"Periksa fps dan jumlah frame")
    dur=float(v["duration"])
    wajib(math.isfinite(dur) and abs(dur-e['frames']/30)<0.001,"Durasi video berbeda dari rencana")
    if a:
        a=a[0]
        wajib(a['codec_name']=='aac' and int(a['sample_rate'])==48000,"Wajib AAC 48 kHz")
        wajib(abs(float(a['duration'])-dur)<=0.080001 and abs(float(a.get('start_time',0))-float(v.get('start_time',0)))<=0.080001,"Selisih audio dan gambar melampaui 0,08 detik")
    return {"detik":dur,"frame":int(v["nb_frames"]),"profil":"H.264 1080x1920 30 fps","audio":"AAC 48 kHz" if a else "bisu"}

def measure(video,dest,e,mode):
    base=['ffmpeg','-hide_banner','-nostdin','-nostats','-xerror','-i',video]
    args=['-map','0:v:0','-vf','scale=240:426,blackdetect=d=0.03:pix_th=0.05,freezedetect=n=-55dB:d=2']
    if mode!='bisu':
        args+=['-map','0:a:0','-af','ebur128=peak=true:framelog=verbose,volumedetect']
    log=run(*base,*args,'-f','null','-').stderr
    if mode!='bisu':
        level=re.search(r'max_volume:\s*(-?[\d.]+) dB',log)
        wajib(level and float(level[1])>-91,"Jalur audio sepenuhnya hening atau tidak terukur")
    lines=[l.strip() for l in log.splitlines() if any(x in l for x in ('black_start','freeze_','I:','Peak:','max_volume:'))]
    (dest/'temuan.txt').write_text("Tinjau jeda hitam, gambar beku dan level dengan memutar video.\n"+"\n".join(lines)+"\n",encoding="utf-8")
    n=e["frames"]
    checks={0,90,450,1049,1050,n//2,n-1}
    for s in e["shots"][1:]:
        checks.update(s["start"]+i for i in (-2,-1,0,1))
    checks=sorted(i for i in checks if 0<=i<n)
    # Nomor pada berkas adalah indeks frame mulai nol.
    select="+".join("eq(n\\,"+str(i)+")" for i in checks)
    run(*base,'-map','0:v:0','-vf','select='+select+',scale=540:960','-fps_mode','vfr','-q:v','2','-start_number','0',dest/'pilih-%06d.jpg',
        '-map','0:v:0','-vf',r'select=not(mod(n\,30)),scale=180:320,tile=5x4','-fps_mode','vfr','-q:v','3',dest/'detik-%03d.jpg')
    for j,i in enumerate(checks):
        (dest/f'pilih-{j:06d}.jpg').rename(dest/f'frame-{i:06d}.jpg')
    wajib(len(list(dest.glob('detik-*.jpg')))==math.ceil(n/600),"Lembar kontak belum lengkap")


def snapshot(folder):
    return {p.name:sha(p) for p in sorted(folder.iterdir()) if p.is_file() and p.name!="hasil.json"}

def audit(kerja,b,e,approved):
    out=kerja/'audit'
    wajib(not out.exists(),"Audit sudah ada. Gunakan folder baru untuk perubahan sumber")
    files=assets(kerja,b,e)
    video=kerja/'kandidat.mp4'
    result=metadata(video,e,b["suara"])
    with tempfile.TemporaryDirectory(dir=kerja) as tmp:
        dest=Path(tmp)/'audit'
        dest.mkdir()
        measure(video,dest,e,b['suara'])
        wajib(files==assets(kerja,b,e),"Kandidat berubah saat audit")
        data=dict(pra=sidik(approved),berkas=files,media=result,hasil_ukur=snapshot(dest))
        code=sidik(data)[:12].upper()
        tulis(dest/'hasil.json',dict(data,kode=code))
        dest.rename(out)
    print("LOLOS TEKNIS • Tinjau kandidat, frame dan temuan. Kode audit",code)

def check(kerja,b,e,approved):
    verified=load(source(kerja,'audit/hasil.json'))
    actual=assets(kerja,b,e)
    wajib(verified['pra']==sidik(approved) and verified['berkas']==actual,"Kandidat, SRT atau sumber berubah. Perlu audit dan tinjauan baru")
    wajib(snapshot(kerja/'audit')==verified['hasil_ukur'] and 'temuan.txt' in verified['hasil_ukur'],"Bukti audit hilang atau berubah")
    code=verified.pop('kode')
    wajib(code==sidik(verified)[:12].upper()==b['kode_audit'].strip().upper(),"Kode audit tidak sesuai")
    wajib(metadata(kerja/'kandidat.mp4',e,b["suara"])==verified["media"],"Metadata berubah")
    return verified

def final(kerja):
    b,e,approved=pre(kerja)
    b=forms(kerja,True)
    out=kerja/'FINAL'
    wajib(not out.exists(),"FINAL sudah ada. Simpan versi baru secara terpisah")
    verified=check(kerja,b,e,approved)
    with tempfile.TemporaryDirectory(dir=kerja) as tmp:
        dest=Path(tmp)/'final'
        dest.mkdir()
        for name,digest in verified["berkas"].items():
            file=dest/("E"+str(b["episode"])+Path(name).suffix)
            shutil.copyfile(kerja/name,file)
            wajib(sha(file)==digest,"Salinan tidak identik")
        tulis(dest/'bukti.json',b)
        tulis(dest/'laporan.json',dict(waktu_utc=datetime.now(timezone.utc).isoformat(),status='LULUS EPISODE',publikasi=False,pra=approved,audit=verified))
        dest.rename(out)
    print("LULUS EPISODE",b['episode'],"•",out,"• Izin publikasi terpisah")

def series(kerja,others):
    rows=[]
    for i,base in enumerate([kerja]+others,1):
        b,e,approved=pre(base)
        b=forms(base,True)
        v=check(base,b,e,approved)
        out=base/"FINAL"
        wajib(i==b["episode"] and b==load(out/'bukti.json') and v==load(out/'laporan.json')['audit'],"Hasil akhir berubah atau urutan folder salah")
        for f,h in v['berkas'].items():
            wajib(sha(source(out,'E'+str(i)+Path(f).suffix))==h,"Berkas FINAL berubah")
        rows.append((b["judul"],b["jumlah"],approved["rencana"],v['berkas']['kandidat.mp4'][:12]))
    wajib(len(rows)>1 and len(rows)==rows[0][1] and len({r[:3] for r in rows})==1,"Seri belum lengkap atau beda judul dan rencana")
    wajib(len({r[-1] for r in rows})==len(rows),"Kandidat episode terduplikasi")
    mapping={f"E{i}-E{i+1}":dict(kiri=rows[i-1][3],kanan=rows[i][3],hasil="belum",bukti="") for i in range(1,len(rows))}
    joined=kerja/'sambungan.json'
    if not joined.exists():
        tulis(joined,mapping)
        raise ValueError("Putar kedua sisi setiap sambungan. Lengkapi sambungan.json di folder pertama dan ulangi perintah seri")
    obj=load(joined)
    wajib(set(mapping)==set(obj),"Daftar batas episode berubah")
    for k,t in mapping.items():
        z=obj[k]
        wajib(z['kiri']==t['kiri'] and z['kanan']==t['kanan'] and z['hasil']=='lulus' and bermakna(z['bukti'],12),"Periksa ulang sambungan "+k)
    print("LULUS SERI •",rows[0][0],"• Tidak ada publikasi otomatis")

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('aksi',choices=['baru','pra','audit','final','seri','integritas'])
    parser.add_argument('direktori',nargs='*',type=Path)
    a=parser.parse_args()
    wajib(sha(ROOT/'ATURAN_QC.md')==ATURAN,"Aturan tidak cocok. Pulihkan dari cadangan asli")
    if MASTER:
        wajib(sha(source(ROOT,MASTER[0]))==MASTER[1], 'Master watermark berubah. Pulihkan cadangan asli')
    if a.aksi=='integritas':
        for line in (ROOT/'SHA256SUMS.txt').read_text(encoding='utf-8').splitlines():
            val,filename=line.split('  ',1)
            wajib(sha(ROOT/filename)==val,"Pulihkan "+filename)
        print("Berkas cadangan cocok dengan daftar SHA-256")
        return
    wajib(len(a.direktori)>=1 and (a.aksi=='seri' or len(a.direktori)==1),"Gunakan satu folder per episode")
    kerja=a.direktori[0].resolve()
    if a.aksi=='baru':
        kerja.mkdir(parents=True,exist_ok=False)
        tulis(kerja/'bukti.json',TEMPLATE)
        shutil.copyfile(ROOT/'rencana-kosong.json',kerja/'rencana.json')
        print("DRAF • Isi bukti dan rencana, lalu sediakan bahan di",kerja)
    elif a.aksi=='pra':
        b,e,approved=pre(kerja,False)
        if (kerja/'pra.json').exists():
            wajib(load(kerja/'pra.json')==approved,"Sumber berubah. Pakai folder baru")
        else:
            tulis(kerja/'pra.json',approved)
        print("SIAP RENDER • E"+str(b["episode"]))
    elif a.aksi=='audit':
        audit(kerja,*pre(kerja))
    elif a.aksi=='final':
        final(kerja)
    else:
        series(kerja,[p.resolve() for p in a.direktori[1:]])

if __name__=='__main__':
    try:
        main()
    except (ValueError,TypeError,KeyError,IndexError,AttributeError,ArithmeticError,OSError,subprocess.SubprocessError) as exc:
        sys.exit("TERTAHAN • "+str(exc))

