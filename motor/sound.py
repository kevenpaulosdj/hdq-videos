import numpy as np, wave, json, sys, os
WORK = os.environ.get('HDQ_WORK', 'work')
SR = 44100
def sq(f, n, duty=0.5): ph = (np.arange(n)*f/SR) % 1; return np.where(ph < duty, 1.0, -1.0)
def tri(f, n): ph = (np.arange(n)*f/SR) % 1; return 4*np.abs(ph-0.5)-1
def env(n, d): return np.exp(-np.arange(n)/SR/d)
rng = np.random.default_rng(1)
CH = {'hiphop': (90, [(55.0,[220,261.63,329.63]),(43.65,[174.61,220,261.63]),(65.41,[196,261.63,329.63]),(49.0,[196,246.94,293.66])]),
      'flu': (100, [(65.41,[261.63,329.63,392]),(55.0,[220,261.63,329.63]),(43.65,[174.61,220,261.63]),(49.0,[196,246.94,293.66])]),
      'gentileza': (96, [(65.41,[261.63,329.63,392]),(55.0,[220,261.63,329.63]),(43.65,[174.61,220,261.63]),(49.0,[196,246.94,293.66])]),
      'f1': (120, [(55.0,[220,261.63,329.63]),(43.65,[174.61,220,261.63]),(65.41,[261.63,329.63,392]),(49.0,[196,246.94,293.66])]),
      'sparta': (92, [(55.0,[220,261.63,329.63]),(43.65,[174.61,220,261.63]),(49.0,[196,246.94,293.66]),(41.2,[164.81,207.65,246.94])]),
      'camp': (84, [(55.0,[220,261.63,311.13]),(43.65,[174.61,207.65,261.63]),(49.0,[196,233.08,293.66]),(41.2,[164.81,196,233.08])]),
      'republica': (100, [(65.41,[261.63,329.63,392]),(43.65,[174.61,220,261.63]),(49.0,[196,246.94,293.66]),(65.41,[261.63,329.63,392])]),
      'xbox': (112, [(55.0,[220,261.63,329.63]),(43.65,[174.61,220,261.63]),(65.41,[196,261.63,329.63]),(49.0,[196,246.94,293.66])]),
      'flamengo': (104, [(65.41,[261.63,329.63,392]),(49.0,[196,246.94,293.66]),(55.0,[220,261.63,329.63]),(43.65,[174.61,220,261.63])]),
      'cinema': (100, [(49.0,[196,246.94,293.66]),(41.2,[164.81,196,246.94]),(43.65,[174.61,220,261.63]),(36.71,[146.83,185,220])]),
      'vacina': (96, [(55.0,[220,261.63,329.63]),(43.65,[174.61,220,261.63]),(49.0,[196,246.94,293.66]),(41.2,[164.81,207.65,246.94])]),
      'boiadeira': (104, [(49.0,[196,246.94,293.66]),(65.41,[261.63,329.63,392]),(73.42,[293.66,369.99,440]),(49.0,[196,246.94,293.66])]),
      'apagao': (100, [(55.0,[220,261.63,329.63]),(43.65,[174.61,220,261.63]),(49.0,[196,246.94,293.66]),(41.2,[164.81,207.65,246.94])]),
      'cenario': (84, [(55.0,[220,261.63,311.13]),(43.65,[174.61,207.65,261.63]),(49.0,[196,233.08,293.66]),(41.2,[164.81,196,233.08])]),
      'covid': (88, [(49.0,[196,246.94,293.66]),(55.0,[220,261.63,329.63]),(43.65,[174.61,220,261.63]),(41.2,[164.81,207.65,246.94])]),
      'blocos': (108, [(49.0,[196,246.94,293.66]),(65.41,[261.63,329.63,392]),(55.0,[220,261.63,329.63]),(73.42,[293.66,369.99,440])]),
      'steamboat': (100, [(65.41,[261.63,329.63,392]),(49.0,[196,246.94,293.66]),(65.41,[261.63,329.63,392]),(73.42,[293.66,369.99,440])]),
      'fiat': (104, [(55.0,[220,261.63,329.63]),(41.2,[164.81,207.65,246.94]),(49.0,[196,246.94,293.66]),(55.0,[220,261.63,329.63])]),
      'vice': (112, [(55.0,[220,261.63,329.63]),(43.65,[174.61,220,261.63]),(65.41,[261.63,329.63,392]),(49.0,[196,246.94,293.66])]),
      'apollo': (92, [(49.0,[196,246.94,293.66]),(41.2,[164.81,196,246.94]),(43.65,[174.61,220,261.63]),(36.71,[146.83,185,220])]),
      'pele': (108, [(65.41,[261.63,329.63,392]),(49.0,[196,246.94,293.66]),(55.0,[220,261.63,329.63]),(73.42,[293.66,369.99,440])]),
      'quilombo': (100, [(55.0,[220,261.63,329.63]),(49.0,[196,246.94,293.66]),(43.65,[174.61,220,261.63]),(49.0,[196,246.94,293.66])]),
      'win': (110, [(65.41,[261.63,329.63,392]),(55.0,[220,261.63,329.63]),(43.65,[174.61,220,261.63]),(49.0,[196,246.94,293.66])]),
      'tvday': (104, [(49.0,[196,246.94,293.66]),(65.41,[261.63,329.63,392]),(55.0,[220,261.63,329.63]),(43.65,[174.61,220,261.63])]),
      'gugu': (84, [(65.41,[261.63,329.63,392]),(55.0,[220,261.63,329.63]),(43.65,[174.61,220,261.63]),(49.0,[196,246.94,293.66])]),
      'snes': (120, [(55.0,[220,261.63,329.63]),(43.65,[174.61,220,261.63]),(65.41,[261.63,329.63,392]),(49.0,[196,246.94,293.66])]),
      'jfk': (88, [(55.0,[220,261.63,329.63]),(43.65,[174.61,220,261.63]),(49.0,[196,233.08,293.66]),(41.2,[164.81,207.65,246.94])]),
      'justica': (92, [(49.0,[196,233.08,293.66]),(43.65,[174.61,207.65,261.63]),(55.0,[220,261.63,329.63]),(41.2,[164.81,196,246.94])]),
      'scarlett': (112, [(65.41,[261.63,329.63,392]),(55.0,[220,261.63,329.63]),(43.65,[174.61,220,261.63]),(49.0,[196,246.94,293.66])]),
      'onibus': (96, [(49.0,[196,233.08,293.66]),(55.0,[220,261.63,329.63]),(43.65,[174.61,220,261.63]),(41.2,[164.81,196,246.94])]),
      'liberta': (116, [(65.41,[261.63,329.63,392]),(49.0,[196,246.94,293.66]),(55.0,[220,261.63,329.63]),(73.42,[293.66,369.99,440])]),
      'timbal': (110, [(55.0,[220,261.63,329.63]),(65.41,[261.63,329.63,392]),(49.0,[196,246.94,293.66]),(43.65,[174.61,220,261.63])]),
      'rock': (100, [(55.0,[220,261.63,329.63]),(43.65,[174.61,220,261.63]),(65.41,[261.63,329.63,392]),(49.0,[196,246.94,293.66])]),
      'hosp': (104, [(65.41,[261.63,329.63,392]),(55.0,[220,261.63,329.63]),(43.65,[174.61,220,261.63]),(49.0,[196,246.94,293.66])]),
      'fossil': (96, [(49.0,[196,246.94,293.66]),(55.0,[220,261.63,329.63]),(65.41,[261.63,329.63,392]),(43.65,[174.61,220,261.63])]),
      'acaraje': (104, [(55.0,[220,261.63,329.63]),(49.0,[196,246.94,293.66]),(43.65,[174.61,220,261.63]),(49.0,[196,246.94,293.66])]),
      'best': (112, [(65.41,[261.63,329.63,392]),(55.0,[220,261.63,329.63]),(49.0,[196,246.94,293.66]),(43.65,[174.61,220,261.63])]),
      'bfriday': (118, [(55.0,[220,277.18,329.63]),(61.74,[246.94,311.13,369.99]),(49.0,[196,246.94,293.66]),(55.0,[220,277.18,329.63])]),
      'dojo': (100, [(55.0,[220,261.63,329.63]),(41.2,[164.81,196,246.94]),(43.65,[174.61,220,261.63]),(49.0,[196,246.94,293.66])]),
      'memorial': (72, [(49.0,[196,246.94,293.66]),(43.65,[174.61,220,261.63]),(41.2,[164.81,207.65,246.94]),(49.0,[196,246.94,293.66])]),
      'vila': (112, [(65.41,[261.63,329.63,392]),(49.0,[196,246.94,293.66]),(55.0,[220,261.63,329.63]),(49.0,[196,246.94,293.66])]),
      'quantum': (96, [(55.0,[220,261.63,329.63]),(58.27,[233.08,293.66,349.23]),(43.65,[174.61,220,261.63]),(41.2,[164.81,207.65,246.94])]),
      'street': (116, [(55.0,[220,261.63,329.63]),(43.65,[174.61,220,261.63]),(65.41,[261.63,329.63,392]),(49.0,[196,246.94,293.66])]),
      'thriller': (118, [(55.0,[220,261.63,329.63]),(55.0,[220,261.63,329.63]),(49.0,[196,246.94,293.66]),(61.74,[246.94,293.66,369.99])]),
      'inventor': (108, [(49.0,[196,246.94,293.66]),(73.42,[293.66,369.99,440]),(41.2,[164.81,196,246.94]),(65.41,[261.63,329.63,392])])}
