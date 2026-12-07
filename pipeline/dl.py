import sys,os,subprocess
# usage: dl.py < lines "name idx session gen sig"
B="https://elevenlabsusercontent.com/database/workspace/198a845f5b5346338c3cd2af57900af7/content_generation/%s/%s/content.mp3?Expires=1796086800&KeyName=assets-cdn-key-1&Signature=%s"
for l in sys.stdin:
    p=l.split()
    if len(p)!=5: continue
    n,i,s,g,sig=p; d=f'v_{n}'; os.makedirs(d,exist_ok=True)
    r=subprocess.run(['curl','-sS','-f','-o',f'{d}/{int(i):02d}.mp3',B%(s,g,sig)])
    print(n,i,r.returncode)
