import subprocess, os, sys
K4='4k' in sys.argv
W,H,FPS=(2160,3840,30) if K4 else (1080,1920,30)
TXT='txt4k/' if K4 else 'txt/'
OUTF='retrospectiva_4k.mp4' if K4 else 'preview_draft.mp4'
ENC=['-c:v','libx264','-preset','veryfast','-crf','18','-pix_fmt','yuv420p','-r',str(FPS),'-an']
segs=[]
def run(args):
    r=subprocess.run(['ffmpeg','-v','error','-y']+args)
    if r.returncode: sys.exit('ffmpeg falhou: '+' '.join(args))
def vsrc(src,ss,dur,zoom=False):
    """filtro de entrada: celular preenche; PC centralizado sobre fundo borrado"""
    if 'cel' in src:
        f=f"scale={W}:-2,crop={W}:{H}:0:0"
    else:
        f=(f"split[a][b];[a]crop=1215:2160:1312:0,scale={W}:{H},gblur=sigma=40,eq=brightness=-0.3[bgv];"
           f"[b]crop=2400:2160:720:0,scale={W}:-2[fg];[bgv][fg]overlay=0:(H-h)/2-80")
    if zoom: f+=f",scale={int(W*1.08)}:{int(H*1.08)},zoompan=z='min(zoom+0.0009,1.06)':d=1:x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':s={W}x{H}:fps={FPS}"
    return ['-ss',str(ss),'-t',str(dur),'-i','src/'+src], f
def clip(name,src,ss,dur,txt=None,dark=0.0,zoom=False,freeze=False,glitch_in=False):
    inp,f=vsrc(src,ss,dur if not freeze else 0.1,zoom)
    chain=f"[0:v]{f}"
    if freeze: chain+=f",tpad=stop_mode=clone:stop_duration={dur}"
    if dark: chain+=f",eq=brightness={-dark}"
    if glitch_in: chain+=f",rgbashift=rh=-14:bh=14:enable='lt(t,0.18)',eq=brightness=0.35:enable='lt(t,0.06)'"
    chain+=",fps=30,format=yuv420p,setsar=1"
    args=inp[:]
    if txt:
        args+=['-loop','1','-t',str(dur),'-i',TXT+txt+'.png']
        chain+="[v0];[1:v]format=rgba,fade=in:st=0:d=0.15:alpha=1[t];[v0][t]overlay=0:'max(0,50-t*500)'"
    chain+=f",trim=duration={dur}[out]"
    run(args+['-filter_complex',chain,'-map','[out]']+ENC+[f'seg/{name}.mp4'])
    segs.append(name)
def card(name,dur,txts,bgsrc=None):
    if bgsrc:
        inp,f=vsrc(bgsrc[0],bgsrc[1],dur)
        args=inp; chain=f"[0:v]{f},gblur=sigma=28,eq=brightness=-0.32:saturation=0.8,fps=30"
    else:
        args=['-loop','1','-t',str(dur),'-i',('src/bg4k.png' if K4 else 'src/bg.png')]; chain="[0:v]fps=30,noise=alls=6:allf=t"
    chain+=",format=yuv420p,setsar=1[v0]"
    last='v0'
    for i,t in enumerate(txts):
        args+=['-loop','1','-t',str(dur),'-i',TXT+t+'.png']
        chain+=f";[{i+1}:v]format=rgba,fade=in:st={0.05+0.12*i}:d=0.18:alpha=1[t{i}];[{last}][t{i}]overlay=0:'max(0,60-(t-{0.05+0.12*i})*600)'[v{i+1}]"
        last=f'v{i+1}'
    chain+=f";[{last}]eq=brightness=0.25:enable='lt(t,0.05)'[fl];[fl]trim=duration={dur}[out]"
    run(args+['-filter_complex',chain,'-map','[out]']+ENC+[f'seg/{name}.mp4'])
    segs.append(name)
import glob
def live(name,code,dur,label,txt=None):
    parts=sorted(glob.glob(f'cortes/{code}*.mp4'))
    if not parts: return placeholder(name,dur,label)
    per=float(dur)/len(parts); tmp=[]
    for k,p in enumerate(parts):
        o=f'seg/{name}_{k}.mp4'
        f=(f"split[a][b];[a]scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},gblur=sigma=30,eq=brightness=-0.3[bgv];"
           f"[b]scale=-2:{int(H*0.5)},crop=min(iw\\,{W}):ih[fg];[bgv][fg]overlay=(W-w)/2:(H-h)/2-120,fps=30,format=yuv420p,setsar=1")
        run(['-ss','0','-t',f'{per:.2f}','-i',p,'-filter_complex',f"[0:v]{f}[out]",'-map','[out]']+ENC+[o]); tmp.append(o)
    with open(f'seg/{name}_l.txt','w') as fl:
        for o in tmp: fl.write(f"file '{os.path.basename(o)}'\n")
    run(['-f','concat','-safe','0','-i',f'seg/{name}_l.txt','-c','copy',f'seg/{name}_raw.mp4'])
    if txt:
        run(['-i',f'seg/{name}_raw.mp4','-loop','1','-t',str(dur),'-i',TXT+txt+'.png','-filter_complex',
             f"[1:v]format=rgba,fade=in:st=0:d=0.15:alpha=1[t];[0:v][t]overlay=0:'max(0,50-t*500)',trim=duration={dur}[out]",'-map','[out]']+ENC+[f'seg/{name}.mp4'])
    else: os.replace(f'seg/{name}_raw.mp4',f'seg/{name}.mp4')
    segs.append(name)