CH.update({k:CH['thriller'] for k in ['laco','montgomery','medellin','samba','imperio','disco','ozzy','cacto','cd','jayz','astro','outdoor']})
CH['laco']=CH['memorial']; CH['montgomery']=CH['onibus']; CH['medellin']=CH['quantum']; CH['samba']=CH['timbal']; CH['ozzy']=CH['rock']; CH['jayz']=CH['hiphop']; CH['astro']=CH['apollo']; CH['cd']=CH['snes']
CH['anim']=CH['thriller']; CH['esperanca']=CH['memorial']
CH['queda']=CH['memorial']
CH['porto']=CH['memorial']
CH['dakota']=CH['memorial']; CH['bossa']=CH['memorial']; CH['uniao']=CH['apollo']
CH['clarice']=CH['memorial']; CH['semaforo']=CH['apollo']; CH['nobel']=CH['apollo']; CH['cassia']=CH['rock']; CH['palhaco']=CH['timbal']; CH['mona']=CH['apollo']; CH['sinatra']=CH['memorial']; CH['taylor']=CH['apollo']; CH['forro']=CH['timbal']; CH['nota2']=CH['apollo']
CH['macaco']=CH['timbal']; CH['lunar17']=CH['apollo']; CH['iluminado']=CH['liberta']
CH['tvshow']=CH['snes']; CH['wright']=CH['apollo']; CH['inter']=CH['liberta']
CH['copa22']=CH['liberta']; CH['quebra']=CH['memorial']
def build(name, theme, bpm=None):
    tl = json.load(open(f'{WORK}/tl_{name}.json')); TOT = tl['dur']; N = int(SR*TOT)
    M = np.zeros(N); X = np.zeros(N)
    def add(buf, sig, t, g):
        i = int(t*SR); j = min(N, i+len(sig))
        if 0 <= i < N: buf[i:j] += sig[:j-i]*g
    bpm0, ch = CH.get(theme, CH['inventor']); bpm = bpm or bpm0; st = 60/bpm/4; bar = 16*st; b = 0
    while b*bar < TOT:
        t0 = b*bar; root, chord = ch[b % 4]
        n16 = int(st*SR)
        for s in range(16):
            f = chord[(s if theme != 'hiphop' else s//2) % 3] * (2 if s % 8 >= 4 else 1)
            add(M, sq(f*2 if theme == 'inventor' else f, n16, 0.25)*env(n16, 0.06), t0+s*st, 0.05)
        for s, d in ((0,3),(4,2),(8,3),(12,2),(14,2)):
            n = int(d*st*SR*0.9); add(M, tri(root*2, n)*(1-np.arange(n)/n*0.3), t0+s*st, 0.22)
        kick = [0, 7, 10] if theme == 'hiphop' else ([0, 4, 8, 12] if theme == 'inventor' else [0, 8])
        for s in kick:
            n = int(0.18*SR); tt = np.arange(n)/SR; add(M, np.sin(2*np.pi*np.cumsum(60+140*np.exp(-tt*30))/SR)*env(n, .08), t0+s*st, 0.45)
        for s in (4, 12):
            n = int(0.15*SR); add(M, rng.standard_normal(n)*env(n, .05), t0+s*st, 0.18)
        for s in range(0, 16, 2):
            n = int(0.03*SR); add(M, np.diff(rng.standard_normal(n+1))*env(n, .01), t0+s*st, 0.08)
        b += 1
    for e in json.load(open(f'{WORK}/events_{name}.json')):
        k, t = e['kind'], e['t']
        if k == 'blip':
            n = int(0.03*SR); f = [660, 740, 830, 880][e.get('k', 0) % 4]; add(X, sq(f, n, 0.5)*env(n, .015), t, 0.05)
        elif k == 'thud':
            n = int(0.3*SR); tt = np.arange(n)/SR
            add(X, (np.sin(2*np.pi*np.cumsum(50+120*np.exp(-tt*20))/SR) + 0.5*rng.standard_normal(n)*np.exp(-tt*30))*env(n, .12), t, 0.5)
        elif k == 'pop':
            n = int(0.09*SR); tt = np.arange(n)/SR; add(X, sq(1, n)*0 + np.sign(np.sin(2*np.pi*np.cumsum(400+1400*tt/0.09)/SR))*env(n, .04), t, 0.12)
        elif k == 'wipe' and theme == 'hiphop':
            n = int(0.25*SR); tt = np.arange(n)/SR; nz = rng.standard_normal(n)
            rate = np.sin(2*np.pi*4*tt); sig = nz*np.abs(rate)*(1 + np.sign(rate))*0.5 + np.sin(2*np.pi*np.cumsum(300 + 500*rate)/SR)*0.4
            add(X, sig*np.exp(-tt*4), t + 0.05, 0.16)
        elif k == 'wipe':
            n = int(0.4*SR); tt = np.arange(n)/SR; nz = rng.standard_normal(n)
            add(X, nz*np.sin(np.pi*tt/0.4)**2*0.6 + np.sign(np.sin(2*np.pi*np.cumsum(200+900*tt/0.4)/SR))*0.25*np.sin(np.pi*tt/0.4), t, 0.12)
        elif k == 'tick':
            n = int(0.02*SR); add(X, sq(1760, n)*env(n, .008), t, 0.06)
        elif k == 'ding':
            for f, dt in ((1318.5, 0), (1760, 0.09)):
                n = int(0.35*SR); add(X, sq(f, n, 0.5)*env(n, .12), t+dt, 0.1)
        elif k == 'scratch':
            n = int(0.35*SR); tt = np.arange(n)/SR; add(X, rng.standard_normal(n)*np.abs(np.sin(2*np.pi*6*tt))*env(n, .2), t, 0.25)
        elif k == 'title':
            tx = e.get('text', '')
            if theme == 'hiphop' and tx in ('HIP HOP', 'DJ KOOL HERC', 'BREAKBEAT'):
                for dt, ln in ((0, .14), (.18, .14), (.36, .55)):
                    n = int(ln*SR); tt = np.arange(n)/SR; sig = np.zeros(n)
                    for f in (415, 523, 622, 830): sig += ((tt*f*(1 - 0.03*tt/ln)) % 1)*2 - 1
                    sig = np.tanh(sig*0.8)*np.minimum(1, tt/0.01)*np.minimum(1, (ln-tt)/0.03); add(X, sig, t+dt, 0.12)
            if theme == 'flu' and tx in ('GOOOL!', '1 X 0', 'CARRASCO'):
                n = int(3.2*SR); tt = np.arange(n)/SR; nz = rng.standard_normal(n)
                F = np.fft.rfft(nz); fr = np.fft.rfftfreq(n, 1/SR); F[(fr < 250) | (fr > 2600)] = 0; band = np.fft.irfft(F, n)
                band /= np.max(np.abs(band)) + 1e-9
                voices = np.zeros(n)
                for _ in range(24):
                    f0 = rng.uniform(180, 420); vib = 1 + 0.02*np.sin(2*np.pi*rng.uniform(4, 7)*tt)
                    voices += np.sin(2*np.pi*np.cumsum(f0*vib*(1 + 0.15*np.minimum(tt, 1)))/SR)*rng.uniform(.3, 1)
                voices /= np.max(np.abs(voices))
                envl = np.minimum(1, tt/0.25)*np.where(tt < 2.2, 1, np.maximum(0, 1 - (tt-2.2)/1.0))
                add(X, (band*0.8 + voices*0.35)*envl, t - 0.05, 0.42)
            if theme == 'inventor' and tx in ('INVENTOR',):
                pass
        elif k == 'chime':
            for j, f in enumerate((1046.5, 1318.5, 1568.0)):
                n = int(0.6*SR); tt = np.arange(n)/SR; add(X, np.sin(2*np.pi*f*tt)*np.exp(-tt*5), t + j*0.07, 0.07)
        elif k == 'rev':
            n = int(1.6*SR); tt = np.arange(n)/SR
            f = 70 + 160*np.minimum(1, tt/0.9) - 120*np.maximum(0, tt - 1.0)/0.6
            sig = sq(1, n)*0; ph = np.cumsum(f)/SR
            sig = np.sign(np.sin(2*np.pi*ph))*0.6 + np.sin(2*np.pi*ph*2)*0.4
            sig *= np.minimum(1, tt/0.05)*np.minimum(1, (1.6 - tt)/0.3)*(0.8 + 0.2*np.sin(2*np.pi*30*tt))
            add(X, sig, t, 0.045)
        elif k == 'horn':
            for dt, ln in ((0, .18), (.24, .5)):
                n = int(ln*SR); tt = np.arange(n)/SR
                sig = sum(np.sign(np.sin(2*np.pi*f*tt))*a for f, a in ((440, .5), (554.4, .3), (659.3, .2)))*np.minimum(1, tt/0.01)*np.minimum(1, (ln-tt)/0.03)
                add(X, sig, t + dt, 0.06)
        elif k == 'drum':
            n = int(0.35*SR); tt = np.arange(n)/SR; acc = 1.0 if e.get('k', 0) % 4 == 0 else 0.6
            sig = np.sin(2*np.pi*np.cumsum(55 + 70*np.exp(-tt*18))/SR)*np.exp(-tt*7) + 0.3*rng.standard_normal(n)*np.exp(-tt*40)
            add(X, sig, t, 0.32*acc)
        elif k == 'owl':
            for dt, f0 in ((0, 430), (0.55, 380)):
                n = int(0.42*SR); tt = np.arange(n)/SR
                add(X, np.sin(2*np.pi*np.cumsum(f0 - 40*tt/0.42)/SR)*np.minimum(1, tt/0.05)*np.minimum(1, (0.42-tt)/0.1), t + dt, 0.16)
        elif k == 'crackle':
            for _ in range(14):
                n = int(0.012*SR); add(X, rng.standard_normal(n)*env(n, .004), t + rng.uniform(0, 2.6), 0.05)
        elif k == 'boot':
            n = int(2.2*SR); tt = np.arange(n)/SR
            f = 55 + 110*np.minimum(1, tt/1.4)
            sig = (np.sin(2*np.pi*np.cumsum(f)/SR) + 0.5*np.sin(2*np.pi*np.cumsum(f*1.5)/SR) + 0.3*np.sin(2*np.pi*np.cumsum(f*2.01)/SR))
            sig *= np.minimum(1, tt/0.3)*np.minimum(1, (2.2-tt)/0.6)
            add(X, sig/1.8, t, 0.16)
            for j, fq in enumerate((880, 1318.5)):
                m = int(0.5*SR); t2 = np.arange(m)/SR; add(X, np.sin(2*np.pi*fq*t2)*np.exp(-t2*6), t + 1.3 + j*0.12, 0.06)
        elif k == 'splash':
            n = int(0.35*SR); tt = np.arange(n)/SR; nz = rng.standard_normal(n)
            F = np.fft.rfft(nz); fr = np.fft.rfftfreq(n, 1/SR); F[(fr < 400) | (fr > 5000)] = 0; b = np.fft.irfft(F, n); b /= np.max(np.abs(b)) + 1e-9
            add(X, b*np.minimum(1, tt/0.02)*np.exp(-tt*9), t, 0.07)
        elif k == 'thunder':
            n = int(2.4*SR); tt = np.arange(n)/SR; nz = rng.standard_normal(n)
            F = np.fft.rfft(nz); fr = np.fft.rfftfreq(n, 1/SR); F[(fr > 300)] = 0; b = np.fft.irfft(F, n); b /= np.max(np.abs(b)) + 1e-9
            add(X, b*np.minimum(1, tt/0.03)*np.exp(-tt*1.6), t, 0.45)
        elif k == 'moo':
            n = int(1.3*SR); tt = np.arange(n)/SR
            f = 115 + 30*np.sin(np.pi*np.minimum(1, tt/1.3)) - 20*tt
            ph = np.cumsum(f)/SR; sig = 2*(ph % 1) - 1
            F = np.fft.rfft(sig); fr = np.fft.rfftfreq(n, 1/SR); F[fr > 1200] *= 0.2; sig = np.fft.irfft(F, n)
            sig *= np.minimum(1, tt/0.12)*np.minimum(1, (1.3 - tt)/0.3); sig /= np.max(np.abs(sig)) + 1e-9
            add(X, sig, t, 0.22)
        elif k == 'tap':
            n = int(0.06*SR); tt = np.arange(n)/SR; add(X, np.sin(2*np.pi*np.cumsum(220 - 1200*tt)/SR)*env(n, .02) + rng.standard_normal(n)*env(n, .004)*0.3, t, 0.07)
        elif k == 'whistle':
            for dt, ln in ((0, .22), (.32, .7)):
                n = int(ln*SR); tt = np.arange(n)/SR
                sig = np.sin(2*np.pi*2900*tt + 3*np.sin(2*np.pi*35*tt))*(0.7 + 0.3*np.sign(np.sin(2*np.pi*28*tt)))*np.minimum(1, tt/0.01)*np.minimum(1, (ln-tt)/0.03)
                add(X, sig, t+dt, 0.1)
        elif k == 'clank':
            n = int(0.18*SR); tt = np.arange(n)/SR; sig = sum(np.sin(2*np.pi*f*tt)*np.exp(-tt*dcy) for f, dcy in ((640, 25), (1510, 30), (2380, 40), (3700, 50)))
            add(X, sig/3, t, 0.05)
        elif k == 'applause':
            n = int(2.6*SR); sig = np.zeros(n); cl = int(0.006*SR)
            for _ in range(900):
                i0 = int(abs(rng.normal(0.9, 0.55))*SR)
                if i0 + cl < n: sig[i0:i0+cl] += rng.standard_normal(cl)*np.exp(-np.arange(cl)/(cl/4))*rng.uniform(.3, 1)
            add(X, sig/np.max(np.abs(sig)), t, 0.3)
        elif k == 'engine':
            n = int(e['dur']*SR); tt = np.arange(n)/SR
            s = sq(70 + 30*np.minimum(tt, 2), n, 0.3) * (0.6 + 0.4*np.sin(2*np.pi*14*tt)); s[:2000] *= np.linspace(0, 1, 2000); s[-4000:] *= np.linspace(1, 0, 4000)
            add(X, s, t, 0.06)
    if theme == 'camp':
        tt = np.arange(N)/SR
        gate = (np.sin(2*np.pi*7*tt) > 0.55) * (np.sin(2*np.pi*0.45*tt) > -0.3)
        X += np.sin(2*np.pi*4300*tt)*gate*0.018
    if theme == 'flu':
        nz = rng.standard_normal(N); F = np.fft.rfft(nz); fr = np.fft.rfftfreq(N, 1/SR); F[(fr < 200) | (fr > 1800)] = 0
        bed = np.fft.irfft(F, N); bed /= np.max(np.abs(bed)); tt = np.arange(N)/SR
        X += bed*(0.6 + 0.4*np.sin(2*np.pi*0.13*tt))*0.05
    fo = int(2.5*SR); M[-fo:] *= np.linspace(1, 0, fo); X[-fo:] *= np.linspace(1, 0, fo)
    M = M/np.max(np.abs(M))*0.32
    L = M + X; pk = np.max(np.abs(L))
    if pk > 0.95: L *= 0.95/pk
    S = (np.stack([L, L], 1)*32767).astype(np.int16)
    w = wave.open(f'{WORK}/audio_{name}.wav', 'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(S.tobytes()); w.close()
if __name__ == '__main__': build(sys.argv[1], sys.argv[2])
