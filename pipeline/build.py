import json, subprocess, sys, os, numpy as np, wave
n=sys.argv[1]; d=f'v_{n}'; spec=json.load(open(f'spec_{n}.json'))
t=0; cards=[]
for i,(nar,_) in enumerate(spec['cards']):
    a=float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f'{d}/{i:02d}.wav']))
    du=round(max(4.0,a+0.45),1); cards.append(dict(nar=nar,audio=a,start=round(t,1),dur=du)); t+=du
tl=dict(name=n,cards=cards,dur=round(t,1)); json.dump(tl,open(f'{d}/tl_voice.json','w'),ensure_ascii=False,indent=1)
W=f'/home/claude/d08/w_{n}'
env=dict(os.environ,HDQ_WORK=W,TL_OVERRIDE=f'/home/claude/d08/{d}/tl_voice.json')
subprocess.run(['python3','/home/claude/hdq-videos/motor/run.py',f'spec_{n}.json'],env=env,check=True)
SR=44100; N=int(SR*tl['dur'])
def rd(p):
    w=wave.open(p); return np.frombuffer(w.readframes(w.getnframes()),np.int16).reshape(-1,w.getnchannels()).astype(np.float32)/32768
bg=rd(f'{W}/audio_{n}.wav')[:N]; bg=np.pad(bg,((0,max(0,N-len(bg))),(0,0)))
V=np.zeros((N,2),np.float32)
for i,c in enumerate(cards):
    a=rd(f'{d}/{i:02d}.wav'); s=int((c['start']+(0.0 if i==0 else 0.2))*SR); e=min(N,s+len(a)); V[s:e]+=a[:e-s]
envl=np.convolve((np.abs(V[:,0])>0.02).astype(np.float32),np.ones(int(0.3*SR))/(0.3*SR),'same')
duck=1-0.45*np.clip(envl*3,0,1); mix=V+bg*duck[:,None]*0.8; mix/=max(1,np.max(np.abs(mix))/0.97)
w=wave.open(f'{d}/mix.wav','wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((mix*32767).astype(np.int16).tobytes()); w.close()
subprocess.run(['ffmpeg','-y','-loglevel','error','-i',f'{W}/{n}_video.mp4','-i',f'{d}/mix.wav','-map','0:v','-map','1:a','-c:v','copy','-c:a','aac','-b:a','192k','-shortest','-movflags','+faststart',f'final_{n}.mp4'],check=True)
print('OK',n,tl['dur'])