def placeholder(name,dur,label):
    run(['-f','lavfi','-i',f'color=c=0x140826:s={W}x{H}:d={dur}:r={FPS}','-vf',
         f"drawtext=fontfile=/usr/share/fonts/opentype/inter/Inter-Bold.otf:text='{label}':fontcolor=0xE8B03C:fontsize=54*(2 if K4 else 1):x=(w-tw)/2:y=(h-th)/2,format=yuv420p"]+ENC+[f'seg/{name}.mp4'])
    segs.append(name)
def black(name,dur):
    run(['-f','lavfi','-i',f'color=c=black:s={W}x{H}:d={dur}:r={FPS}','-vf','format=yuv420p']+ENC+[f'seg/{name}.mp4']); segs.append(name)

ONLY_SITE='site' in sys.argv
# ---------- GANCHO 0-4s
clip('a01_hook_old','antiga-cel-home-4k.mp4',0.5,1.8,'hook_old')
clip('a02_hook_new','hoje-cel-home-4k.mp4',0.0,2.2,None,glitch_in=True)
# ---------- CAPA 4-6s
card('a03_cover',2.0,['cover','logos_cover'])
# ---------- IMPACTO 1 presencial (lives do PC)
if not ONLY_SITE:
    live('b01_c01','c01','6.0','c01 Master 17/02 (PC)','l_c01')
    live('b02_c02','c02','2.0','c02 eLibertadores (PC)','l_c02')
    live('b03_c04','c04','2.0','c04 Master 2a ed (PC)','l_c04')
    live('b04_c05','c05','2.0','c05 FLB x XOF (PC)','l_c05')
    live('b05_c03','c03','3.0','c03 Selecao (PC)','l_c03')
    live('b06_c06','c06','2.0','c06 MDB x Furacao (PC)','l_c06')
    live('b07_c07','c07','2.0','c07 Criciuma (PC)','l_c07')
    live('b08_c08','c08','2.0','c08 Gremio x MDB (PC)','l_c08')
# ---------- IMPACTO 2 site (22s)
clip('c01_nov','antiga-cel-home-4k.mp4',1.0,2.0,'nov',dark=0.35,freeze=True)
cuts=[('antiga-cel-home-4k.mp4',2.0,'antes'),('hoje-cel-home-4k.mp4',0.2,'hoje'),
      ('antiga-pc-home-4k.mp4',1.0,'antes'),('hoje-pc-home-4k.mp4',0.6,'hoje'),
      ('antiga-cel-home-4k.mp4',5.0,'antes'),('hoje-cel-home-4k.mp4',1.2,'hoje'),
      ('antiga-pc-home-4k.mp4',4.0,'antes'),('hoje-pc-home-4k.mp4',1.4,'hoje')]
for i,(s,ss,t) in enumerate(cuts): clip(f'c02_cut{i}',s,ss,1.0,t)
black('c03_pause',0.5)
clip('c04_chegou','hoje-cel-home-4k.mp4',0.0,3.5,'chegou',zoom=True,glitch_in=True)
card('c05_telas',2.5,['n_telas'])
card('c06_upd',2.5,['n_upd'])
for i in range(1,6): card(f'c07_f{i}',0.6,[f'f{i}'])
if not ONLY_SITE:
    live('d01_c09','c09','3.0','c09 Final Maquina x MDB (PC)','l_c09')
    live('d02_sitecamp','site-','2.0','site campeonato + Baladao16 (PC)')
# ---------- IMPACTO 3 comunidade + fecho
card('e01_insc',1.8,['c_insc'],('hoje-cel-home-4k.mp4',0.3))
card('e02_camp',1.8,['c_camp'],('hoje-pc-home-4k.mp4',0.5))
card('e03_hall',1.8,['c_hall'],('hoje-cel-home-4k.mp4',1.0))
card('e04_maior',3.0,['maior'],('hoje-cel-home-4k.mp4',0.0))
card('e05_milhoes',3.0,['milhoes'])
card('e06_fecho',4.0,['fecho','logos_fecho'])
card('e07_feliz',4.0,['feliz','logos_cover'])
with open('seg/list.txt','w') as f:
    for s in segs: f.write(f"file '{s}.mp4'\n")
run(['-f','concat','-safe','0','-i','seg/list.txt','-c','copy',OUTF])
print('ok', len(segs))
