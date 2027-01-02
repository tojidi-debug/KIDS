# 올린 영상과 같은 편집을 Gemini 원본에서 24fps, 1440x2560, 높은 화질로 다시 만든다. 소리는 올린 영상 것을 그대로 쓴다.
import sys,subprocess as sp,os,re
sys.path.insert(0,'/home/claude/recipe'); os.chdir('/home/claude/recipe')
K='/home/claude/tojidi-debug/kids/media/cook/';W,H,F=1440,2560,24
E={'1 떡국':('ep1_tteokguk_v2',['clips/A2.mp4','clips/B.mp4','clips/C2.mp4'],'떡국 레시피 한 장.png',0),
'2 바지락 수제비':('ep2_sujebi',['ep2/A.mp4','ep2/B.mp4'],'수제비 레시피 한 장.png',0),
'3 군고구마':('ep3_goguma',['ep3/A.mp4','ep3/B.mp4','ep3/C.mp4'],'군고구마 레시피 한 장.png',0),
'4 시금치 된장국':('ep4_spinach',['keepA.mp4','new/v3.mp4','keepC.mp4'],None,1),
'5 손만두 만둣국':('ep5_mandu',['new/v1d.mp4','new/v7.mp4'],None,1),
'6 연날리기와 호떡':('kite-hotteok-6',['ep6/tA.mp4','ep6/tB.mp4','ep6/tC.mp4'],None,1),
'7 방앗간 가래떡':('garaetteok-7',['ep7/tB.mp4','ep7/tA.mp4','ep7/tC.mp4'],None,1)}
def dur(p,s='v:0'): return float(sp.check_output(['ffprobe','-v','error','-select_streams',s,'-show_entries','stream=duration','-of','csv=p=0',p]).split()[0])
def cuts(p):
    o=sp.run(['ffmpeg','-i',p,'-vf',"select='gt(scene,0.25)',showinfo",'-f','null','-'],capture_output=True,text=True).stderr
    return [float(x) for x in re.findall(r'pts_time:([\d.]+)',o) if float(x)>.5]
def make(n,stamp=None):
    v,cl,card,st=E[n]; pub=K+v+'.mp4'; T=dur(pub); D=f'/home/claude/hq/{v}';os.makedirs(D,exist_ok=True); inp=[];fc='';t=0
    for i,p in enumerate(cl):
        inp+=['-i',p];pre=''
        if p=='clips/C2.mp4':
            c=[0]+cuts(p)+[99]; 
            # 2번째 0.87, 3번째 0.82(아래쪽 .6) 장면의 종이 테두리 자르기
            pre=f"split=3[a][b][c];[b]crop=iw*.87:ih*.87:iw*.065:ih*.065,scale=720:1280:flags=lanczos[b2];[c]crop=iw*.82:ih*.82:iw*.09:ih*.108,scale=720:1280:flags=lanczos[c2];[a][b2]overlay=enable='between(t,{c[1]-.01},{c[2]-.02})'[x];[x][c2]overlay=enable='between(t,{c[2]-.01},{c[3]-.02})',"
        fc+=f"[{i}:v]{pre}scale={W}:{H}:flags=lanczos+accurate_rnd,unsharp=5:5:0.55,setsar=1,fps={F},setpts=PTS-STARTPTS[v{i}];"; t+=dur(p)
    fc+=''.join(f'[v{i}]' for i in range(len(cl)))+f'concat=n={len(cl)}:v=1[cv];'; k=len(cl); R=T-t; cur='cv'
    if st:
        import pawstamp as PS
        for i,o in enumerate(PS.overlay(W,H,F,LIGHT.get(n,True))): o.save(f'{D}/p{i:03d}.png',compress_level=1)
        inp+=['-itsoffset',f'{t-PS.LEN:.4f}','-framerate',str(F),'-i',f'{D}/p%03d.png']; fc+=f'[cv][{k}:v]overlay=eof_action=repeat[cs];';cur='cs';k+=1
    fc+=f"[{cur}]drawtext=fontfile=/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc:text=AI 영상 · Gemini:x=48:y=58:fontsize=32:fontcolor=white@0.85:borderw=3:bordercolor=black@0.35,format=yuv420p[m];"
    if card: inp+=['-loop','1','-framerate',str(F),'-t',f'{R:.3f}','-i',card]; fc+=f'[{k}:v]'
    else: inp+=['-i',pub]; fc+=f'[{k}:v]trim={t+.01:.3f},setpts=PTS-STARTPTS,'
    fc+=f"scale={W}:{H}:flags=lanczos,setsar=1,fps={F},format=yuv420p[r];[m][r]concat=n=2:v=1,scale=out_color_matrix=bt709:out_range=tv,setparams=colorspace=bt709:color_primaries=bt709:color_trc=bt709[o]"; inp+=['-i',pub]
    out=f'/home/claude/hq/소담이네 {n} 선명판.mp4'
    sp.run(['ffmpeg','-v','error','-y',*inp,'-filter_complex',fc,'-map','[o]','-map',f'{k+1}:a','-c:v','libx264','-crf','16','-preset','veryfast','-profile:v','high','-g','48','-c:a','copy','-t',f'{T:.3f}','-movflags','+faststart',out],check=True)
    print(out,round(t,2),round(R,2),os.path.getsize(out)//10**6,'MB',flush=True)
LIGHT={}
if __name__=='__main__':
    for n in (sys.argv[1:] or E): make(n)
