import subprocess,sys,numpy as np
f=sys.argv[1]
raw=subprocess.run(['ffmpeg','-loglevel','error','-i',f,'-vf','fps=30,scale=90:160','-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True).stdout
a=np.frombuffer(raw,np.uint8).reshape(-1,160,90,3)
bad=[i for i,fr in enumerate(a) if fr.mean()>150]
print(f,len(a),'frames; bright/checker frames at',[round(i/30,2) for i in bad])
