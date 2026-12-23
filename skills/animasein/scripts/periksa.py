"""Check Animasein shot coverage and exported media. Does not edit files."""
import argparse,json,subprocess,sys
from fractions import Fraction
from pathlib import Path

def run(*cmd):
    result=subprocess.run(cmd,capture_output=True,text=True)
    if result.returncode:
        raise ValueError(result.stderr[-400:])
    return result

def checkplan(plan):
    assert len(plan)==3, "Satu cerita harus terdiri dari 3 bagian"
    for num,part in enumerate(plan,1):
        assert part['fps']>0 and part['frames']>0
        assert part["frames"] >= 60*part["fps"], f"Bagian {num} kurang dari satu menit"
        tahap=[x.get('tahap') if isinstance(x,dict) else None for x in part['shots']]
        if any(t is not None for t in tahap):
            urutan=[t for i,t in enumerate(tahap) if i==0 or t!=tahap[i-1]]
            assert urutan==['Hook','Masalah','Eskalasi','Klimaks','Punchline'], f"Bagian {num} tahap hilang atau urutannya keliru: {urutan}"
        prev=0
        for i,shot in enumerate(part['shots'],1):
            a,b=(shot['start'],shot['end']) if isinstance(shot,dict) else shot
            assert type(a)==type(b)==int and a==prev and b>a,f"Bagian {num} shot {i} terputus, tumpang tindih, atau salah satuan"
            prev=b
        assert prev==part['frames'],f"Bagian {num} belum menutup durasi"
        print(num, len(part['shots']),"shot,",prev,"frame,",round(prev/part['fps'],3),"detik")

def inspect(path,part,deep):
    src=str(Path(path).resolve(strict=True))
    data=json.loads(run('ffprobe','-v','error','-show_streams','-show_format','-of','json',src).stdout)
    videos=[v for v in data['streams'] if v['codec_type']=='video']
    sounds=[v for v in data['streams'] if v['codec_type']=='audio']
    assert len(videos)==1,"Perlu tepat satu aliran video"
    v=videos[0]
    fps=Fraction(v['avg_frame_rate'])
    assert float(v["duration"])>=60, "Durasi kurang dari satu menit"
    print(Path(src).name, v['codec_name'],v['width'],v['height'],fps,v.get('nb_frames'),"frame, audio",len(sounds))
    assert (v['width'],v['height'],v['codec_name'],fps)==(1080,1920,'h264',30),"Periksa ukuran, codec atau fps"
    if part:
        assert fps==part['fps'] and int(v['nb_frames'])==part['frames'],"Jumlah frame tidak sesuai rencana"
    if sounds:
        assert sounds[0]['codec_name']=='aac' and int(sounds[0]['sample_rate'])==48000,"Periksa AAC 48 kHz"
    if sounds and 'duration' in sounds[0] and 'duration' in v:
        assert abs(float(sounds[0]['duration'])-float(v['duration']))<=0.08,"Periksa durasi audio"
    if not sounds: print('Tinjau: video tanpa jalur audio')
    if deep:
        args=['ffmpeg','-nostdin','-hide_banner','-nostats','-xerror','-i',src,'-vf','scale=270:480,blackdetect=d=0.03:pix_th=0.05,freezedetect=n=-55dB:d=2']
        if sounds: args+=['-af','ebur128=peak=true:framelog=verbose']
        res=run(*args,'-f','null','-')
        for line in res.stderr.splitlines():
            if any(x in line for x in ['black_start','freeze_','I:','Peak:']): print(line.strip())

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--plan',type=Path)
    p.add_argument('--deep',action='store_true')
    p.add_argument('files',nargs='*')
    p.add_argument('--episode',type=int,choices=[1,2,3])
    p.add_argument('--cuts',type=Path)
    a=p.parse_args()
    if a.episode and (not a.plan or len(a.files)!=1):p.error("--episode perlu rencana dan satu video")
    if a.cuts and not (a.plan and a.files):p.error("--cuts perlu rencana dan video")
    if not (a.plan or a.files):p.error("Berikan --plan atau tiga video")
    plans=[None]*3
    if a.plan:
        plans=json.loads(a.plan.read_text(encoding='utf-8'))
        checkplan(plans)
    if a.files:
        if a.episode: plans=[plans[a.episode-1]]
        elif len(a.files)>3 or (a.plan and len(a.files)!=3):p.error("Periksa 1–3 video, atau tiga video bersama rencana")
        for f,part in zip(a.files,plans): inspect(f,part,a.deep)
        if a.cuts:
            a.cuts.mkdir(parents=True,exist_ok=False)
            for ep,(f,part) in enumerate(zip(a.files,plans),a.episode or 1):
                for shot in part['shots'][1:]:
                    n=shot['start'] if isinstance(shot,dict) else shot[0]
                    out=a.cuts/f'E{ep}-frame-{n}.jpg'
                    frames=[max(0,min(part['frames']-1,n+i)) for i in (-2,-1,0,1)]
                    args=['ffmpeg','-v','error','-nostdin']
                    for frame in frames:
                        args+=['-ss',f'{frame/30:.8f}','-i',str(Path(f).resolve())]
                    graph=''.join(f'[{i}:v]scale=270:480[v{i}];' for i in range(4))
                    run(*args,'-filter_complex',graph+'[v0][v1][v2][v3]hstack=inputs=4','-frames:v','1',str(out))
                    if not out.is_file(): raise ValueError(f"Gagal mengambil {out}")
                    print(out,frames)
if __name__=="__main__":
    try:main()
    except (AssertionError,OSError,ValueError,KeyError,TypeError) as exc:
        sys.exit('Gagal: '+str(exc))
