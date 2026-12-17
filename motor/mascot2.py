import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from engine import *

FACE = 'happy'   # 'happy' | 'sad'  (definido pelo spec: "face")
DRESS = ()       # caracterização do boneco (spec: "dress": [...])

def _px_line(d, x0, y0, x1, y1, fill):
    n = max(abs(x1-x0), abs(y1-y0), 1)
    for i in range(n+1):
        x = x0 + (x1-x0)*i//n; y = y0 + (y1-y0)*i//n; d.rectangle((x, y, x+1, y+1), fill=fill)

def _dress(d, names, t):
    """Itens desenhados sobre o cubo. Cubo: frente x10-66,y22-78; topo y10-22 (x10-78)."""
    for nm in names:
        if nm == 'beret':      # boina de artista + lápis
            d.rectangle((16, 6, 70, 15), fill=(190, 40, 55)); d.rectangle((22, 3, 64, 6), fill=(215, 70, 80)); d.rectangle((41, 0, 45, 3), fill=(120, 20, 35))
            d.rectangle((70, 30, 73, 52), fill=(250, 200, 40)); d.rectangle((70, 52, 73, 56), fill=(240, 190, 160)); d.rectangle((70, 26, 73, 30), fill=(230, 90, 100))
        elif nm == 'grayhair': # cabelo grisalho curto
            d.rectangle((10, 18, 66, 26), fill=(205, 205, 212)); d.polygon([(10, 22), (22, 10), (78, 10), (66, 22)], fill=(225, 225, 232))
            d.rectangle((10, 22, 14, 34), fill=(190, 190, 198)); d.rectangle((62, 22, 66, 32), fill=(190, 190, 198))
        elif nm == 'batik':    # camisa estampada (faixa inferior)
            cols = [(230, 120, 30), (40, 150, 80), (240, 200, 50), (150, 50, 40)]
            d.rectangle((10, 70, 66, 78), fill=(80, 40, 20))
            for i in range(0, 56, 7): d.rectangle((10+i, 71, 15+i, 77), fill=cols[(i//7) % 4])
        elif nm == 'glasses':
            for ex in (32, 54): d.rectangle((ex-2, 36, ex+11, 53), outline=(20, 16, 30), width=2)
            d.rectangle((43, 41, 52, 43), fill=(20, 16, 30))
        elif nm == 'crown':
            d.rectangle((16, 4, 70, 14), fill=(245, 200, 50))
            for x0 in (16, 34, 52): d.polygon([(x0, 4), (x0+8, 0), (x0+16, 4)], fill=(245, 200, 50))
            d.rectangle((40, 7, 46, 12), fill=(220, 40, 60))
        elif nm == 'tophat':
            d.rectangle((14, 12, 72, 16), fill=(25, 25, 30)); d.rectangle((26, 0, 60, 12), fill=(35, 35, 42)); d.rectangle((26, 4, 60, 8), fill=(190, 40, 55))
        elif nm == 'scarf':
            d.rectangle((10, 66, 66, 73), fill=(200, 50, 60)); d.rectangle((52, 66, 60, 88), fill=(200, 50, 60))
            for i in range(0, 56, 8): d.rectangle((10+i, 68, 13+i, 71), fill=(240, 240, 240))
        elif nm == 'panama':   # chapeu panama de bossa nova
            d.rectangle((4, 16, 74, 23), fill=(238, 224, 180)); d.rectangle((18, 4, 62, 16), fill=(245, 232, 190)); d.rectangle((18, 12, 62, 16), fill=(60, 50, 40))
        elif nm == 'ushanka':  # gorro de pele
            d.rectangle((8, 8, 70, 20), fill=(110, 85, 65)); d.rectangle((8, 20, 16, 36), fill=(90, 68, 50)); d.rectangle((62, 20, 70, 36), fill=(90, 68, 50)); d.rectangle((30, 4, 48, 8), fill=(130, 100, 78))
        elif nm == 'clown':    # peruca arco-iris, nariz vermelho, chapeu e gola
            for (x0,x1) in ((0,12),(64,76)):
                for k,c in enumerate(((230,60,60),(250,200,40),(60,170,90),(60,120,220))): d.rectangle((x0, 18+k*7, x1, 24+k*7), fill=c)
            d.polygon([(26, 12), (44, -8), (62, 12)], fill=(240, 200, 40)); d.rectangle((26, 8, 62, 13), fill=(220, 50, 60)); d.rectangle((40, -12, 48, -6), fill=(230, 60, 80))
            d.rectangle((38, 43, 48, 52), fill=(225, 40, 50)); d.rectangle((40, 44, 43, 47), fill=(255, 150, 150))
            for i in range(0, 56, 8): d.rectangle((10+i, 70, 17+i, 80), fill=((250, 250, 250) if (i//8) % 2 else (230, 60, 80)))
        elif nm == 'medal':    # fita azul + medalha dourada
            d.polygon([(26, 66), (36, 66), (46, 80), (38, 82)], fill=(40, 90, 200)); d.polygon([(50, 66), (60, 66), (48, 82), (40, 80)], fill=(30, 70, 170))
            d.rectangle((32, 80, 50, 92), fill=(245, 200, 50)); d.rectangle((35, 83, 47, 89), fill=(255, 235, 130)); d.rectangle((32, 80, 50, 82), fill=(215, 165, 30))
        elif nm == 'rockhair': # cabelo curto escuro espetado + brinco
            d.polygon([(10, 22), (14, 8), (22, 16), (30, 4), (38, 14), (48, 2), (56, 14), (66, 6), (70, 16), (78, 10), (66, 22)], fill=(40, 30, 30))
            d.rectangle((10, 20, 66, 25), fill=(40, 30, 30)); d.rectangle((6, 44, 10, 50), fill=(245, 200, 50))
        elif nm == 'strap':    # alca de guitarra
            d.polygon([(10, 58), (18, 58), (66, 78), (58, 78)], fill=(120, 60, 30)); d.rectangle((14, 58, 16, 60), fill=(240, 200, 60))
        elif nm == 'blonde':   # cabelo loiro ondulado
            c = (235, 200, 110); c2 = (215, 175, 80)
            d.rectangle((10, 18, 66, 26), fill=c); d.polygon([(10, 22), (22, 8), (78, 8), (66, 22)], fill=c)
            d.rectangle((6, 22, 14, 56), fill=c2); d.rectangle((62, 22, 70, 56), fill=c2)
            for y in range(30, 56, 8): d.rectangle((4, y, 8, y+3), fill=c); d.rectangle((68, y+4, 72, y+7), fill=c)
        elif nm == 'bowtie':
            d.polygon([(26, 68), (40, 74), (26, 80)], fill=(200, 40, 55)); d.polygon([(54, 68), (40, 74), (54, 80)], fill=(200, 40, 55)); d.rectangle((37, 71, 43, 77), fill=(150, 20, 35))
        elif nm == 'mustache': # bigode de ladrao classico
            d.rectangle((26, 55, 50, 59), fill=(30, 22, 20)); d.rectangle((22, 58, 28, 62), fill=(30, 22, 20)); d.rectangle((48, 58, 54, 62), fill=(30, 22, 20))
        elif nm == 'fedora':   # chapeu de feltro dos anos 50
            d.rectangle((6, 14, 74, 20), fill=(70, 72, 84)); d.rectangle((18, 2, 62, 15), fill=(95, 98, 112)); d.rectangle((18, 10, 62, 15), fill=(20, 20, 28)); d.rectangle((18, 2, 62, 4), fill=(120, 124, 140))
        elif nm == 'leatherhat':   # chapeu de couro do sertao
            d.rectangle((2, 15, 78, 21), fill=(150, 98, 46)); d.rectangle((14, 2, 66, 16), fill=(176, 118, 56)); d.rectangle((14, 12, 66, 16), fill=(110, 70, 30)); d.rectangle((4, 12, 10, 18), fill=(150, 98, 46)); d.rectangle((70, 12, 76, 18), fill=(150, 98, 46)); d.rectangle((36, 6, 44, 10), fill=(240, 200, 70))
        elif nm == 'astrohelmet':  # capacete de astronauta (rosto visivel) + peito do traje
            d.rectangle((8, 2, 80, 16), fill=(236, 238, 244)); d.rectangle((14, -4, 72, 2), fill=(236, 238, 244)); d.rectangle((2, 14, 12, 72), fill=(236, 238, 244)); d.rectangle((66, 14, 76, 72), fill=(214, 218, 228))
            d.rectangle((12, 16, 66, 22), fill=(230, 180, 60)); d.rectangle((16, 6, 40, 9), fill=(255, 255, 255)); d.rectangle((2, 68, 76, 80), fill=(236, 238, 244))
            d.rectangle((14, 71, 24, 77), fill=(60, 110, 220)); d.rectangle((30, 71, 40, 77), fill=(220, 60, 60)); d.rectangle((48, 72, 62, 76), fill=(150, 155, 170))
        elif nm == 'monkeyears':   # orelhas de macaco
            for x0 in (-4, 66):
                d.ellipse((x0, 32, x0+16, 52), fill=(130, 85, 50)); d.ellipse((x0+4, 36, x0+12, 48), fill=(235, 190, 150))
        elif nm == 'safari':       # chapeu de explorador
            d.rectangle((4, 15, 76, 22), fill=(168, 150, 100)); d.rectangle((18, 1, 62, 15), fill=(196, 178, 124)); d.rectangle((18, 10, 62, 15), fill=(92, 110, 60)); d.rectangle((26, -2, 54, 1), fill=(196, 178, 124))
        elif nm == 'hair70':       # cabeleira anos 70 com costeletas
            c = (45, 30, 22)
            d.rectangle((8, 12, 68, 26), fill=c); d.polygon([(8, 14), (22, 5), (78, 5), (70, 16)], fill=c)
            d.rectangle((4, 18, 14, 52), fill=c); d.rectangle((62, 18, 72, 44), fill=c); d.rectangle((14, 50, 18, 58), fill=c)
        elif nm == 'redjersey':    # camisa vermelha de futebol, numero 3
            d.rectangle((10, 63, 66, 80), fill=(205, 30, 40)); d.polygon([(30, 63), (38, 70), (46, 63)], fill=(250, 250, 250))
            d.rectangle((48, 67, 58, 69), fill=(255, 255, 255)); d.rectangle((48, 71, 58, 73), fill=(255, 255, 255)); d.rectangle((48, 75, 58, 77), fill=(255, 255, 255)); d.rectangle((55, 67, 58, 77), fill=(255, 255, 255))
        elif nm == 'bluejersey':   # camisa azul de jogador, gola branca
            d.rectangle((10, 63, 66, 80), fill=(40, 90, 200)); d.polygon([(30, 63), (38, 70), (46, 63)], fill=(250, 250, 250)); d.rectangle((10, 63, 16, 80), fill=(210, 40, 50)); d.rectangle((60, 63, 66, 80), fill=(210, 40, 50))
        elif nm == 'hardhat':      # capacete de obra branco + prancheta de projeto
            d.rectangle((12, 6, 70, 18), fill=(250, 250, 250)); d.rectangle((6, 16, 76, 22), fill=(235, 235, 240)); d.rectangle((38, 2, 46, 8), fill=(230, 60, 50))
        elif nm == 'blackjersey':  # camisa preta e branca de time, gola branca, escudo
            d.rectangle((10, 63, 66, 80), fill=(22, 22, 26)); d.polygon([(30, 63), (38, 70), (46, 63)], fill=(250, 250, 250)); d.rectangle((10, 63, 15, 80), fill=(250, 250, 250)); d.rectangle((61, 63, 66, 80), fill=(250, 250, 250))
            d.rectangle((46, 70, 56, 78), fill=(250, 250, 250), outline=(120, 120, 120))
        elif nm == 'beethovenhair':  # cabeleira grisalha selvagem
            c = (150, 150, 158); c2 = (190, 190, 198)
            d.polygon([(4, 30), (6, 12), (18, 2), (30, 10), (42, -2), (56, 8), (68, 0), (78, 12), (80, 30), (68, 22), (10, 22)], fill=c)
            d.rectangle((2, 20, 14, 52), fill=c); d.rectangle((62, 20, 76, 50), fill=c)
            for x0 in (14, 30, 46, 60): d.rectangle((x0, 6, x0 + 4, 16), fill=c2)
        elif nm == 'cravat':   # lenco branco no pescoco
            d.polygon([(26, 66), (50, 66), (46, 84), (38, 78), (30, 84)], fill=(250, 250, 248)); d.rectangle((26, 64, 50, 68), fill=(225, 225, 220))
        elif nm == 'tricorn':  # chapeu de tres pontas colonial + escarapela
            d.polygon([(6, 18), (22, 2), (64, 2), (80, 18), (62, 14), (22, 14)], fill=(38, 34, 44)); d.rectangle((22, 12, 62, 16), fill=(60, 54, 70))
            d.rectangle((54, 6, 60, 12), fill=(210, 50, 55)); d.rectangle((56, 8, 58, 10), fill=(250, 250, 250))
        elif nm == 'soot':     # fuligem no rosto
            d.rectangle((14, 52, 24, 58), fill=(40, 36, 36)); d.rectangle((52, 52, 62, 58), fill=(40, 36, 36)); d.rectangle((30, 28, 46, 31), fill=(40, 36, 36))
        elif nm == 'antenna':  # antena de TV na cabeca (orelhas de coelho) + gravata borboleta de apresentador
            d.rectangle((34, 8, 52, 14), fill=(60, 60, 70)); d.rectangle((40, 4, 46, 8), fill=(90, 90, 100))
            _px_line(d, 40, 4, 22, -12, (200, 200, 210)); _px_line(d, 41, 4, 23, -12, (200, 200, 210)); d.rectangle((19, -15, 24, -10), fill=(240, 200, 60))
            _px_line(d, 46, 4, 64, -12, (200, 200, 210)); _px_line(d, 45, 4, 63, -12, (200, 200, 210)); d.rectangle((62, -15, 67, -10), fill=(240, 200, 60))
            d.polygon([(26, 68), (40, 74), (26, 80)], fill=(60, 120, 230)); d.polygon([(54, 68), (40, 74), (54, 80)], fill=(60, 120, 230)); d.rectangle((37, 71, 43, 77), fill=(30, 70, 170))
        elif nm == 'flatcap':  # boina de aviador antigo (flat cap) + oculos de voo na testa
            d.rectangle((10, 8, 70, 18), fill=(120, 96, 70)); d.rectangle((16, 4, 64, 8), fill=(140, 112, 82)); d.rectangle((10, 16, 78, 21), fill=(90, 70, 50))
            d.rectangle((20, 22, 34, 30), fill=(60, 50, 40)); d.rectangle((44, 22, 58, 30), fill=(60, 50, 40)); d.rectangle((22, 24, 32, 28), fill=(150, 210, 240)); d.rectangle((46, 24, 56, 28), fill=(150, 210, 240)); d.rectangle((34, 25, 44, 27), fill=(60, 50, 40))
            d.rectangle((10, 64, 66, 80), fill=(90, 70, 52)); d.polygon([(30, 64), (38, 72), (46, 64)], fill=(235, 230, 215))
        elif nm == 'helmet':
            d.rectangle((12, 8, 72, 18), fill=(240, 190, 40)); d.rectangle((10, 18, 66, 24), fill=(215, 160, 30))
        elif nm == 'albiceleste':   # camisa listrada celeste e branca (selecao de futebol) + faixa de capitao
            for i in range(0, 56, 14): d.rectangle((10+i, 66, 10+i+6, 80), fill=(120, 190, 235)); d.rectangle((17+i, 66, 23+i, 80), fill=(250, 250, 250))
            d.rectangle((26, 62, 50, 67), fill=(250, 250, 250)); d.rectangle((14, 40, 20, 46), fill=(30, 30, 40)); d.rectangle((14, 46, 20, 48), fill=(250, 220, 60))
            d.rectangle((10, 18, 66, 24), fill=(60, 40, 30)); d.polygon([(10, 22), (22, 12), (66, 12), (66, 22)], fill=(80, 54, 40))
        elif nm == 'nutsoldier':    # soldado quebra-nozes: chapeu alto preto com faixa dourada, bigode branco, casaca vermelha
            d.rectangle((18, -14, 58, 12), fill=(30, 30, 40)); d.rectangle((18, 4, 58, 9), fill=(240, 200, 60)); d.rectangle((34, -10, 42, -2), fill=(240, 200, 60)); d.rectangle((36, -20, 40, -14), fill=(210, 40, 50))
            d.rectangle((10, 10, 66, 16), fill=(30, 30, 40))
            d.rectangle((10, 66, 66, 80), fill=(205, 35, 50)); d.rectangle((36, 66, 40, 80), fill=(240, 200, 60)); d.rectangle((16, 70, 20, 74), fill=(240, 200, 60)); d.rectangle((56, 70, 60, 74), fill=(240, 200, 60))
            d.rectangle((24, 56, 52, 61), fill=(245, 245, 245)); d.rectangle((20, 58, 26, 64), fill=(245, 245, 245)); d.rectangle((50, 58, 56, 64), fill=(245, 245, 245))

def face_sprite(base, t, talking):
    im = base.copy(); d = ImageDraw.Draw(im)
    fx, fy = 20, 44
    sad = (FACE == 'sad')
    blink = (t % 3.3) < 0.12 and t > 1   # olhos abertos no quadro 0 (capa)
    for ex in (fx+12, fx+34):
        if blink: d.rectangle((ex, fy+2, ex+9, fy+4), fill=(20,16,30))
        elif sad:   # olhos caídos, olhando pra baixo
            d.rectangle((ex, fy-4, ex+9, fy+8), fill=(255,255,255)); d.rectangle((ex+3, fy+1, ex+8, fy+8), fill=(20,16,30))
        else: d.rectangle((ex, fy-6, ex+9, fy+7), fill=(255,255,255)); d.rectangle((ex+4, fy-4, ex+9, fy+3), fill=(20,16,30))
    if sad:
        k = (20,16,30)
        _px_line(d, fx+12, fy-8, fx+21, fy-13, k); _px_line(d, fx+34, fy-13, fx+43, fy-8, k)   # sobrancelhas tristes
        ty = fy + 9 + int((t*9) % 14); tc = (120, 190, 255)                                      # lágrima
        d.rectangle((fx+14, ty, fx+16, ty+3), fill=tc); d.rectangle((fx+15, ty-2, fx+15, ty-1), fill=tc)
        if talking and int(t*11) % 2 == 0:
            d.rectangle((fx+22, fy+16, fx+33, fy+22), fill=(40,10,20)); d.rectangle((fx+25, fy+19, fx+30, fy+22), fill=(200,70,80))
        else:
            d.rectangle((fx+22, fy+18, fx+33, fy+20), fill=k); d.rectangle((fx+19, fy+20, fx+22, fy+22), fill=k); d.rectangle((fx+33, fy+20, fx+36, fy+22), fill=k)
    elif talking and int(t*11) % 2 == 0:
        d.rectangle((fx+20, fy+14, fx+35, fy+23), fill=(40,10,20)); d.rectangle((fx+23, fy+20, fx+32, fy+23), fill=(230,80,90))
    elif talking: d.rectangle((fx+20, fy+16, fx+35, fy+19), fill=(40,10,20))
    else:
        d.rectangle((fx+20, fy+16, fx+35, fy+18), fill=(40,10,20)); d.rectangle((fx+18, fy+14, fx+20, fy+16), fill=(40,10,20)); d.rectangle((fx+35, fy+14, fx+37, fy+16), fill=(40,10,20))
    _dress(d, DRESS, t)
    return im

MX = 22
G = 230
LW, LH = 270, 240
def place(cv, d, spr, x, y, ang=0):
    if ang:
        big = Image.new('RGBA', (130, 130), (0,0,0,0)); big.alpha_composite(spr, (20, 20))
        big = big.rotate(ang, resample=Image.NEAREST); cv.alpha_composite(big, (x-20, y-20))
    else: cv.alpha_composite(spr, (x, y))
    d.rectangle((x+8, G-2, x+72, G+2), fill=(0,0,0))

def jumpoff(jump): return q(-18*math.sin(math.pi*clamp(jump/0.35))) if 0 <= jump < 0.35 else 0

# ---------- HIP HOP ----------
def _hiphop_mascot(cv, d, base, th, t, talking, jump, ci, ctx, md=None):
    beat = t*th['bpm']/60
    bx, by = 112, G-44
    block(d, bx, by, 76, 44, (52, 52, 62), 6, tex=False)
    d.rectangle((bx+16, by-16, bx+60, by-12), fill=(30,30,36)); d.rectangle((bx+16, by-16, bx+20, by-6), fill=(30,30,36)); d.rectangle((bx+56, by-16, bx+60, by-6), fill=(30,30,36))
    pr = 15 if (beat % 1) < 0.25 else 12
    for cx in (bx+19, bx+57):
        d.rectangle((cx-pr, by+24-pr, cx+pr, by+24+pr), fill=(20,20,24)); d.rectangle((cx-pr+4, by+24-pr+4, cx+pr-4, by+24+pr-4), fill=(90,90,100)); d.rectangle((cx-3, by+21, cx+3, by+27), fill=th['acc'])
    d.rectangle((bx+31, by+6, bx+45, by+12), fill=th['acc'] if int(beat*2) % 2 else (255, 120, 200))
    for k in range(3):
        ph = (beat/2 + k/3) % 1
        if ph > 0.85: continue
        nx = q(bx + 30 + math.sin((beat/2 + k)*3)*14); ny = q(by - 20 - ph*50)
        col = [th['acc'], (255, 120, 200), (120, 220, 255)][k]
        d.rectangle((nx, ny, nx+5, ny+4), fill=col); d.rectangle((nx+4, ny-12, nx+5, ny), fill=col); d.rectangle((nx+5, ny-12, nx+9, ny-10), fill=col)
    spr = face_sprite(base, t, talking)
    y0 = G - 80 + jumpoff(jump)
    if ci % 3 == 1:
        cyc = t % 2.4
        if cyc < 1.8: ang = (int(cyc*16) * 45) % 360; hop = q(-abs(math.sin(cyc*math.pi*4))*8)
        else: ang = 90; hop = -4
        place(cv, d, spr, MX, y0 + hop, ang)
    else:
        nod = 4 if (beat % 1) < 0.3 else 0
        place(cv, d, spr, MX, y0 + nod)
        mx, my = MX + 70, y0 + nod + 56
        d.rectangle((mx-2, my+6, mx+3, my+22), fill=(30,30,36)); d.rectangle((mx-6, my-6, mx+7, my+7), fill=(170,170,180))
        for gx in range(-4, 6, 4):
            for gy in range(-4, 6, 4): d.rectangle((mx+gx, my+gy, mx+gx+1, my+gy+1), fill=(90,90,100))

def hiphop_setup(ctx): pass

# ---------- FLU ----------
CELEB = ('GOOOL!', '1 X 0', 'CARRASCO')
def flu_setup(ctx):
    wins = []
    for s0, du, its in ctx['cards']:
        for i in its:
            if isinstance(i, Title) and i.text in CELEB:
                wins.append((i.start + 0.05*len(i.text) + 0.3, s0 + du))
    ctx['celeb'] = wins
    P = 60/100; k = 0
    while k*P < ctx['total'] - 1:
        tt = k*P
        if not any(a <= tt < b for a, b in wins): ev('tap', tt)
        k += 1
    ev('whistle', 0.3)

def _flu_mascot(cv, d, base, th, t, talking, jump, ci, ctx, md=None):
    celeb = any(a <= t < b for a, b in ctx['celeb'])
    spr = face_sprite(base, t, True if celeb else talking)
    y0 = G - 80
    if celeb:
        hop = q(-abs(math.sin(t*math.pi*3))*34)
        place(cv, d, spr, MX, y0 + hop)
        r = random.Random(7); d = md
        for k in range(46):
            sp = r.uniform(60, 140); x0 = r.uniform(0, CW); ph = r.uniform(0, 8)
            yy = ((t*sp + ph*100) % (CH + 40)) - 40; xx = x0 + math.sin(t*3 + k)*10
            col = [(122, 16, 48), (240, 240, 240), (0, 120, 70)][k % 3]
            d.rectangle((q(xx), q(yy), q(xx)+5, q(yy)+3 + (k % 2)*2), fill=col)
        return
    P = 60/th['bpm']; nb = t/P; u = nb % 1; k = int(nb)
    H = 58 if k % 4 == 3 else 38
    squash = 3 if u < 0.08 else 0
    place(cv, d, spr, MX, y0 + jumpoff(jump) + squash)
    head = y0 + 10 + squash
    bx = q(MX + 46 + math.sin(k*1.7)*6); byy = q(head - 14 - 4*u*(1-u)*H)
    d.rectangle((bx-1, byy+1, bx+14, byy+12), fill=(20,16,30)); d.rectangle((bx+1, byy-1, bx+12, byy+14), fill=(20,16,30))
    d.rectangle((bx, byy+2, bx+13, byy+11), fill=(250,250,250)); d.rectangle((bx+2, byy, bx+11, byy+13), fill=(250,250,250))
    d.rectangle((bx+5, byy+5, bx+8, byy+8), fill=(30,30,30)); d.rectangle((bx+1, byy+2, bx+2, byy+4), fill=(30,30,30)); d.rectangle((bx+11, byy+9, bx+12, byy+11), fill=(30,30,30))

# ---------- INVENTOR ----------
PATTERN = ["....WWWWW.......", "....W.W.W...WW..", "BBBBBBBBBBBBBBBB", "....W.W.W...WW..", "....WWWWW.......", ".......o...o...."]
CELLS = []
for r, row in enumerate(PATTERN[::-1]):
    for c, ch in enumerate(row):
        if ch != '.': CELLS.append((c, len(PATTERN)-1-r, ch))
COLS = {'W': (225, 170, 90), 'B': (100, 62, 34), 'o': (40, 40, 40)}
SX = 116
def inv_setup(ctx):
    P = 60/108; T = ctx['total']*0.9; n = len(CELLS)
    ctx['tb'] = [ (i+1)*T/n for i in range(n) ]
    k = 0
    while k*P < T + 0.5: ev('clank', k*P); k += 1
    ev('ding', T + 0.1)
    for s0, du, its in ctx['cards']:
        for i in its:
            if isinstance(i, Plane): ev('applause', i.start + i.fdur - 0.3)
            if isinstance(i, Title) and i.text in ('100 METROS', '60 METROS'): ev('applause', i.start + 0.05*len(i.text) + 0.3)

def _inv_mascot(cv, d, base, th, t, talking, jump, ci, ctx, md=None):
    tb = ctx['tb']; n = sum(1 for x in tb if x <= t)
    for i in range(n):
        c, r, ch = CELLS[i]; age = t - tb[i]
        dy = q(-12*(1 - clamp(age/0.1)))
        x = SX + c*8; y = G - (len(PATTERN) - r)*8 + dy
        col = COLS[ch]; d.rectangle((x, y, x+7, y+7), fill=dark(col, .55)); d.rectangle((x+1, y+1, x+6, y+6), fill=col); d.rectangle((x, y+6, x+7, y+7), fill=dark(col, .75)); d.rectangle((x, y, x+7, y), fill=light(col, .3))
    done = n >= len(CELLS)
    if done and int(t*20) % 2:
        d.rectangle((SX+15*8+6, G-30, SX+15*8+9, G-6), fill=(60,60,60))
    spr = face_sprite(base, t, talking)
    y0 = G - 80 + jumpoff(jump)
    P = 60/th['bpm']; u = (t/P) % 1
    hit = (u < 0.15) and not done
    place(cv, d, spr, MX, y0 + (2 if hit else 0))
    px, py = MX + 74, y0 + 58
    hc = (140, 95, 55); hh = (150, 150, 160)
    if hit:
        d.rectangle((px, py-2, px+22, py+2), fill=hc); d.rectangle((px+18, py-10, px+26, py+10), fill=hh)
        if n < len(CELLS):
            c, r, ch = CELLS[min(n, len(CELLS)-1)]
            sx, sy = SX + c*8 + 4, G - (len(PATTERN) - r)*8 + 4
            rr = random.Random(int(t/P))
            for _ in range(6):
                ang = rr.uniform(0, 2*math.pi); dist = u/0.15*16
                d.rectangle((q(sx + math.cos(ang)*dist), q(sy + math.sin(ang)*dist), q(sx + math.cos(ang)*dist)+3, q(sy + math.sin(ang)*dist)+3), fill=(255, 230, 90))
    else:
        d.rectangle((px-2, py-24, px+2, py), fill=hc); d.rectangle((px-10, py-30, px+10, py-22), fill=hh)

def wrap(fn):
    def f(cv, d, base, th, t, talking, jump, ci, ctx):
        lay = Image.new('RGBA', (LW, LH), (0,0,0,0)); ld = ImageDraw.Draw(lay)
        fn(lay, ld, base, th, t, talking, jump, ci, ctx, md=d)
        cv.alpha_composite(lay.resize((LW*2, LH*2), Image.NEAREST), (0, GROUND - (G*2)))
    return f
def _generic_mascot(cv, d, base, th, t, talking, jump, ci, ctx, md=None):
    beat = t*th['bpm']/60
    spr = face_sprite(base, t, talking)
    sway = q(math.sin(beat*math.pi)*6); hop = -4 if (beat % 1) < 0.25 else 0
    place(cv, d, spr, MX + sway, G - 80 + hop + jumpoff(jump))
def generic_setup(ctx): pass
generic_mascot = wrap(_generic_mascot)
hiphop_mascot = wrap(_hiphop_mascot); flu_mascot = wrap(_flu_mascot); inv_mascot = wrap(_inv_mascot)

# ---------- GENTILEZA: rega um jardim que cresce aos poucos; corações sobem do mascote ----------
GARDEN = [(150, (255, 120, 170)), (172, (255, 200, 60)), (194, (170, 120, 255)), (216, (255, 90, 90)), (238, (255, 255, 255)), (160, (255, 160, 60)), (205, (120, 200, 255)), (228, (255, 120, 170))]
def gentil_setup(ctx):
    T = ctx['total']*0.85; n = len(GARDEN)
    ctx['bloom'] = [(i+1)*T/n for i in range(n)]
    for t in ctx['bloom']: ev('chime', t)
    ctx['jumps'] = []
    for s0, du, its in ctx['cards']:
        for i in its:
            if isinstance(i, Title) and i.text in ('MITO!', 'GENTILEZA', 'RESTAURADAS'):
                tt = i.start + 0.05*len(i.text) + 0.3; ctx['jumps'].append(tt); ev('applause', tt)

def _gentil_mascot(cv, d, base, th, t, talking, jump, ci, ctx, md=None):
    # jardim (x >= 148, longe do mascote)
    for k, (gx, col) in enumerate(GARDEN):
        age = t - ctx['bloom'][k]
        hgt = 10 if k < 5 else 6
        d.rectangle((gx - 6, G - 4, gx + 10, G), fill=(110, 70, 40))
        if age < -3: continue
        grow = clamp((age + 3) / 3)
        stem = q(8 + (22 + hgt)*grow, 2); sway = q(math.sin(t*2 + k)*2*grow)
        d.rectangle((gx + 1, G - 4 - stem, gx + 3, G - 4), fill=(60, 150, 60))
        if grow > 0.5: d.rectangle((gx + 4, G - 4 - stem//2, gx + 8, G - 2 - stem//2), fill=(80, 170, 70))
        if age >= 0:
            pp = clamp(age/0.25); r = q(2 + 4*pp, 2); cx, cy = gx + 2 + sway, G - 6 - stem
            for ox, oy in ((-r, 0), (r, 0), (0, -r), (0, r)): d.rectangle((cx + ox - 3, cy + oy - 3, cx + ox + 3, cy + oy + 3), fill=col)
            d.rectangle((cx - 2, cy - 2, cx + 2, cy + 2), fill=(255, 220, 60))
    beat = t*th['bpm']/60
    hop = 0
    for jt in ctx['jumps']:
        if 0 <= t - jt < 0.9: hop = q(-abs(math.sin((t - jt)*math.pi*3.3))*22)
    spr = face_sprite(base, t, talking)
    sway = q(math.sin(beat*math.pi/2)*3)
    place(cv, d, spr, MX + sway, G - 80 + hop + jumpoff(jump))
    # regador na mão do mascote, inclinando no ritmo; gotas caem perto do regador (não no mascote)
    wx, wy = MX + 76 + sway, G - 40 + hop
    tilt = (beat % 2) < 1
    can = (90, 160, 220)
    d.rectangle((wx, wy, wx + 18, wy + 14), fill=can); d.rectangle((wx + 2, wy + 2, wx + 16, wy + 4), fill=light(can, .4))
    d.rectangle((wx - 4, wy + 2, wx, wy + 10), fill=dark(can, .7))
    if tilt: d.rectangle((wx + 18, wy - 2, wx + 30, wy + 2), fill=can)
    else: d.rectangle((wx + 18, wy + 2, wx + 28, wy + 6), fill=can)
    if tilt:
        for k in range(4):
            ph = (beat*2 + k/4) % 1; d.rectangle((wx + 30 + k*2, wy + 2 + q(ph*34), wx + 32 + k*2, wy + 6 + q(ph*34)), fill=(120, 200, 255))
    # corações sobem acima da cabeça
    for k in range(3):
        ph = (t*0.5 + k/3) % 1
        if ph > 0.8: continue
        hx = q(MX + 28 + math.sin((t + k)*2)*10 + sway); hy = q(G - 96 - ph*70)
        c = (255, 90, 130)
        d.rectangle((hx, hy, hx + 3, hy + 3), fill=c); d.rectangle((hx + 5, hy, hx + 8, hy + 3), fill=c); d.rectangle((hx, hy + 2, hx + 8, hy + 5), fill=c); d.rectangle((hx + 2, hy + 6, hx + 6, hy + 8), fill=c)

# ---------- F1: kart que acelera e freia; bandeira quadriculada longe, à direita ----------
def f1_setup(ctx):
    P = 2.4; k = 0
    while k*P < ctx['total'] - 1: ev('rev', k*P); k += 1
    ctx['wins'] = []
    for s0, du, its in ctx['cards']:
        for i in its:
            if isinstance(i, Title) and i.text in ('CAMPEÃO MUNDIAL', '17 ANOS', 'LANDO NORRIS'):
                tt = i.start + 0.05*len(i.text) + 0.3; ctx['wins'].append((tt, tt + 2.2)); ev('applause', tt); ev('horn', tt)
            if isinstance(i, Stats): ctx['wins'].append((i.start + 1.7, i.start + 3.2)); ev('applause', i.start + 1.7)

def _f1_mascot(cv, d, base, th, t, talking, jump, ci, ctx, md=None):
    win = any(a <= t < b for a, b in ctx['wins'])
    # pista
    for x in range(0, LW, 24): d.rectangle((x + q((-t*120) % 24), G + 2, x + 11 + q((-t*120) % 24), G + 5), fill=(240, 240, 240))
    # bandeira quadriculada (x ~ 228)
    fx = 232; d.rectangle((fx, G - 92, fx + 2, G), fill=(200, 200, 210))
    for r in range(4):
        for c in range(5):
            wv = q(math.sin(t*6 + c*0.8)*3)
            col = (20, 20, 24) if (r + c) % 2 else (250, 250, 250)
            d.rectangle((fx + 3 + c*6, G - 92 + r*6 + wv, fx + 8 + c*6, G - 87 + r*6 + wv), fill=col)
    # kart: anda pra frente e volta (x 10..92) num ciclo de 2,4 s
    cyc = (t % 2.4) / 2.4
    off = q((math.sin(cyc*2*math.pi - math.pi/2) + 1)/2 * 70)
    bump = 2 if int(t*14) % 2 else 0
    kx = 8 + off; ky = G - 26
    spr = face_sprite(base, t, True if win else talking)
    hop = q(-abs(math.sin(t*math.pi*3))*16) if win else 0
    cv.alpha_composite(spr.resize((60, 60), Image.NEAREST), (kx + 14, ky - 48 + bump + hop))
    body = (255, 140, 0)
    d.rectangle((kx, ky, kx + 96, ky + 12), fill=body); d.rectangle((kx + 84, ky - 6, kx + 100, ky + 4), fill=dark(body, .7))
    d.rectangle((kx - 6, ky - 10, kx + 4, ky + 4), fill=(30, 30, 36)); d.rectangle((kx + 4, ky + 4, kx + 92, ky + 6), fill=(250, 220, 40))
    for wx in (kx + 10, kx + 76):
        d.rectangle((wx - 9, ky + 8, wx + 9, ky + 26), fill=(20, 20, 24)); d.rectangle((wx - 3, ky + 14, wx + 3, ky + 20), fill=(140, 140, 150))
    # fumaça/velocidade atrás
    for k in range(3):
        ph = (t*3 + k/3) % 1; sx = kx - 10 - q(ph*30); sy = ky + 14 - k*6
        d.rectangle((sx, sy, sx + 5 - int(ph*4), sy + 3), fill=(200, 200, 210))
    if win:
        r = random.Random(3); d2 = md
        for k in range(40):
            sp = r.uniform(60, 140); x0 = r.uniform(0, CW); ph = r.uniform(0, 8)
            yy = ((t*sp + ph*100) % (CH + 40)) - 40; xx = x0 + math.sin(t*3 + k)*10
            col = [(255, 140, 0), (250, 250, 250), (20, 20, 24), (250, 220, 40)][k % 4]
            d2.rectangle((q(xx), q(yy), q(xx)+5, q(yy)+3 + (k % 2)*2), fill=col)

# ---------- ESPARTA: escudo e lança no ritmo dos tambores; no bônus, microfone e notas ----------
def sparta_setup(ctx):
    P = 60/92; k = 0; n = len(ctx['cards']); bonus = ctx['cards'][n-2][0], ctx['cards'][n-2][0] + ctx['cards'][n-2][1]
    ctx['sing'] = bonus
    while k*P < ctx['total'] - 1:
        tt = k*P
        if not (bonus[0] <= tt < bonus[1]): ev('drum', tt, k=k)
        k += 1
    for s0, du, its in ctx['cards']:
        for i in its:
            if isinstance(i, Title) and i.text in ('300', 'GERARD BUTLER', 'DEMITIDO!', 'CORIOLANO'):
                tt = i.start + 0.05*len(i.text) + 0.3; ev('clank', tt); ev('clank', tt + 0.12)
                if i.text != 'DEMITIDO!': ev('applause', tt)
    ev('applause', bonus[0] + 1.0)

def _sparta_mascot(cv, d, base, th, t, talking, jump, ci, ctx, md=None):
    # coluna grega ao fundo, à direita (parada)
    cx = 222; st = (235, 225, 205)
    d.rectangle((cx - 4, G - 112, cx + 34, G - 104), fill=st); d.rectangle((cx, G - 104, cx + 30, G - 6), fill=st)
    for k in range(5): d.rectangle((cx + 3 + k*6, G - 100, cx + 4 + k*6, G - 10), fill=dark(st, .85))
    d.rectangle((cx - 4, G - 6, cx + 34, G), fill=st)
    sing = ctx['sing'][0] <= t < ctx['sing'][1]
    P = 60/th['bpm']; u = (t/P) % 1; hit = u < 0.18 and not sing
    spr = face_sprite(base, t, True if sing else talking)
    y0 = G - 80 + jumpoff(jump) + (3 if hit else 0)
    place(cv, d, spr, MX, y0)
    if sing:
        mx, my = MX + 74, y0 + 46
        d.rectangle((mx - 2, my + 6, mx + 3, my + 26), fill=(30, 30, 36)); d.rectangle((mx - 6, my - 6, mx + 7, my + 7), fill=(170, 170, 180))
        for k in range(3):
            ph = (t*0.8 + k/3) % 1
            if ph > 0.85: continue
            nx = q(mx + 24 + math.sin((t + k)*3)*10); ny = q(my - 10 - ph*70)
            col = [th['acc'], (255, 230, 150), (255, 255, 255)][k]
            d.rectangle((nx, ny, nx + 5, ny + 4), fill=col); d.rectangle((nx + 4, ny - 12, nx + 5, ny), fill=col); d.rectangle((nx + 5, ny - 12, nx + 9, ny - 10), fill=col)
        return
    # lança (sobe no ritmo) atrás do mascote
    sx = MX + 70; lift = 8 if hit else 0
    d.rectangle((sx, G - 120 - lift, sx + 3, G - 6 - lift), fill=(120, 80, 40))
    d.polygon([(sx - 4, G - 120 - lift), (sx + 1, G - 134 - lift), (sx + 7, G - 120 - lift)], fill=(200, 200, 210))
    # escudo redondo (bronze) na frente, à direita do mascote
    bx, by = MX + 78, y0 + 30; br = (205, 150, 60); r = 22
    for yy in range(-r, r + 1, 2):
        w = int(math.sqrt(max(0, r*r - yy*yy))); d.rectangle((bx + 22 - w, by + 22 + yy, bx + 22 + w, by + 23 + yy), fill=br if yy < r - 6 else dark(br, .75))
    for yy in range(-r + 4, r - 3, 2):
        w = int(math.sqrt(max(0, (r-4)**2 - yy*yy))); d.rectangle((bx + 22 - w, by + 22 + yy, bx + 22 + w, by + 23 + yy), fill=light(br, .15))
    # lambda vermelho
    lc = (200, 30, 40)
    for k in range(14):
        d.rectangle((bx + 22 - k//2 - 1, by + 12 + k, bx + 22 - k//2 + 1, by + 13 + k), fill=lc); d.rectangle((bx + 22 + k//2 - 1, by + 12 + k, bx + 22 + k//2 + 1, by + 13 + k), fill=lc)
    if hit:
        rr = random.Random(int(t/P))
        for _ in range(5):
            a = rr.uniform(-1.2, 1.2); dist = 10 + u/0.18*14
            px, py = bx + 46 + math.cos(a)*dist, by + 22 + math.sin(a)*dist
            d.rectangle((q(px), q(py), q(px) + 3, q(py) + 3), fill=(255, 230, 120))

# ---------- ACAMPAMENTO (Sexta-feira 13): lanterna, fogueira, barraca e vaga-lumes ----------
SCARE = ('SEXTA-FEIRA 13', 'A MÃE!', 'SÓ NO TERCEIRO', 'CAMP BLOOD', 'KI KI KI MA MA MA')
def camp_setup(ctx):
    ctx['scares'] = []
    for s0, du, its in ctx['cards']:
        for i in its:
            if isinstance(i, Title) and i.text in SCARE:
                tt = i.start + 0.05*len(i.text) + 0.3; ctx['scares'].append(tt); ev('owl', tt)
            if isinstance(i, Stats): ev('chime', i.start + 1.7)
    k = 0
    while k*3.1 < ctx['total'] - 1: ev('crackle', k*3.1); k += 1

def _camp_mascot(cv, d, base, th, t, talking, jump, ci, ctx, md=None):
    # barraca (x 214..262) e fogueira (x ~176), longe do mascote
    tc = (196, 120, 50); tx = 214
    for r in range(0, 36, 2):
        half = 24 - int(r*24/36)
        d.rectangle((tx + 24 - half, G - 4 - r - 2, tx + 24 + half, G - 4 - r), fill=tc if (r//6) % 2 else dark(tc, .85))
    d.rectangle((tx + 20, G - 22, tx + 28, G - 4), fill=(30, 22, 18))
    fx = 176
    d.rectangle((fx - 14, G - 6, fx + 14, G - 1), fill=(90, 56, 30)); d.rectangle((fx - 10, G - 10, fx + 10, G - 6), fill=(120, 74, 38))
    for k in range(5):
        fl = 8 + 6*abs(math.sin(t*9 + k*1.7)); ox = (k - 2)*5
        col = [(255, 80, 20), (255, 140, 30), (255, 210, 70)][k % 3]
        d.rectangle((fx + ox - 2, q(G - 10 - fl), fx + ox + 2, G - 10), fill=col)
    for k in range(4):
        ph = (t*0.9 + k/4) % 1; d.rectangle((q(fx + math.sin(k*3 + t*2)*10), q(G - 20 - ph*50), q(fx + math.sin(k*3 + t*2)*10) + 1, q(G - 20 - ph*50) + 1), fill=(255, 200, 80))
    # vaga-lumes (acima do chão, longe da cabeça do mascote)
    for k in range(7):
        bx = 120 + ((k*37) % 140) + math.sin(t*0.8 + k)*8; by = 110 + ((k*53) % 80) + math.cos(t*0.7 + k*2)*6
        if math.sin(t*2.2 + k*1.9) > 0.2: d.rectangle((q(bx), q(by), q(bx) + 1, q(by) + 1), fill=(220, 255, 120))
    scared = any(0 <= t - st < 0.9 for st in ctx['scares'])
    hop = 0
    for st in ctx['scares']:
        if 0 <= t - st < 0.9: hop = q(-abs(math.sin((t - st)*math.pi*3.3))*20)
    beat = t*th['bpm']/60
    spr = face_sprite(base, t, True if scared else talking)
    place(cv, d, spr, MX, G - 80 + hop + jumpoff(jump))
    # motosserra na mão do mascote: motor laranja, sabre cinza, corrente girando e vibração
    vib = 1 if int(t*30) % 2 else 0
    lx, ly = MX + 74, G - 48 + hop + vib
    d.rectangle((lx, ly - 2, lx + 16, ly + 12), fill=(230, 110, 20)); d.rectangle((lx + 2, ly, lx + 14, ly + 3), fill=(40, 40, 46))
    d.rectangle((lx + 4, ly - 6, lx + 12, ly - 2), fill=(40, 40, 46))
    d.rectangle((lx + 16, ly + 2, lx + 46, ly + 8), fill=(170, 175, 185)); d.rectangle((lx + 46, ly + 3, lx + 48, ly + 7), fill=(170, 175, 185))
    off = int(t*40) % 4
    for x in range(lx + 16 + off, lx + 46, 4):
        d.rectangle((x, ly + 1, x + 1, ly + 1), fill=(60, 60, 66)); d.rectangle((x, ly + 9, x + 1, ly + 9), fill=(60, 60, 66))
    for k in range(3):
        ph = (t*1.6 + k/3) % 1
        g = int(150 - ph*80); d.rectangle((q(lx - 2 - ph*10), q(ly - 6 - ph*22), q(lx - 2 - ph*10) + 2, q(ly - 6 - ph*22) + 2), fill=(g, g, g))
    if scared:
        d.rectangle((MX + 34, G - 120 + hop, MX + 38, G - 106 + hop), fill=(255, 220, 60)); d.rectangle((MX + 34, G - 102 + hop, MX + 38, G - 98 + hop), fill=(255, 220, 60))

KINDS = {'camp': (wrap(_camp_mascot), camp_setup), 'gentileza': (wrap(_gentil_mascot), gentil_setup), 'f1': (wrap(_f1_mascot), f1_setup), 'sparta': (wrap(_sparta_mascot), sparta_setup)}

def _title_times(ctx, names):
    out = []
    for s0, du, its in ctx['cards']:
        for i in its:
            if isinstance(i, Title) and i.text in names: out.append(i.start + 0.05*len(i.text) + 0.3)
    return out

# ---------- REPÚBLICA: bicorne, sabre no ritmo da marcha; bandeira provisória (EUA) vira a atual na tela 9 ----------
def rep_setup(ctx):
    n = len(ctx['cards']); ctx['flag_t'] = ctx['cards'][min(8, n-1)][0] + 0.6
    ctx['hits'] = _title_times(ctx, ('REPÚBLICA', 'BOATO!', 'CÓPIA DOS EUA'))
    for tt in ctx['hits']: ev('horn', tt)
    ev('horn', ctx['flag_t']); ev('applause', ctx['flag_t'] + 0.2); ctx['hits'].append(ctx['flag_t'])
    P = 60/100*2; k = 0
    while k*P < ctx['total'] - 1: ev('drum', k*P, k=k); k += 1

def _rep_flag(d, fx, fy, t, new):
    W_, H_ = 52, 34
    for cx in range(0, W_, 2):
        wv = q(math.sin(t*5 - cx*0.18)*3*(cx/W_))
        for cy in range(0, H_, 2):
            if not new:
                if cx < 22 and cy < 18: col = (255, 255, 255) if (cx % 6 == 2 and cy % 6 == 2) else (20, 50, 140)
                else: col = (0, 150, 60) if int(cy*13/H_) % 2 == 0 else (250, 215, 0)
            else:
                ux, uy = (cx - W_/2)/(W_/2), (cy - H_/2)/(H_/2)
                col = (0, 150, 60)
                if abs(ux)*0.95 + abs(uy)*0.95 < 0.95: col = (250, 215, 0)
                r = math.hypot(ux*W_/2, uy*H_/2)
                if r < 10: col = (20, 50, 140)
                if r < 10 and abs((cy - H_/2) + (cx - W_/2)*0.18) < 2: col = (255, 255, 255)
            d.rectangle((fx + cx, fy + cy + wv, fx + cx + 1, fy + cy + wv + 1), fill=col)

def _rep_mascot(cv, d, base, th, t, talking, jump, ci, ctx, md=None):
    px = 214; d.rectangle((px, G - 132, px + 3, G), fill=(200, 200, 210)); d.rectangle((px - 1, G - 136, px + 4, G - 132), fill=(230, 190, 60))
    new = t >= ctx['flag_t']
    _rep_flag(d, px + 4, G - 130, t, new)
    if new and t - ctx['flag_t'] < 0.4:
        a = 1 - (t - ctx['flag_t'])/0.4
        for k in range(10):
            ang = k*0.63; r = 30*(1-a) + 6
            d.rectangle((q(px + 30 + math.cos(ang)*r), q(G - 113 + math.sin(ang)*r), q(px + 30 + math.cos(ang)*r) + 3, q(G - 113 + math.sin(ang)*r) + 3), fill=(255, 230, 120))
    beat = t*th['bpm']/60; step = int(beat) % 2
    hop = 0; raise_ = False
    for ht in ctx['hits']:
        if 0 <= t - ht < 1.0: hop = q(-abs(math.sin((t - ht)*math.pi*3))*18); raise_ = True
    spr = face_sprite(base, t, True if raise_ else talking)
    y0 = G - 80 + hop + jumpoff(jump) + (2 if step else 0)
    place(cv, d, spr, MX, y0)
    hx, hy = MX + 74, y0 + 50
    d.rectangle((hx - 2, hy - 2, hx + 8, hy + 4), fill=(230, 190, 60))
    if raise_:
        for k in range(14): d.rectangle((hx + 2, hy - 6 - k*4, hx + 5, hy - 2 - k*4), fill=(210, 215, 225))
        d.rectangle((hx + 2, hy - 64, hx + 5, hy - 58), fill=(255, 255, 255))
    else:
        for k in range(10): d.rectangle((hx + 6 + k*3, hy + 4 + k*3, hx + 9 + k*3, hy + 7 + k*3), fill=(210, 215, 225))

# ---------- XBOX: headset, controle Duke com botões piscando, TV de tubo com o X verde; HALO na tela ----------
def xbox_setup(ctx):
    ev('boot', 0.2)
    ctx['halo'] = _title_times(ctx, ('HALO',)); ctx['hits'] = _title_times(ctx, ('XBOX', 'HALO'))
    for tt in ctx['hits']: ev('ding', tt)
    for tt in ctx['halo']: ev('applause', tt + 0.1)
    P = 60/112; k = 0
    while k*P < ctx['total'] - 1:
        if k % 2 == 0: ev('blip', k*P, k=k//2)
        k += 1

def _xbox_mascot(cv, d, base, th, t, talking, jump, ci, ctx, md=None):
    G_ = (120, 220, 60)
    tx, ty, tw, th_ = 168, G - 78, 86, 70
    d.rectangle((tx, ty, tx + tw, ty + th_), fill=(52, 52, 60)); d.rectangle((tx + 4, ty + th_, tx + tw - 4, ty + th_ + 4), fill=(30, 30, 36))
    d.rectangle((tx + tw - 14, ty + 10, tx + tw - 6, ty + 14), fill=(90, 90, 100)); d.rectangle((tx + tw - 14, ty + 20, tx + tw - 6, ty + 24), fill=(90, 90, 100))
    sx, sy, sw, sh = tx + 6, ty + 6, tw - 26, th_ - 12
    halo = any(0 <= t - h < 3.0 for h in ctx['halo'])
    beat = t*th['bpm']/60; pulse = 0.6 + 0.4*abs(math.sin(beat*math.pi))
    d.rectangle((sx, sy, sx + sw, sy + sh), fill=(10, 24, 12))
    for yy in range(sy, sy + sh, 4): d.rectangle((sx, yy, sx + sw, yy), fill=(18, 40, 20))
    cx_, cy_ = sx + sw//2, sy + sh//2
    if halo:
        for a in range(0, 360, 8):
            r = math.radians(a); px_, py_ = cx_ + math.cos(r)*22, cy_ + math.sin(r)*8
            col = (200, 230, 255) if math.sin(r) < 0 else (120, 170, 230)
            d.rectangle((q(px_), q(py_), q(px_) + 2, q(py_) + 2), fill=col)
        d.rectangle((cx_ - 3, cy_ - 3, cx_ + 3, cy_ + 3), fill=(90, 130, 220))
    else:
        c = lerp((40, 90, 30), G_, pulse)
        for k in range(-10, 11, 2):
            d.rectangle((cx_ + k - 1, cy_ + k - 1, cx_ + k + 2, cy_ + k + 2), fill=c); d.rectangle((cx_ + k - 1, cy_ - k - 1, cx_ + k + 2, cy_ - k + 2), fill=c)
    hop = 0
    for h in ctx['hits']:
        if 0 <= t - h < 0.9: hop = q(-abs(math.sin((t - h)*math.pi*3.3))*20)
    spr = face_sprite(base, t, talking)
    y0 = G - 80 + hop + jumpoff(jump)
    place(cv, d, spr, MX, y0)
    bx, by = MX + 46, y0 + 52
    d.rectangle((bx, by, bx + 46, by + 20), fill=(30, 30, 34)); d.rectangle((bx - 4, by + 6, bx + 4, by + 26), fill=(30, 30, 34)); d.rectangle((bx + 42, by + 6, bx + 50, by + 26), fill=(30, 30, 34))
    d.rectangle((bx + 19, by + 6, bx + 27, by + 14), fill=lerp((60, 110, 40), G_, pulse))
    d.rectangle((bx + 5, by + 6, bx + 11, by + 12), fill=(70, 70, 80))
    btn = int(beat*2) % 4
    for j, (ox, oy, col) in enumerate(((34, 4, (250, 210, 40)), (30, 9, (40, 110, 230)), (38, 9, (220, 40, 40)), (34, 13, (60, 190, 60)))):
        c = light(col, .5) if j == btn else dark(col, .8)
        d.rectangle((bx + ox, by + oy, bx + ox + 3, by + oy + 3), fill=c)

# ---------- FLAMENGO: faixa e barco azul e ouro que viram rubro-negro (tela 7); remo no ritmo; tempestade na tela 3 ----------
def fla_setup(ctx):
    n = len(ctx['cards'])
    ctx['red_t'] = ctx['cards'][min(6, n-1)][0] + 0.6
    s2 = ctx['cards'][min(2, n-1)]; ctx['storm'] = (s2[0], s2[0] + s2[1])
    s3 = ctx['cards'][min(3, n-1)]; ctx['gone'] = (s3[0], s3[0] + s3[1]*0.45)
    ctx['hits'] = _title_times(ctx, ('FLAMENGO',)) + [ctx['red_t']]
    for tt in ctx['hits']: ev('whistle', tt); ev('applause', tt + 0.15)
    ev('thunder', ctx['storm'][0] + 0.1); ev('thunder', ctx['storm'][0] + 3.5)
    P = 1.6; k = 0
    while k*P < ctx['total'] - 1: ev('splash', k*P + 0.55); k += 1

def _fla_cols(t, ctx):
    return ((200, 20, 30), (20, 20, 24)) if t >= ctx['red_t'] else ((30, 80, 200), (240, 200, 40))

def _fla_mascot(cv, d, base, th, t, talking, jump, ci, ctx, md=None):
    c1, c2 = _fla_cols(t, ctx)
    storm = ctx['storm'][0] <= t < ctx['storm'][1]
    for x in range(96, LW, 2):
        h = q(2 + math.sin(t*(4 if not storm else 9) + x*0.12)*(2 if not storm else 4))
        d.rectangle((x, G - 8 - h, x + 1, G + 10), fill=(36, 100, 180))
        if (x + int(t*30)) % 22 < 4: d.rectangle((x, G - 8 - h, x + 1, G - 7 - h), fill=(200, 230, 255))
    gone = ctx['gone'][0] <= t < ctx['gone'][1]
    stroke = (t % 1.6)/1.6
    if not gone:
        slide = 0
        if ctx['gone'][1] <= t < ctx['gone'][1] + 1.0: slide = q((1 - (t - ctx['gone'][1]))*120)
        tilt = math.sin(t*(2.2 if not storm else 6))*(2 if not storm else 6)
        bx, by = 150 + slide, G - 16
        for i in range(0, 96, 2):
            yo = q(tilt*(i - 48)/48)
            dep = 16 - (abs(i - 48)**2)//190
            top = by + yo - 4 + (abs(i - 48)//16)
            col = c1 if (i//8) % 2 == 0 else c2
            d.rectangle((bx + i, top, bx + i + 1, top + dep), fill=col)
            d.rectangle((bx + i, top, bx + i + 1, top + 1), fill=(120, 80, 40))
        for k, ox in enumerate((26, 60)):
            a = math.sin(stroke*2*math.pi + k)*0.8
            x0, y0_ = bx + ox, by + q(tilt*(ox - 48)/48)
            for j in range(10): d.rectangle((q(x0 - j*2*math.cos(a)), q(y0_ + j*2*math.sin(a) + j), q(x0 - j*2*math.cos(a)) + 1, q(y0_ + j*2*math.sin(a) + j) + 1), fill=(150, 100, 50))
    if storm:
        r = random.Random(int(t*12))
        for _ in range(70):
            x = r.randrange(0, LW); y = r.randrange(0, G)
            d.rectangle((x, y, x + 1, y + 10), fill=(110, 130, 175))
        if (t - ctx['storm'][0]) % 3.4 < 0.12 and md is not None:
            md.rectangle((0, 0, CW, 80), fill=(255, 255, 255))
    hop = 0
    for h in ctx['hits']:
        if 0 <= t - h < 1.0: hop = q(-abs(math.sin((t - h)*math.pi*3.3))*20)
    spr = face_sprite(base, t, talking)
    y0 = G - 80 + hop + jumpoff(jump)
    place(cv, d, spr, MX, y0)
    for i in range(0, 56, 8):
        d.rectangle((MX + 10 + i, y0 + 26, MX + 17 + i, y0 + 32), fill=c1 if (i//8) % 2 == 0 else c2)
    a = math.sin(stroke*2*math.pi)*0.6 + 0.9
    hx, hy = MX + 74, y0 + 48
    for j in range(22):
        d.rectangle((q(hx + j*2*math.cos(a)), q(hy + j*2*math.sin(a)), q(hx + j*2*math.cos(a)) + 2, q(hy + j*2*math.sin(a)) + 2), fill=(160, 110, 55))
    ex, ey = hx + 44*math.cos(a), hy + 44*math.sin(a)
    d.rectangle((q(ex) - 3, q(ey) - 3, q(ex) + 5, q(ey) + 9), fill=(130, 85, 40))

KINDS.update({'republica': (wrap(_rep_mascot), rep_setup), 'xbox': (wrap(_xbox_mascot), xbox_setup), 'flamengo': (wrap(_fla_mascot), fla_setup)})

# ---------- CINEMA (16/11): chapéu de mago genérico, varinha com faíscas, balde de pipoca estourando ----------
def cine_setup(ctx):
    ctx['hits'] = _title_times(ctx, ('HARRY POTTER', 'RECORDE!'))
    for tt in ctx['hits']: ev('chime', tt); ev('applause', tt + 0.15)
    P = 60/100; k = 0
    while k*P < ctx['total'] - 1:
        if k % 2 == 1: ev('tick', k*P)
        k += 1

def _cine_mascot(cv, d, base, th, t, talking, jump, ci, ctx, md=None):
    beat = t*th['bpm']/60
    # tela de cinema ao fundo com feixe do projetor
    sx0, sy0 = 150, G - 86
    d.rectangle((sx0 - 3, sy0 - 3, sx0 + 103, sy0 + 61), fill=(60, 20, 30))
    d.rectangle((sx0, sy0, sx0 + 100, sy0 + 58), fill=(235, 232, 220))
    fl = int(t*12) % 3
    for yy in range(sy0 + 4, sy0 + 56, 6):
        d.rectangle((sx0 + 6, yy, sx0 + 94, yy + 1), fill=(220 - fl*6, 216 - fl*6, 200 - fl*6))
    # balde de pipoca
    bx, by = 206, G - 30
    for i in range(0, 26, 2):
        d.rectangle((bx + i, by, bx + i + 1, by + 30), fill=(220, 30, 40) if (i//4) % 2 == 0 else (250, 245, 240))
    for i in range(7):
        d.rectangle((bx + 2 + i*3, by - 4 - (i % 3), bx + 6 + i*3, by), fill=(255, 240, 180))
    ph = beat % 1
    if ph < 0.5:
        for j in range(3):
            px_ = bx + 6 + j*7; py_ = by - 6 - q(math.sin(ph*2*math.pi)*14) - j*3
            d.rectangle((px_, py_, px_ + 3, py_ + 3), fill=(255, 245, 200))
    hop = 0; burst = None
    for h in ctx['hits']:
        if 0 <= t - h < 1.0: hop = q(-abs(math.sin((t - h)*math.pi*3.2))*18); burst = t - h
    spr = face_sprite(base, t, talking)
    y0 = G - 80 + hop + jumpoff(jump)
    place(cv, d, spr, MX, y0)
    # varinha
    sw = math.sin(beat*math.pi)*0.5 - 0.7 if burst is None else -1.3
    hx, hy = MX + 74, y0 + 50
    tipx, tipy = hx, hy
    for k in range(12):
        tipx = hx + q(math.cos(sw)*k*2.4); tipy = hy + q(math.sin(sw)*k*2.4)
        d.rectangle((tipx, tipy, tipx + 2, tipy + 2), fill=(110, 70, 40))
    tw = 2 + int(t*10) % 2
    d.rectangle((tipx - tw, tipy, tipx + 2 + tw, tipy + 2), fill=(255, 240, 150)); d.rectangle((tipx, tipy - tw, tipx + 2, tipy + 2 + tw), fill=(255, 240, 150))
    if burst is not None:
        rr = random.Random(int(burst*20))
        for _ in range(16):
            a = rr.uniform(0, 2*math.pi); dist = burst*60*rr.uniform(.5, 1)
            col = rr.choice(((255, 220, 80), (190, 140, 255), (255, 255, 255)))
            d.rectangle((q(tipx + math.cos(a)*dist), q(tipy + math.sin(a)*dist), q(tipx + math.cos(a)*dist) + 2, q(tipy + math.sin(a)*dist) + 2), fill=col)

# ---------- VACINA (1904): chapéu-coco e bigode; bonde que vira nos protestos; chifres na "cara de vaca" ----------
def vac_setup(ctx):
    n = len(ctx['cards'])
    c4 = ctx['cards'][min(4, n-1)]; ctx['cow'] = (c4[0] + 1.2, c4[0] + c4[1])
    c5 = ctx['cards'][min(5, n-1)]; ctx['tip_t'] = c5[0] + 1.0
    c8 = ctx['cards'][min(8, n-1)]; ctx['up_t'] = c8[0]
    c3 = ctx['cards'][min(3, n-1)]; ctx['paper'] = (c3[0], c3[0] + c3[1])
    ctx['hits'] = _title_times(ctx, ('VACINA', 'CARA DE VACA?'))
    for tt in ctx['hits']: ev('ding', tt)
    ev('moo', ctx['cow'][0] - 0.2)
    ev('clank', ctx['tip_t'] + 0.45); ev('thud', ctx['tip_t'] + 0.5); ev('crackle', ctx['tip_t'] + 0.6); ev('crackle', ctx['tip_t'] + 3.2)
    P = 60/96*2; k = 0
    while k*P < ctx['total'] - 1: ev('drum', k*P, k=k); k += 1

def _bonde(d, bx, by):
    yl, gr = (225, 180, 50), (40, 100, 60)
    d.rectangle((bx, by - 34, bx + 80, by - 6), fill=yl); d.rectangle((bx - 2, by - 38, bx + 82, by - 34), fill=gr)
    for wx in range(bx + 6, bx + 74, 14): d.rectangle((wx, by - 30, wx + 9, by - 20), fill=(150, 190, 210))
    d.rectangle((bx, by - 10, bx + 80, by - 6), fill=gr)
    d.rectangle((bx + 38, by - 52, bx + 40, by - 38), fill=(60, 60, 60))
    for wx in (bx + 12, bx + 60): d.rectangle((wx, by - 6, wx + 8, by + 2), fill=(40, 40, 40))

def _vac_mascot(cv, d, base, th, t, talking, jump, ci, ctx, md=None):
    # poste de lampião
    lx = 136; d.rectangle((lx, G - 100, lx + 3, G), fill=(40, 40, 46)); d.rectangle((lx - 5, G - 112, lx + 8, G - 100), fill=(40, 40, 46))
    lit = not (ctx['tip_t'] <= t < ctx['up_t'])
    d.rectangle((lx - 3, G - 110, lx + 6, G - 102), fill=(255, 220, 120) if lit else (70, 70, 70))
    # bonde: em pé, tombado durante a revolta, em pé de novo depois
    tipped = ctx['tip_t'] <= t < ctx['up_t']
    lay = Image.new('RGBA', (120, 80), (0, 0, 0, 0)); ld = ImageDraw.Draw(lay); _bonde(ld, 18, 70)
    if tipped:
        a = min(1, (t - ctx['tip_t'])/0.5)
        lay = lay.rotate(-180*a*a, resample=Image.NEAREST, center=(58, 52))
    cv.alpha_composite(lay, (150, G - 70))
    if tipped and t - ctx['tip_t'] > 0.5:
        r = random.Random(int(t*10))
        for _ in range(14):
            sx_ = 150 + r.randrange(40, 115); sy_ = G - 40 - r.randrange(0, 70) - int((t*30) % 20)
            d.rectangle((sx_, sy_, sx_ + 5, sy_ + 5), fill=(120, 115, 110))
        for k in range(6):
            fx_ = 200 + k*6; fh = 6 + int(abs(math.sin(t*9 + k))*10)
            d.rectangle((fx_, G - fh, fx_ + 4, G), fill=(255, 140, 30) if k % 2 else (255, 210, 60))
    hop = 0
    for h in ctx['hits']:
        if 0 <= t - h < 0.9: hop = q(-abs(math.sin((t - h)*math.pi*3.3))*18)
    beat = t*th['bpm']/60
    spr = face_sprite(base, t, talking)
    y0 = G - 80 + hop + jumpoff(jump) + (2 if int(beat) % 2 else 0)
    place(cv, d, spr, MX, y0)
    if ctx['cow'][0] <= t < ctx['cow'][1]:
        for hx in (MX + 16, MX + 60):
            d.rectangle((hx, y0 - 14, hx + 5, y0 + 4), fill=(240, 235, 220)); d.rectangle((hx + (-5 if hx < MX + 40 else 5), y0 - 20, hx + 5 + (-5 if hx < MX + 40 else 5), y0 - 12), fill=(240, 235, 220))
        for sx_, sy_ in ((MX + 14, y0 + 30), (MX + 50, y0 + 60), (MX + 24, y0 + 66)):
            d.rectangle((sx_, sy_, sx_ + 9, sy_ + 6), fill=(30, 30, 30))
    if ctx['paper'][0] <= t < ctx['paper'][1]:
        px_, py_ = MX + 70, y0 + 34
        d.rectangle((px_, py_, px_ + 30, py_ + 36), fill=(235, 228, 205)); d.rectangle((px_ + 3, py_ + 3, px_ + 27, py_ + 8), fill=(40, 40, 40))
        for yy in range(py_ + 12, py_ + 34, 4): d.rectangle((px_ + 3, yy, px_ + 27, yy + 1), fill=(120, 115, 105))

# ---------- BOIADEIRA: chapéu country, laço girando, cerca e vaquinha; estouro de confete nos títulos ----------
def boi_setup(ctx):
    n = len(ctx['cards'])
    ctx['hits'] = _title_times(ctx, ('ANA CASTELA', 'VIRALIZOU!', 'BOIADEIRA'))
    c7 = ctx['cards'][min(7, n-1)]; ctx['pop'] = (c7[0] + 0.4, c7[0] + c7[1])
    for tt in ctx['hits']: ev('ding', tt); ev('applause', tt + 0.15)
    c2 = ctx['cards'][min(2, n-1)]; ev('moo', c2[0] + 0.8)
    k = 0
    while ctx['pop'][0] + k*0.45 < ctx['pop'][1]: ev('pop', ctx['pop'][0] + k*0.45); k += 1
    P = 60/104; k = 0
    while k*P < ctx['total'] - 1: ev('tap', k*P); k += 1

def _boi_mascot(cv, d, base, th, t, talking, jump, ci, ctx, md=None):
    beat = t*th['bpm']/60
    wd = (150, 100, 55)
    for px_ in range(130, LW, 34): d.rectangle((px_, G - 34, px_ + 5, G), fill=wd)
    for yy in (G - 28, G - 14): d.rectangle((130, yy, LW, yy + 3), fill=light(wd, .15))
    # vaquinha
    cx_, cy_ = 190, G - 52 + (1 if int(beat) % 2 else 0)
    d.rectangle((cx_, cy_, cx_ + 44, cy_ + 24), fill=(250, 250, 245))
    for sx_, sy_, w_, h_ in ((cx_ + 6, cy_ + 4, 12, 9), (cx_ + 26, cy_ + 12, 10, 8)): d.rectangle((sx_, sy_, sx_ + w_, sy_ + h_), fill=(30, 30, 30))
    hd = cx_ - 14; d.rectangle((hd, cy_ - 6, hd + 16, cy_ + 12), fill=(250, 250, 245)); d.rectangle((hd, cy_ + 6, hd + 16, cy_ + 12), fill=(240, 170, 180))
    d.rectangle((hd + 3, cy_ - 1, hd + 5, cy_ + 1), fill=(20, 20, 20)); d.rectangle((hd + 11, cy_ - 1, hd + 13, cy_ + 1), fill=(20, 20, 20))
    d.rectangle((hd - 2, cy_ - 10, hd + 1, cy_ - 6), fill=(230, 220, 190)); d.rectangle((hd + 15, cy_ - 10, hd + 18, cy_ - 6), fill=(230, 220, 190))
    for lx_ in (cx_ + 4, cx_ + 14, cx_ + 30, cx_ + 38): d.rectangle((lx_, cy_ + 24, lx_ + 3, G - 2), fill=(250, 250, 245))
    hop = 0; burst = None
    for h in ctx['hits']:
        if 0 <= t - h < 1.0: hop = q(-abs(math.sin((t - h)*math.pi*3.2))*18); burst = t - h
    spr = face_sprite(base, t, talking)
    y0 = G - 80 + hop + jumpoff(jump)
    place(cv, d, spr, MX, y0)
    # laço girando sobre a cabeça
    hx, hy = MX + 76, y0 + 46
    ang = t*2*math.pi*1.3
    lcx, lcy = MX + 50 + q(math.cos(ang)*6), y0 - 34
    for k in range(10): d.rectangle((q(hx - (hx - lcx)*k/10), q(hy - (hy - lcy)*k/10), q(hx - (hx - lcx)*k/10) + 1, q(hy - (hy - lcy)*k/10) + 1), fill=(200, 160, 90))
    for a in range(0, 360, 12):
        r = math.radians(a) + ang
        d.rectangle((q(lcx + math.cos(r)*26), q(lcy + math.sin(r)*7), q(lcx + math.cos(r)*26) + 2, q(lcy + math.sin(r)*7) + 2), fill=(200, 160, 90))
    pop = ctx['pop'][0] <= t < ctx['pop'][1]
    if burst is not None or pop:
        u = burst if burst is not None else ((t - ctx['pop'][0]) % 0.45)
        rr = random.Random(int((t if burst is None else burst)*7))
        ox, oy = (lcx, lcy) if burst is not None else (rr.randrange(140, 260), rr.randrange(40, 120))
        for _ in range(18):
            a = rr.uniform(0, 2*math.pi); dist = u*70*rr.uniform(.4, 1)
            col = rr.choice(((240, 110, 170), (255, 220, 80), (255, 255, 255), (120, 200, 255)))
            d.rectangle((q(ox + math.cos(a)*dist), q(oy + math.sin(a)*dist), q(ox + math.cos(a)*dist) + 3, q(oy + math.sin(a)*dist) + 3), fill=col)

KINDS.update({'cinema': (wrap(_cine_mascot), cine_setup), 'vacina': (wrap(_vac_mascot), vac_setup), 'boiadeira': (wrap(_boi_mascot), boi_setup)})

# ---------- APAGAO (boato): postes que apagam um de cada vez (regional) e voltam; nunca todos juntos ----------
def apa_setup(ctx):
    n = len(ctx['cards'])
    ctx['hits'] = _title_times(ctx, ('APAGÃO', 'CADA PAÍS'))
    for tt in ctx['hits']: ev('ding', tt)
    c7 = ctx['cards'][min(7, n-1)]; ctx['reg'] = (c7[0], c7[0] + c7[1])
    P = 60/100*2; k = 0
    while k*P < ctx['total'] - 1: ev('drum', k*P, k=k); k += 1
    t = 1.0
    while t < ctx['total'] - 1: ev('tick', t); t += 1.4

def _apa_off(t, i, ctx):
    if ctx['reg'][0] <= t < ctx['reg'][1]: return i < 2
    return int(t/1.4) % 6 == i + 1

def _apa_mascot(cv, d, base, th, t, talking, jump, ci, ctx, md=None):
    xs = (146, 262 - 90, 206, 238)
    ov = Image.new('RGBA', (LW, LH), (0, 0, 0, 0)); od = ImageDraw.Draw(ov)
    for i, lx in enumerate(xs):
        d.rectangle((lx, G - 88, lx + 3, G), fill=(40, 40, 50)); d.rectangle((lx - 4, G - 94, lx + 8, G - 88), fill=(40, 40, 50))
        off = _apa_off(t, i, ctx)
        d.rectangle((lx - 2, G - 90, lx + 6, G - 86), fill=(60, 60, 66) if off else (255, 225, 120))
        if not off:
            od.polygon([(lx, G - 86), (lx + 3, G - 86), (lx + 20, G), (lx - 17, G)], fill=(255, 225, 120, 30))
        else:
            for k in range(3): d.rectangle((lx + k*3 - 2, G - 100 - k*4 - int(t*8) % 4, lx + k*3, G - 98 - k*4 - int(t*8) % 4), fill=(110, 110, 120))
    hop = 0
    for h in ctx['hits']:
        if 0 <= t - h < 0.9: hop = q(-abs(math.sin((t - h)*math.pi*3.3))*18)
    beat = t*th['bpm']/60
    spr = face_sprite(base, t, talking)
    y0 = G - 80 + hop + jumpoff(jump) + (2 if int(beat) % 2 else 0)
    place(cv, d, spr, MX, y0)
    # capacete ja esta no sprite; lanterna na mao
    fx, fy = MX + 74, y0 + 46
    d.rectangle((fx, fy, fx + 12, fy + 6), fill=(70, 70, 80)); d.rectangle((fx + 12, fy - 1, fx + 15, fy + 7), fill=(255, 240, 150))
    od.polygon([(fx + 15, fy + 3), (fx + 70, fy - 14), (fx + 70, fy + 20)], fill=(255, 240, 150, 40))
    cv.alpha_composite(ov)

# ---------- CENARIO (e se o mundo apagasse): lanterna de cabeca, geladeira que estraga, celular sem sinal ----------
def cen_setup(ctx):
    n = len(ctx['cards'])
    ctx['hits'] = _title_times(ctx, ('APAGÃO', 'ESTRAGOU!'))
    for tt in ctx['hits']: ev('ding', tt)
    ctx['c2'] = ctx['cards'][min(2, n-1)]; c5 = ctx['cards'][min(5, n-1)]; ctx['c5'] = c5
    ev('thud', c5[0] + 0.5)
    for k in range(4): ev('tick', ctx['c2'][0] + 0.6 + k*(ctx['c2'][1] - 1.0)/4)
    P = 60/84*2; k = 0
    while k*P < ctx['total'] - 1: ev('drum', k*P, k=k); k += 1

def _cen_mascot(cv, d, base, th, t, talking, jump, ci, ctx, md=None):
    ov = Image.new('RGBA', (LW, LH), (0, 0, 0, 0)); od = ImageDraw.Draw(ov)
    # celular
    px_, py_ = 150, G - 46
    d.rectangle((px_, py_, px_ + 22, py_ + 38), fill=(30, 30, 36)); d.rectangle((px_ + 2, py_ + 3, px_ + 20, py_ + 35), fill=(120, 180, 230) if t < ctx['c2'][0] else (60, 70, 90))
    c2s, c2d = ctx['c2'][0], ctx['c2'][1]
    bars = 3 if t < c2s else max(0, 3 - int((t - c2s)/c2d*4))
    for b in range(3):
        d.rectangle((px_ + 5 + b*5, py_ + 14 - b*3, px_ + 8 + b*5, py_ + 18), fill=(255, 255, 255) if b < bars else (70, 70, 80))
    if bars == 0:
        for k in range(8): d.rectangle((px_ + 6 + k, py_ + 24 + k, px_ + 8 + k, py_ + 26 + k), fill=(235, 70, 60)); d.rectangle((px_ + 14 - k, py_ + 24 + k, px_ + 16 - k, py_ + 26 + k), fill=(235, 70, 60))
    # geladeira
    fx, fy = 200, G - 78
    d.rectangle((fx, fy, fx + 38, G), fill=(225, 228, 236)); d.rectangle((fx, fy + 28, fx + 38, fy + 30), fill=(150, 155, 170))
    d.rectangle((fx + 31, fy + 8, fx + 33, fy + 20), fill=(120, 125, 140)); d.rectangle((fx + 31, fy + 38, fx + 33, fy + 52), fill=(120, 125, 140))
    led = t >= ctx['c5'][0] + 0.2 or int(t*2) % 2 == 0
    d.rectangle((fx + 4, fy + 4, fx + 7, fy + 7), fill=(60, 60, 60) if t >= ctx['c2'][0] else (80, 220, 120))
    if t >= ctx['c5'][0] + 0.5:
        d.rectangle((fx + 2, fy + 32, fx + 28, fy + 74), fill=(200, 205, 215))
        u = min(1, (t - ctx['c5'][0] - 0.5)/2.5)
        for k, (cx_, cy_) in enumerate(((fx + 5, fy + 38), (fx + 15, fy + 38), (fx + 5, fy + 54), (fx + 15, fy + 54), (fx + 9, fy + 66))):
            col = (220, int(70 + 130*(1 - u)), 70) if k % 2 == 0 else (int(240 - 140*u), int(220 - 40*u), int(90 - 20*u))
            d.rectangle((cx_, cy_, cx_ + 7, cy_ + 9), fill=col)
        for k in range(5):
            wy = fy + 24 - ((t*14 + k*9) % 26)
            d.rectangle((fx + 6 + k*6 + int(math.sin(t*5 + k)*2), wy, fx + 8 + k*6 + int(math.sin(t*5 + k)*2), wy + 3), fill=(120, 180, 70))
    hop = 0
    for h in ctx['hits']:
        if 0 <= t - h < 0.9: hop = q(-abs(math.sin((t - h)*math.pi*3.3))*16)
    beat = t*th['bpm']/60
    y0 = G - 80 + hop + jumpoff(jump) + (2 if int(beat) % 2 else 0)
    spr = face_sprite(base, t, talking)
    place(cv, d, spr, MX, y0)
    od.polygon([(MX + 64, y0 + 6), (MX + 200, y0 - 24), (MX + 200, y0 + 56)], fill=(255, 240, 150, 34))
    od.polygon([(MX + 64, y0 + 6), (MX + 130, y0 - 6), (MX + 130, y0 + 26)], fill=(255, 240, 150, 40))
    cv.alpha_composite(ov)

# ---------- COVID (1o caso): oculos de pesquisa, calendario que marca as datas e particulas flutuando ----------
CAL = [('17', 'NOV', '2019')]*4 + [('01', 'DEZ', '2019'), ('08', 'DEZ', '2019'), ('05', 'JAN', '2020'), ('11', 'FEV', '2020'), ('17', 'NOV', '2019'), ('17', 'NOV', '2019')]
def _cal_at(ci, frac):
    ci = min(ci, len(CAL) - 1)
    if ci == 5 and frac > 0.5: return ('12', 'DEZ', '2019')
    if ci == 7 and frac > 0.5: return ('11', 'MAR', '2020')
    return CAL[ci]

def cov_setup(ctx):
    n = len(ctx['cards'])
    ctx['hits'] = _title_times(ctx, ('COVID', 'SEM CONFIRMAÇÃO'))
    for tt in ctx['hits']: ev('ding', tt)
    for i, (s0, du, its) in enumerate(ctx['cards']):
        if i > 0 and (CAL[min(i, 9)] != CAL[min(i-1, 9)] or i in (5, 7)): ev('tick', s0 + 0.15)
    for i in (5, 7):
        s0, du, _ = ctx['cards'][min(i, n-1)]; ev('tick', s0 + du*0.5)
    P = 60/88*2; k = 0
    while k*P < ctx['total'] - 1: ev('drum', k*P, k=k); k += 1

def _cov_mascot(cv, d, base, th, t, talking, jump, ci, ctx, md=None):
    s0, du, _ = ctx['cards'][ci]
    dd, mm, yy = _cal_at(ci, (t - s0)/max(du, 0.1))
    cx0, cy0 = 176, G - 104
    d.rectangle((cx0, cy0, cx0 + 64, cy0 + 70), fill=(246, 246, 240)); d.rectangle((cx0, cy0, cx0 + 64, cy0 + 16), fill=(205, 60, 60))
    d.rectangle((cx0 + 12, cy0 - 5, cx0 + 15, cy0 + 3), fill=(60, 60, 70)); d.rectangle((cx0 + 48, cy0 - 5, cx0 + 51, cy0 + 3), fill=(60, 60, 70))
    f1 = font(PS2, 8); f2 = font(PS2, 22); f3 = font(PS2, 8)
    d.text((cx0 + 32 - f1.getlength(mm)/2, cy0 + 4), mm, font=f1, fill=(255, 255, 255))
    d.text((cx0 + 32 - f2.getlength(dd)/2, cy0 + 24), dd, font=f2, fill=(40, 40, 50))
    d.text((cx0 + 32 - f3.getlength(yy)/2, cy0 + 56), yy, font=f3, fill=(120, 120, 130))
    # particulas flutuando (fundo)
    for k in range(6):
        vx = 118 + (k*37) % 140 + int(math.sin(t*0.9 + k*1.7)*6); vy = G - 150 + (k*23) % 70 + int(math.cos(t*0.7 + k)*5)
        c_ = (110, 130, 150)
        d.rectangle((vx, vy, vx + 7, vy + 7), fill=c_); d.rectangle((vx + 2, vy - 2, vx + 5, vy - 1), fill=c_); d.rectangle((vx + 2, vy + 8, vx + 5, vy + 9), fill=c_)
        d.rectangle((vx - 2, vy + 2, vx - 1, vy + 5), fill=c_); d.rectangle((vx + 8, vy + 2, vx + 9, vy + 5), fill=c_)
    hop = 0
    for h in ctx['hits']:
        if 0 <= t - h < 0.9: hop = q(-abs(math.sin((t - h)*math.pi*3.3))*16)
    beat = t*th['bpm']/60
    spr = face_sprite(base, t, talking)
    y0 = G - 80 + hop + jumpoff(jump) + (2 if int(beat) % 2 else 0)
    place(cv, d, spr, MX, y0)
    # prancheta
    bx, by = MX + 70, y0 + 40
    d.rectangle((bx, by, bx + 24, by + 32), fill=(150, 110, 70)); d.rectangle((bx + 2, by + 3, bx + 22, by + 30), fill=(245, 245, 235)); d.rectangle((bx + 8, by - 2, bx + 16, by + 2), fill=(120, 120, 130))
    for yy_ in range(by + 8, by + 28, 5): d.rectangle((bx + 5, yy_, bx + 19, yy_ + 1), fill=(130, 130, 140))

KINDS.update({'apagao': (wrap(_apa_mascot), apa_setup), 'cenario': (wrap(_cen_mascot), cen_setup), 'covid': (wrap(_cov_mascot), cov_setup)})

# ---------- 18/11: BLOCOS (pixel genérico), STEAMBOAT (P&B), FIAT ----------
def blo_setup(ctx):
    ctx['hits'] = _title_times(ctx, ('MINECRAFT', 'VERSÃO 1.0'))
    for tt in ctx['hits']: ev('ding', tt)
    for i, (s0, du, _) in enumerate(ctx['cards']):
        if i > 0: ev('clank', s0 + 0.2)
    P = 60/108*2; k = 0
    while k*P < ctx['total'] - 1: ev('drum', k*P, k=k); k += 1

def _blo_mascot(cv, d, base, th, t, talking, jump, ci, ctx, md=None):
    beat = t*th['bpm']/60
    n = min(ci + 1, 10)
    pal = [(110, 80, 50), (120, 120, 126), (90, 170, 80), (80, 200, 220)]
    for r in range(4):
        for c in range(5):
            if (r*5 + c) < n*2:
                bx, by = 150 + c*18, G - 18 - r*18
                col = pal[(r + c) % 4]
                d.rectangle((bx, by, bx + 17, by + 17), fill=dark(col, .75)); d.rectangle((bx + 1, by + 1, bx + 16, by + 16), fill=col)
                d.rectangle((bx + 3, by + 3, bx + 7, by + 7), fill=light(col, .25))
    hop = 0
    for h in ctx['hits']:
        if 0 <= t - h < 0.9: hop = q(-abs(math.sin((t - h)*math.pi*3.3))*16)
    spr = face_sprite(base, t, talking)
    y0 = G - 80 + hop + jumpoff(jump) + (2 if int(beat) % 2 else 0)
    place(cv, d, spr, MX, y0)
    sw = math.sin(beat*math.pi)*0.6 - 0.2
    hx, hy = MX + 74, y0 + 46
    ex, ey = hx + q(math.cos(sw)*26), hy + q(math.sin(sw)*26)
    for k in range(14):
        d.rectangle((hx + q(math.cos(sw)*k*1.9), hy + q(math.sin(sw)*k*1.9), hx + q(math.cos(sw)*k*1.9) + 2, hy + q(math.sin(sw)*k*1.9) + 2), fill=(120, 80, 45))
    d.rectangle((ex - 8, ey - 3, ex + 8, ey + 1), fill=(200, 205, 210)); d.rectangle((ex - 8, ey + 1, ex - 5, ey + 5), fill=(200, 205, 210)); d.rectangle((ex + 5, ey + 1, ex + 8, ey + 5), fill=(200, 205, 210))

def ste_setup(ctx):
    ctx['hits'] = _title_times(ctx, ('O VAPOR WILLIE', 'SUCESSO!'))
    for tt in ctx['hits']: ev('whistle', tt); ev('applause', tt + 0.2)
    P = 60/100; k = 0
    while k*P < ctx['total'] - 1:
        ev('tick' if k % 2 else 'tap', k*P); k += 1

def _ste_mascot(cv, d, base, th, t, talking, jump, ci, ctx, md=None):
    beat = t*th['bpm']/60
    wob = int(math.sin(t*2.2)*3)
    bx, by = 138, G - 60 + wob
    d.rectangle((bx, by + 30, bx + 110, by + 44), fill=(60, 60, 64)); d.rectangle((bx + 8, by + 44, bx + 102, by + 48), fill=(40, 40, 44))
    d.rectangle((bx + 14, by + 12, bx + 96, by + 30), fill=(235, 235, 235)); d.rectangle((bx + 22, by + 17, bx + 30, by + 24), fill=(50, 50, 54)); d.rectangle((bx + 46, by + 17, bx + 54, by + 24), fill=(50, 50, 54)); d.rectangle((bx + 70, by + 17, bx + 78, by + 24), fill=(50, 50, 54))
    for sx_ in (bx + 34, bx + 66):
        d.rectangle((sx_, by - 8, sx_ + 14, by + 12), fill=(40, 40, 44)); d.rectangle((sx_ - 2, by - 12, sx_ + 16, by - 8), fill=(20, 20, 24))
        for j in range(4):
            sm = (t*18 + j*9 + sx_) % 36
            r_ = 3 + int(sm/8)
            d.rectangle((sx_ + 4 + int(sm*0.5), by - 16 - int(sm), sx_ + 4 + int(sm*0.5) + r_, by - 16 - int(sm) + r_), fill=(210 - j*10, 210 - j*10, 214 - j*10))
    wr = int(t*8) % 4
    for k in range(4):
        d.rectangle((bx + 4 + k*3, by + 32 + (wr + k) % 4, bx + 6 + k*3, by + 34 + (wr + k) % 4), fill=(170, 170, 176))
    hop = 0
    for h in ctx['hits']:
        if 0 <= t - h < 0.9: hop = q(-abs(math.sin((t - h)*math.pi*3.3))*16)
    spr = face_sprite(base, t, talking)
    y0 = G - 80 + hop + jumpoff(jump) + (2 if int(beat) % 2 else 0)
    place(cv, d, spr, MX, y0)
    # clapperboard de cinema
    cx_, cy_ = MX + 72, y0 + 42
    d.rectangle((cx_, cy_ + 6, cx_ + 24, cy_ + 28), fill=(40, 40, 44)); d.rectangle((cx_ + 2, cy_ + 12, cx_ + 22, cy_ + 26), fill=(230, 230, 230))
    ang = int(math.sin(beat*math.pi)*3)
    for k in range(6): d.rectangle((cx_ + k*4, cy_ + ang, cx_ + k*4 + 2, cy_ + 5 + ang), fill=(240, 240, 240) if k % 2 else (30, 30, 34))

def fia_setup(ctx):
    ctx['hits'] = _title_times(ctx, ('FIAT 147', 'PIONEIRO!', 'CACHACINHA'))
    for tt in ctx['hits']: ev('horn', tt)
    P = 60/104*2; k = 0
    while k*P < ctx['total'] - 1: ev('drum', k*P, k=k); k += 1

def _fia_mascot(cv, d, base, th, t, talking, jump, ci, ctx, md=None):
    beat = t*th['bpm']/60
    bump = 1 if int(t*6) % 2 else 0
    cx0, cy0 = 134, G - 50 - bump
    body = (240, 200, 60)
    d.rectangle((cx0, cy0 + 14, cx0 + 108, cy0 + 36), fill=body); d.rectangle((cx0 + 22, cy0, cx0 + 82, cy0 + 14), fill=body)
    d.rectangle((cx0 + 28, cy0 + 3, cx0 + 50, cy0 + 13), fill=(170, 220, 240)); d.rectangle((cx0 + 54, cy0 + 3, cx0 + 76, cy0 + 13), fill=(170, 220, 240))
    d.rectangle((cx0 + 100, cy0 + 20, cx0 + 108, cy0 + 26), fill=(255, 250, 200)); d.rectangle((cx0, cy0 + 20, cx0 + 5, cy0 + 26), fill=(210, 40, 40))
    d.rectangle((cx0, cy0 + 32, cx0 + 108, cy0 + 36), fill=dark(body, .7))
    for wx in (cx0 + 22, cx0 + 82):
        d.rectangle((wx - 9, cy0 + 28 + bump, wx + 9, cy0 + 46 + bump), fill=(30, 30, 34)); d.rectangle((wx - 4, cy0 + 33 + bump, wx + 4, cy0 + 41 + bump), fill=(190, 190, 196))
    if int(t*3) % 2 == 0:
        for j in range(3): d.rectangle((cx0 - 8 - j*7, cy0 + 36 - j*3, cx0 - 4 - j*7, cy0 + 40 - j*3), fill=(220, 220, 225))
    # bomba de etanol
    px_, py_ = 258, G - 56
    d.rectangle((px_, py_, px_ + 22, py_ + 56), fill=(60, 160, 80)); d.rectangle((px_ + 3, py_ + 6, px_ + 19, py_ + 22), fill=(230, 240, 230)); d.rectangle((px_ + 6, py_ + 10, px_ + 16, py_ + 18), fill=(40, 40, 44))
    hop = 0
    for h in ctx['hits']:
        if 0 <= t - h < 0.9: hop = q(-abs(math.sin((t - h)*math.pi*3.3))*16)
    spr = face_sprite(base, t, talking)
    y0 = G - 80 + hop + jumpoff(jump) + (2 if int(beat) % 2 else 0)
    place(cv, d, spr, MX, y0)
    # chave inglesa
    sw = math.sin(beat*math.pi)*0.5 - 0.3
    hx, hy = MX + 74, y0 + 48
    ex, ey = hx + q(math.cos(sw)*24), hy + q(math.sin(sw)*24)
    for k in range(12): d.rectangle((hx + q(math.cos(sw)*k*2), hy + q(math.sin(sw)*k*2), hx + q(math.cos(sw)*k*2) + 2, hy + q(math.sin(sw)*k*2) + 2), fill=(190, 190, 198))
    d.rectangle((ex - 4, ey - 4, ex + 5, ey + 5), fill=(190, 190, 198)); d.rectangle((ex - 1, ey - 4, ex + 2, ey), fill=(60, 60, 66))

KINDS.update({'blocos': (wrap(_blo_mascot), blo_setup), 'steamboat': (wrap(_ste_mascot), ste_setup), 'fiat': (wrap(_fia_mascot), fia_setup)})

# ---------- 19/11: VICE (GTA VI genérico), APOLLO, PELE ----------
def vic_setup(ctx):
    ctx['hits'] = _title_times(ctx, ('GTA VI', 'ADIADO 2X!'))
    for tt in ctx['hits']: ev('ding', tt)
    for i, (s0, du, _) in enumerate(ctx['cards']):
        if i == 1: ev('pop', s0 + 0.3)
        if i == 2: ev('chime', s0 + 0.3)
    P = 60/112*2; k = 0
    while k*P < ctx['total'] - 1: ev('drum', k*P, k=k); k += 1

def _vic_mascot(cv, d, base, th, t, talking, jump, ci, ctx, md=None):
    beat = t*th['bpm']/60
    # sol de neon
    d.rectangle((176, G - 120, 236, G - 100), fill=(255, 190, 90)); d.rectangle((166, G - 100, 246, G - 84), fill=(255, 120, 130)); d.rectangle((156, G - 84, 256, G - 70), fill=(255, 70, 160))
    for sx_, hh in ((150, 74), (252, 90)):
        sw = int(math.sin(t*1.6 + sx_)*3)
        d.rectangle((sx_, G - hh, sx_ + 5, G), fill=(90, 60, 40))
        for k in range(5):
            a = -2.6 + k*1.05
            ex, ey = sx_ + 3 + q(math.cos(a)*22) + sw, G - hh + q(math.sin(a)*12)
            d.rectangle((min(sx_ + 3, ex), min(G - hh, ey), max(sx_ + 3, ex) + 2, max(G - hh, ey) + 2), fill=(40, 170, 110))
    # relogio de contagem na carta 6 (meia-noite)
    if ci == 2:
        d.rectangle((176, G - 50, 232, G - 26), fill=(10, 10, 20)); d.rectangle((178, G - 48, 230, G - 28), outline=(255, 90, 180), width=2)
        f1 = font(PS2, 12); d.text((204 - f1.getlength('00:00')/2, G - 45), '00:00', font=f1, fill=(255, 90, 180))
    hop = 0
    for h in ctx['hits']:
        if 0 <= t - h < 0.9: hop = q(-abs(math.sin((t - h)*math.pi*3.3))*16)
    spr = face_sprite(base, t, talking)
    y0 = G - 80 + hop + jumpoff(jump) + (2 if int(beat) % 2 else 0)
    place(cv, d, spr, MX, y0)
    # controle de videogame
    cx_, cy_ = MX + 66, y0 + 50 + (2 if int(beat*2) % 2 else 0)
    d.rectangle((cx_, cy_, cx_ + 30, cy_ + 14), fill=(40, 40, 52)); d.rectangle((cx_ - 3, cy_ + 4, cx_, cy_ + 14), fill=(40, 40, 52)); d.rectangle((cx_ + 30, cy_ + 4, cx_ + 33, cy_ + 14), fill=(40, 40, 52))
    d.rectangle((cx_ + 5, cy_ + 5, cx_ + 11, cy_ + 7), fill=(200, 200, 210)); d.rectangle((cx_ + 7, cy_ + 3, cx_ + 9, cy_ + 9), fill=(200, 200, 210))
    d.rectangle((cx_ + 21, cy_ + 4, cx_ + 24, cy_ + 7), fill=(255, 90, 180)); d.rectangle((cx_ + 25, cy_ + 8, cx_ + 28, cy_ + 11), fill=(80, 200, 220))

def apo_setup(ctx):
    ctx['hits'] = _title_times(ctx, ('NA LUA!', 'SALVOU!'))
    for tt in ctx['hits']: ev('chime', tt)
    for i in (1, 2):
        s0, du, _ = ctx['cards'][min(i, len(ctx['cards'])-1)]
        ev('thunder', s0 + 1.2)
    P = 60/92*2; k = 0
    while k*P < ctx['total'] - 1: ev('drum', k*P, k=k); k += 1

def _apo_mascot(cv, d, base, th, t, talking, jump, ci, ctx, md=None):
    beat = t*th['bpm']/60
    # Terra ao fundo
    d.rectangle((222, G - 150, 246, G - 126), fill=(60, 130, 220)); d.rectangle((226, G - 146, 234, G - 138), fill=(70, 180, 100)); d.rectangle((236, G - 140, 242, G - 132), fill=(240, 240, 250))
    storm = ci in (1, 2)
    if storm:
        for k in range(3):
            cx0 = 130 + k*55 + int(math.sin(t*0.8 + k)*6)
            d.rectangle((cx0, G - 160, cx0 + 44, G - 146), fill=(50, 52, 70)); d.rectangle((cx0 + 8, G - 168, cx0 + 36, G - 160), fill=(50, 52, 70))
        ph = (t*1.7) % 2.4
        if ph < 0.35:
            bx = 190 + int(ph*20)
            pts = [(bx, G - 146), (bx - 6, G - 120), (bx + 4, G - 116), (bx - 8, G - 80), (bx + 2, G - 78), (bx - 4, G - 40)]
            d.line(pts, fill=(255, 245, 160), width=4)
    else:
        # modulo lunar generico
        lx, ly = 176, G - 44
        d.rectangle((lx, ly, lx + 44, ly + 26), fill=(200, 170, 80)); d.rectangle((lx + 8, ly - 14, lx + 36, ly), fill=(215, 215, 225)); d.rectangle((lx + 14, ly - 9, lx + 30, ly - 3), fill=(40, 40, 60))
        for ox in (-8, 46): d.line([(lx + (4 if ox < 0 else 40), ly + 26), (lx + ox, G)], fill=(180, 180, 190), width=3)
        # bandeira generica verde
        d.rectangle((248, G - 60, 250, G), fill=(220, 220, 225)); d.rectangle((250, G - 60, 268, G - 46), fill=(80, 200, 120))
    hop = 0
    for h in ctx['hits']:
        if 0 <= t - h < 0.9: hop = q(-abs(math.sin((t - h)*math.pi*3.3))*18)
    spr = face_sprite(base, t, talking)
    y0 = G - 80 + hop + jumpoff(jump) + (2 if int(beat) % 2 else 0)
    if not storm: y0 += 0
    place(cv, d, spr, MX, y0)
    if storm and ((t*1.7) % 2.4) < 0.12:
        ov = Image.new('RGBA', (LW, LH), (255, 255, 230, 90)); cv.alpha_composite(ov)

def pel_setup(ctx):
    ctx['hits'] = _title_times(ctx, ('GOL MIL', 'GOOOL!'))
    for tt in ctx['hits']: ev('whistle', tt); ev('applause', tt + 0.2)
    P = 60/108*2; k = 0
    while k*P < ctx['total'] - 1: ev('drum', k*P, k=k); k += 1

def _pel_mascot(cv, d, base, th, t, talking, jump, ci, ctx, md=None):
    beat = t*th['bpm']/60
    # torcida ao fundo
    rr = random.Random(7)
    for k in range(34):
        px_ = 120 + (k*9) % 150; py_ = G - 100 + (k % 3)*7 + int(math.sin(t*3 + k)*2)
        d.rectangle((px_, py_, px_ + 5, py_ + 5), fill=rr.choice(((250, 210, 60), (240, 240, 240), (90, 180, 100), (230, 80, 80))))
    # trave com rede
    gx, gy = 214, G - 60
    d.rectangle((gx, gy, gx + 50, gy + 3), fill=(240, 240, 240)); d.rectangle((gx, gy, gx + 3, G), fill=(240, 240, 240)); d.rectangle((gx + 47, gy, gx + 50, G), fill=(240, 240, 240))
    for yy in range(gy + 8, G, 8): d.line([(gx + 3, yy), (gx + 47, yy)], fill=(200, 205, 210), width=1)
    for xx in range(gx + 10, gx + 47, 10): d.line([(xx, gy + 3), (xx, G)], fill=(200, 205, 210), width=1)
    hop = 0; kick = None
    for h in ctx['hits']:
        if 0 <= t - h < 1.2: hop = q(-abs(math.sin((t - h)*math.pi*3.0))*16); kick = t - h
    spr = face_sprite(base, t, talking)
    y0 = G - 80 + hop + jumpoff(jump) + (2 if int(beat) % 2 else 0)
    place(cv, d, spr, MX, y0)
    # camisa 10 generica
    d.rectangle((MX + 22, y0 + 74, MX + 34, y0 + 90), fill=(240, 240, 240)); f1 = font(PS2, 8); d.text((MX + 23, y0 + 77), '10', font=f1, fill=(30, 30, 30))
    # bola
    if kick is None:
        bx = MX + 84 + int(abs(math.sin(beat*math.pi))*0); by = G - 14 - int(abs(math.sin(beat*math.pi))*10)
    else:
        bx = MX + 84 + q(kick*110); by = G - 14 - q(math.sin(min(kick, 1.0)*math.pi)*30)
        bx = min(bx, gx + 36)
    d.rectangle((bx, by, bx + 12, by + 12), fill=(245, 245, 245)); d.rectangle((bx + 4, by + 4, bx + 8, by + 8), fill=(30, 30, 34)); d.rectangle((bx + 1, by + 1, bx + 3, by + 3), fill=(30, 30, 34)); d.rectangle((bx + 9, by + 9, bx + 11, by + 11), fill=(30, 30, 34))

KINDS.update({'vice': (wrap(_vic_mascot), vic_setup), 'apollo': (wrap(_apo_mascot), apo_setup), 'pele': (wrap(_pel_mascot), pel_setup)})

# ---------- 20/11: QUILOMBO (Consciencia Negra), WIN (Windows 1.0) ----------
def quil_setup(ctx):
    ctx['hits'] = _title_times(ctx, ('ZUMBI', 'FERIADO!'))
    for tt in ctx['hits']: ev('chime', tt)
    P = 60/100; k = 0
    while k*P < ctx['total'] - 1: ev('drum', k*P, k=k); k += 1

def _quil_mascot(cv, d, base, th, t, talking, jump, ci, ctx, md=None):
    beat = t*th['bpm']/60
    # serra ao fundo
    d.polygon([(110, G - 40), (170, G - 120), (215, G - 85), (255, G - 130), (270, G - 110), (270, G - 40)], fill=(60, 80, 40))
    # paliçada
    for k in range(12):
        x = 140 + k*11; h = 44 + (k % 3)*4
        d.rectangle((x, G - h, x + 8, G), fill=(120, 80, 45)); d.polygon([(x, G - h), (x + 4, G - h - 6), (x + 8, G - h)], fill=(120, 80, 45))
        d.rectangle((x + 1, G - h + 4, x + 2, G - 2), fill=(95, 60, 35))
    d.rectangle((140, G - 30, 272, G - 26), fill=(90, 58, 30))
    # palmeiras
    for sx_, hh in ((128, 96), (262, 110)):
        sw = int(math.sin(t*1.4 + sx_)*3)
        d.rectangle((sx_, G - hh, sx_ + 4, G), fill=(100, 70, 40))
        for kk in range(5):
            a = -2.6 + kk*1.05
            ex, ey = sx_ + 2 + q(math.cos(a)*20) + sw, G - hh + q(math.sin(a)*10)
            d.line([(sx_ + 2, G - hh), (ex, ey)], fill=(50, 140, 70), width=3)
    hop = 0
    for h in ctx['hits']:
        if 0 <= t - h < 0.9: hop = q(-abs(math.sin((t - h)*math.pi*3.3))*14)
    spr = face_sprite(base, t, talking)
    y0 = G - 80 + hop + jumpoff(jump) + (2 if int(beat) % 2 else 0)
    place(cv, d, spr, MX, y0)
    # atabaque
    ax, ay = MX + 70, G - 34
    d.rectangle((ax, ay, ax + 20, G), fill=(150, 90, 45)); d.rectangle((ax - 2, ay - 3, ax + 22, ay + 1), fill=(230, 210, 170))
    for yy in (ay + 8, ay + 20): d.rectangle((ax, yy, ax + 20, yy + 2), fill=(250, 200, 60))
    for kk in range(4): d.line([(ax + 2 + kk*5, ay + 1), (ax + 4 + kk*5, ay + 8)], fill=(90, 50, 25), width=1)
    if int(beat*2) % 2 == 0:
        d.rectangle((ax + 4, ay - 8, ax + 9, ay - 4), fill=(250, 200, 60)); d.rectangle((ax + 12, ay - 10, ax + 16, ay - 6), fill=(250, 200, 60))

def win_setup(ctx):
    ctx['hits'] = _title_times(ctx, ('WINDOWS 1.0', 'FRACASSO?!'))
    for tt in ctx['hits']: ev('ding', tt)
    for i, (s0, du, _) in enumerate(ctx['cards']):
        if i == 2: ev('thud', s0 + 0.4)
    P = 60/110*2; k = 0
    while k*P < ctx['total'] - 1: ev('tick', k*P, k=k); k += 1

def _win_mascot(cv, d, base, th, t, talking, jump, ci, ctx, md=None):
    beat = t*th['bpm']/60
    # computador CRT generico
    cx, cy = 168, G - 92
    d.rectangle((cx, cy, cx + 76, cy + 60), fill=(215, 210, 190)); d.rectangle((cx + 6, cy + 6, cx + 70, cy + 50), fill=(20, 30, 90))
    # janelas genericas no monitor
    ws = [((cx + 10, cy + 10, cx + 44, cy + 32), (240, 240, 240)), ((cx + 30, cy + 22, cx + 66, cy + 46), (230, 230, 230))]
    for k, (r, c) in enumerate(ws):
        if (t*0.8 + k*0.5) % 3 < 2.7:
            d.rectangle(r, fill=c); d.rectangle((r[0], r[1], r[2], r[1] + 4), fill=(60, 120, 220))
    if ci == 1:  # ampulheta de espera
        hx, hy = cx + 34, cy + 20
        d.polygon([(hx, hy), (hx + 10, hy), (hx + 5, hy + 7)], fill=(250, 250, 250)); d.polygon([(hx, hy + 14), (hx + 10, hy + 14), (hx + 5, hy + 7)], fill=(250, 250, 250))
    d.rectangle((cx + 20, cy + 60, cx + 56, cy + 66), fill=(190, 185, 165)); d.rectangle((cx + 4, cy + 66, cx + 72, cy + 74), fill=(225, 220, 200))
    d.rectangle((cx + 8, cy + 76, cx + 70, cy + 86), fill=(200, 195, 175))
    for kk in range(10): d.rectangle((cx + 10 + kk*6, cy + 78, cx + 14 + kk*6, cy + 82), fill=(150, 145, 130))
    # pilha de disquetes
    for kk in range(4):
        fx, fy = 252, G - 10 - kk*9
        d.rectangle((fx, fy, fx + 16, fy + 8), fill=(40, 40, 50)); d.rectangle((fx + 4, fy + 1, fx + 12, fy + 4), fill=(190, 190, 200))
    hop = 0
    for h in ctx['hits']:
        if 0 <= t - h < 0.9: hop = q(-abs(math.sin((t - h)*math.pi*3.3))*16)
    spr = face_sprite(base, t, talking)
    y0 = G - 80 + hop + jumpoff(jump) + (2 if int(beat) % 2 else 0)
    place(cv, d, spr, MX, y0)

KINDS.update({'quilombo': (wrap(_quil_mascot), quil_setup), 'win': (wrap(_win_mascot), win_setup)})

# ---------- 21/11: TVDAY (TV de tubo com antena), GUGU (palco/auditório), SNES (console 16 bits genérico) ----------
def tv_setup(ctx):
    ctx['hits'] = _title_times(ctx, ('TELEVISÃO', 'NO AR!'))
    for tt in ctx['hits']: ev('ding', tt)
    P = 60/104*2; k = 0
    while k*P < ctx['total'] - 1: ev('tick', k*P, k=k); k += 1

def _tv_mascot(cv, d, base, th, t, talking, jump, ci, ctx, md=None):
    beat = t*th['bpm']/60
    tx, ty = 170, G - 96
    # antena
    sw = int(math.sin(t*2)*3)
    d.line([(tx + 38, ty), (tx + 18 + sw, ty - 30)], fill=(200, 200, 210), width=2)
    d.line([(tx + 38, ty), (tx + 58 + sw, ty - 30)], fill=(200, 200, 210), width=2)
    d.rectangle((tx + 32, ty - 4, tx + 44, ty + 2), fill=(60, 50, 40))
    # gabinete de madeira
    d.rectangle((tx, ty, tx + 80, ty + 70), fill=(140, 90, 50)); d.rectangle((tx + 4, ty + 4, tx + 60, ty + 60), fill=(30, 30, 30))
    sx0, sy0, sx1, sy1 = tx + 8, ty + 8, tx + 56, ty + 56
    phase = int(t*1.2) % 3 if ci != 0 else (0 if t % 2 < 1 else 1)
    if phase == 0:  # chiado
        for k in range(60):
            px = sx0 + (k*37 + int(t*90)*13) % (sx1 - sx0); py = sy0 + (k*53 + int(t*90)*7) % (sy1 - sy0)
            v = 120 + (k*71 + int(t*60)) % 130; d.rectangle((px, py, px + 2, py + 2), fill=(v, v, v))
        d.rectangle((sx0, sy0, sx1, sy1), outline=(80, 80, 80))
    else:  # barras de cor
        cols = [(230, 230, 230), (230, 220, 40), (40, 210, 220), (40, 200, 60), (210, 40, 200), (220, 40, 40), (40, 40, 220)]
        w = (sx1 - sx0) / 7
        for k, c in enumerate(cols): d.rectangle((sx0 + int(k*w), sy0, sx0 + int((k + 1)*w), sy1 - 12), fill=c)
        d.rectangle((sx0, sy1 - 12, sx1, sy1), fill=(20, 20, 60))
    # botões
    for k in range(2): d.ellipse((tx + 64, ty + 10 + k*16, tx + 74, ty + 20 + k*16), fill=(220, 200, 150))
    for k in range(4): d.rectangle((tx + 64, ty + 46 + k*4, tx + 76, ty + 47 + k*4), fill=(90, 60, 30))
    d.rectangle((tx + 8, ty + 70, tx + 14, G), fill=(90, 60, 30)); d.rectangle((tx + 66, ty + 70, tx + 72, G), fill=(90, 60, 30))
    # controle remoto piscando
    rx, ry = 256, G - 18
    d.rectangle((rx, ry, rx + 10, ry + 18), fill=(40, 40, 45))
    d.rectangle((rx + 3, ry + 3, rx + 7, ry + 6), fill=(230, 50, 50) if int(beat*2) % 2 else (90, 30, 30))
    hop = 0
    for h in ctx['hits']:
        if 0 <= t - h < 0.9: hop = q(-abs(math.sin((t - h)*math.pi*3.3))*16)
    spr = face_sprite(base, t, talking)
    y0 = G - 80 + hop + jumpoff(jump) + (2 if int(beat) % 2 else 0)
    place(cv, d, spr, MX, y0)

def gugu_setup(ctx):
    ctx['hits'] = _title_times(ctx, ('GUGU', 'AUDIÊNCIA!'))
    for i, tt in enumerate(ctx['hits']): ev('applause' if i == 1 else 'chime', tt)
    P = 60/84*2; k = 0
    while k*P < ctx['total'] - 1: ev('tick', k*P, k=k); k += 1

def _gugu_mascot(cv, d, base, th, t, talking, jump, ci, ctx, md=None):
    beat = t*th['bpm']/60
    sad = ci == 3
    cur = (150, 25, 40) if not sad else (90, 20, 30); fold = (110, 15, 30) if not sad else (60, 12, 20)
    # cortinas nas laterais
    for x0, x1, sgn in ((0, 26, 1), (244, 270, -1)):
        d.rectangle((x0, G - 120, x1, G), fill=cur)
        for k in range(4): d.rectangle((x0 + 3 + k*6, G - 120, x0 + 4 + k*6, G), fill=fold)
        d.rectangle((x0, G - 124, x1, G - 118), fill=(200, 160, 60))
    # holofote no chão atrás do mascote
    for j in range(5):
        d.ellipse((MX - 14 - j*4, G - 6 - j, MX + 66 + j*4, G + 4 + j), outline=(255, 235, 170) if not sad else (170, 170, 210))
    # estrela
    sx, sy = 200, G - 110 + q(math.sin(t*1.5)*3)
    r = 7 if int(t*3) % 2 else 5
    d.polygon([(sx, sy - r), (sx + 2, sy - 2), (sx + r, sy), (sx + 2, sy + 2), (sx, sy + r), (sx - 2, sy + 2), (sx - r, sy), (sx - 2, sy - 2)], fill=(255, 220, 90))
    # pedestal de microfone
    mx = 170
    d.rectangle((mx, G - 64, mx + 2, G), fill=(90, 90, 95)); d.rectangle((mx - 8, G - 3, mx + 10, G), fill=(90, 90, 95))
    d.ellipse((mx - 3, G - 74, mx + 5, G - 62), fill=(40, 40, 45)); d.rectangle((mx - 2, G - 72, mx + 4, G - 70), fill=(170, 170, 180))
    # plateia
    for k in range(4):
        hx = 192 + k*12; d.ellipse((hx, G - 14, hx + 10, G - 4), fill=(45, 35, 55)); d.rectangle((hx - 1, G - 6, hx + 11, G), fill=(45, 35, 55))
    if not sad and 'hits' in ctx and len(ctx['hits']) > 1 and 0 <= t - ctx['hits'][1] < 2.5:
        for k in range(4):
            if int(t*10 + k) % 2: d.rectangle((194 + k*12, G - 22, 198 + k*12, G - 18), fill=(250, 220, 170))
    hop = 0
    for h in ctx['hits']:
        if 0 <= t - h < 0.9: hop = q(-abs(math.sin((t - h)*math.pi*3.3))*14)
    spr = face_sprite(base, t, talking)
    y0 = G - 80 + hop + jumpoff(jump) + (0 if sad else (2 if int(beat) % 2 else 0))
    place(cv, d, spr, MX, y0)

def snes_setup(ctx):
    ctx['hits'] = _title_times(ctx, ('SUPER NINTENDO', 'ESGOTOU!'))
    for tt in ctx['hits']: ev('ding', tt)
    for i, (s0, du, _) in enumerate(ctx['cards']):
        if i == 0: ev('boot', s0 + 0.2)
        if i == 1: ev('engine', s0 + 0.3, dur=min(du - 0.5, 3.5))
    P = 60/120; k = 0
    while k*P < ctx['total'] - 1: ev('blip', k*P, k=k); k += 1

def _snes_mascot(cv, d, base, th, t, talking, jump, ci, ctx, md=None):
    beat = t*th['bpm']/60
    if ci == 1:  # lua e caminhão na madrugada
        d.ellipse((240, G - 170, 262, G - 148), fill=(240, 240, 210)); d.ellipse((248, G - 172, 268, G - 152), fill=th.get('sky_top', (20, 20, 50)))
        s0 = ctx['cards'][1][0]
        tx = 300 - int(((t - s0)*55) % 260)
        d.rectangle((tx, G - 26, tx + 34, G - 6), fill=(230, 230, 235)); d.rectangle((tx - 14, G - 20, tx, G - 6), fill=(70, 90, 160))
        d.rectangle((tx - 12, G - 18, tx - 4, G - 12), fill=(170, 210, 240))
        for wx in (tx - 8, tx + 8, tx + 26): d.ellipse((wx, G - 10, wx + 8, G - 2), fill=(30, 30, 30))
        d.polygon([(tx - 14, G - 14), (tx - 40, G - 22), (tx - 40, G - 6)], fill=(255, 250, 180))
    # console genérico 16 bits
    cx, cy = 140, G - 40
    d.rectangle((cx, cy, cx + 78, cy + 30), fill=(205, 205, 210)); d.rectangle((cx + 4, cy - 6, cx + 74, cy), fill=(190, 190, 196))
    d.rectangle((cx + 22, cy - 10, cx + 56, cy - 4), fill=(60, 60, 65))
    # cartucho entra no gancho
    cart_y = cy - 30
    for h in ctx['hits']:
        if 0 <= t - h < 0.5: cart_y = cy - 30 - int((0.5 - (t - h))*30)
    d.rectangle((cx + 25, cart_y, cx + 53, cy - 6), fill=(80, 80, 88)); d.rectangle((cx + 29, cart_y + 4, cx + 49, cart_y + 14), fill=(200, 60, 60))
    for k, c in enumerate(((150, 120, 220), (150, 120, 220))): d.rectangle((cx + 8 + k*52, cy + 8, cx + 18 + k*52, cy + 14), fill=c)
    d.ellipse((cx + 34, cy + 18, cx + 42, cy + 24), fill=(220, 40, 40) if int(beat) % 2 else (120, 30, 30))
    # controle com 4 botões coloridos
    jx, jy = 226, G - 14
    d.line([(cx + 70, cy + 28), (jx, jy + 6)], fill=(60, 60, 60), width=1)
    d.rounded_rectangle((jx, jy, jx + 34, jy + 14), radius=6, fill=(200, 200, 205))
    d.rectangle((jx + 4, jy + 6, jx + 12, jy + 8), fill=(60, 60, 60)); d.rectangle((jx + 7, jy + 3, jx + 9, jy + 11), fill=(60, 60, 60))
    bc = [(230, 50, 50), (240, 200, 40), (50, 120, 230), (50, 180, 80)]
    pos = [(26, 7), (22, 3), (22, 10), (18, 7)]
    lit = int(beat*2) % 4
    for k, ((bx, by), c) in enumerate(zip(pos, bc)):
        cc = c if k == lit else tuple(int(v*0.55) for v in c)
        d.rectangle((jx + bx, jy + by, jx + bx + 3, jy + by + 3), fill=cc)
    hop = 0
    for h in ctx['hits']:
        if 0 <= t - h < 0.9: hop = q(-abs(math.sin((t - h)*math.pi*3.3))*16)
    spr = face_sprite(base, t, talking)
    y0 = G - 80 + hop + jumpoff(jump) + (2 if int(beat) % 2 else 0)
    place(cv, d, spr, MX, y0)

KINDS.update({'tvday': (wrap(_tv_mascot), tv_setup), 'gugu': (wrap(_gugu_mascot), gugu_setup), 'snes': (wrap(_snes_mascot), snes_setup)})

# ---------- 22/11: JFK (TV P&B com plantão + jornal), JUSTICA (colunas, martelo, tornozeleira, relógio 00:08), SCARLETT (set de filmagem + bolo) ----------
def jfk_setup(ctx):
    ctx['hits'] = _title_times(ctx, ('KENNEDY', 'AO VIVO!'))
    for tt in ctx['hits']: ev('thud', tt)
    P = 60/88*2; k = 0
    while k*P < ctx['total'] - 1: ev('tick', k*P, k=k); k += 1

def _jfk_mascot(cv, d, base, th, t, talking, jump, ci, ctx, md=None):
    beat = t*th['bpm']/60
    tx, ty = 170, G - 92
    d.line([(tx + 38, ty), (tx + 22, ty - 26)], fill=(190, 190, 190), width=2); d.line([(tx + 38, ty), (tx + 54, ty - 26)], fill=(190, 190, 190), width=2)
    d.rectangle((tx, ty, tx + 80, ty + 66), fill=(110, 80, 55)); d.rectangle((tx + 6, ty + 6, tx + 60, ty + 56), fill=(30, 30, 30))
    sx0, sy0, sx1, sy1 = tx + 9, ty + 9, tx + 57, ty + 53
    g = 150 + int(abs(math.sin(t*9))*40)
    d.rectangle((sx0, sy0, sx1, sy1), fill=(g - 60, g - 60, g - 60))
    if int(t*2) % 2 == 0 or ci != 0:
        d.rectangle((sx0 + 4, sy0 + 16, sx1 - 4, sy0 + 28), fill=(235, 235, 235))
        for k in range(6): d.rectangle((sx0 + 7 + k*7, sy0 + 20, sx0 + 11 + k*7, sy0 + 24), fill=(30, 30, 30))
    for k in range(0, sy1 - sy0, 3): d.line([(sx0, sy0 + k), (sx1, sy0 + k)], fill=(g - 90, g - 90, g - 90))
    for k in range(2): d.ellipse((tx + 64, ty + 10 + k*16, tx + 74, ty + 20 + k*16), fill=(200, 190, 160))
    d.rectangle((tx + 8, ty + 66, tx + 14, G), fill=(80, 60, 40)); d.rectangle((tx + 66, ty + 66, tx + 72, G), fill=(80, 60, 40))
    # jornal no chão
    nx, ny = 250, G - 12
    d.rectangle((nx, ny, nx + 18, ny + 12), fill=(230, 225, 210)); d.rectangle((nx + 2, ny + 2, nx + 16, ny + 4), fill=(40, 40, 40))
    for k in range(3): d.rectangle((nx + 2, ny + 6 + k*2, nx + 16, ny + 6 + k*2), fill=(140, 140, 140))
    hop = 0
    for h in ctx['hits']:
        if 0 <= t - h < 0.9: hop = q(-abs(math.sin((t - h)*math.pi*3.3))*12)
    spr = face_sprite(base, t, talking)
    y0 = G - 80 + hop + jumpoff(jump) + (2 if int(beat) % 2 else 0)
    place(cv, d, spr, MX, y0)

def jus_setup(ctx):
    ctx['hits'] = _title_times(ctx, ('BOLSONARO', 'DEFINITIVA'))
    for tt in ctx['hits']: ev('thud', tt)
    for i, (s0, du, _) in enumerate(ctx['cards']):
        if i == 1: ev('ding', s0 + 0.5)
    P = 60/92*2; k = 0
    while k*P < ctx['total'] - 1: ev('tick', k*P, k=k); k += 1

def _jus_mascot(cv, d, base, th, t, talking, jump, ci, ctx, md=None):
    beat = t*th['bpm']/60
    # fachada com colunas
    bx = 150
    d.polygon([(bx - 6, G - 104), (bx + 60, G - 128), (bx + 126, G - 104)], fill=(215, 215, 220))
    d.rectangle((bx - 6, G - 104, bx + 126, G - 98), fill=(190, 190, 200))
    for k in range(5):
        cx = bx + 4 + k*26
        d.rectangle((cx, G - 98, cx + 10, G - 6), fill=(225, 225, 230)); d.rectangle((cx + 2, G - 98, cx + 3, G - 6), fill=(200, 200, 205))
    d.rectangle((bx - 10, G - 6, bx + 130, G), fill=(180, 180, 190))
    # relógio digital 00:08 (tela 1)
    if ci == 1:
        d.rectangle((bx + 30, G - 150, bx + 90, G - 134), fill=(20, 20, 25))
        on = int(t*2) % 2 == 0
        col = (255, 70, 70) if on else (120, 30, 30)
        digs = '0008'
        seg = {'0': ['a', 'b', 'c', 'd', 'e', 'f'], '8': ['a', 'b', 'c', 'd', 'e', 'f', 'g']}
        for k, ch in enumerate(digs):
            x0 = bx + 34 + k*13 + (4 if k >= 2 else 0); y0_ = G - 147
            S = seg[ch]
            if 'a' in S: d.rectangle((x0, y0_, x0 + 6, y0_ + 1), fill=col)
            if 'g' in S: d.rectangle((x0, y0_ + 5, x0 + 6, y0_ + 6), fill=col)
            if 'd' in S: d.rectangle((x0, y0_ + 10, x0 + 6, y0_ + 11), fill=col)
            if 'f' in S: d.rectangle((x0, y0_, x0 + 1, y0_ + 5), fill=col)
            if 'b' in S: d.rectangle((x0 + 5, y0_, x0 + 6, y0_ + 5), fill=col)
            if 'e' in S: d.rectangle((x0, y0_ + 5, x0 + 1, y0_ + 11), fill=col)
            if 'c' in S: d.rectangle((x0 + 5, y0_ + 5, x0 + 6, y0_ + 11), fill=col)
        d.rectangle((bx + 59, G - 144, bx + 60, G - 143), fill=col); d.rectangle((bx + 59, G - 139, bx + 60, G - 138), fill=col)
    # tornozeleira com luz piscando
    ax, ay = MX + 8, G - 6
    d.rectangle((ax, ay, ax + 20, ay + 6), fill=(30, 30, 35)); d.rectangle((ax + 7, ay - 4, ax + 15, ay + 6), fill=(50, 50, 55))
    d.rectangle((ax + 9, ay - 2, ax + 12, ay + 1), fill=(255, 50, 50) if int(beat*2) % 2 else (60, 200, 80))
    # martelo que bate nos títulos
    gx, gy = MX + 70, G - 30
    ang = 0.0
    for h in ctx['hits']:
        if 0 <= t - h < 0.35: ang = 0.9*(1 - (t - h)/0.35)
    d.rectangle((gx - 4, G - 8, gx + 22, G - 2), fill=(120, 80, 45))
    hx, hy = gx + 9 + int(math.sin(ang)*14), gy - int(math.cos(ang)*4)
    d.line([(gx + 20, gy + 10), (hx, hy)], fill=(140, 95, 55), width=2)
    d.rectangle((hx - 6, hy - 4, hx + 6, hy + 4), fill=(110, 70, 40))
    hop = 0
    for h in ctx['hits']:
        if 0 <= t - h < 0.6: hop = q(-abs(math.sin((t - h)*math.pi*3.3))*8)
    spr = face_sprite(base, t, talking)
    y0 = G - 86 + hop + jumpoff(jump) + (1 if int(beat) % 2 else 0)
    place(cv, d, spr, MX, y0)

def sca_setup(ctx):
    ctx['hits'] = _title_times(ctx, ('SCARLETT', '9 FILMES'))
    for i, tt in enumerate(ctx['hits']): ev('applause' if i == 0 else 'ding', tt)
    P = 60/112; k = 0
    while k*P < ctx['total'] - 1: ev('blip', k*P, k=k); k += 1

def _sca_mascot(cv, d, base, th, t, talking, jump, ci, ctx, md=None):
    beat = t*th['bpm']/60
    # claquete
    cx, cy = 168, G - 44
    d.rectangle((cx, cy, cx + 40, cy + 30), fill=(30, 30, 35))
    for k in range(3): d.rectangle((cx + 4, cy + 8 + k*7, cx + 36, cy + 9 + k*7), fill=(220, 220, 220))
    op = 0
    for h in ctx['hits']:
        if 0 <= t - h < 0.4: op = int((0.4 - (t - h))*30)
    d.polygon([(cx, cy - 1), (cx + 40, cy - 1 - op), (cx + 40, cy - 7 - op), (cx, cy - 7)], fill=(240, 240, 240))
    for k in range(4): d.polygon([(cx + 4 + k*9, cy - 1 - op*(4 + k*9)//40), (cx + 9 + k*9, cy - 1 - op*(9 + k*9)//40), (cx + 9 + k*9, cy - 7 - op*(9 + k*9)//40), (cx + 4 + k*9, cy - 7 - op*(4 + k*9)//40)], fill=(30, 30, 35))
    # bolo com velas
    kx, ky = 222, G - 26
    d.rectangle((kx, ky, kx + 40, ky + 26), fill=(240, 170, 190)); d.rectangle((kx, ky, kx + 40, ky + 6), fill=(255, 245, 250))
    for k in range(5): d.ellipse((kx + 2 + k*8, ky + 3, kx + 8 + k*8, ky + 9), fill=(255, 245, 250))
    for k in range(2):
        vx = kx + 13 + k*12
        d.rectangle((vx, ky - 12, vx + 3, ky), fill=(120, 180, 255) if k else (255, 220, 90))
        fl = 2 if int(t*8 + k) % 2 else 0
        d.ellipse((vx - 1, ky - 18 - fl, vx + 4, ky - 12), fill=(255, 190, 60)); d.ellipse((vx, ky - 16 - fl, vx + 3, ky - 13), fill=(255, 250, 200))
    # confete
    for k in range(14):
        px = (k*37 + int(t*30)) % 270; py = (k*53 + int(t*40)) % 150 + int(G - 200)
        if int(beat + k) % 3: d.rectangle((px, py, px + 2, py + 2), fill=[(255, 90, 120), (255, 210, 70), (120, 200, 255), (140, 230, 140)][k % 4])
    hop = 0
    for h in ctx['hits']:
        if 0 <= t - h < 0.9: hop = q(-abs(math.sin((t - h)*math.pi*3.3))*16)
    spr = face_sprite(base, t, talking)
    y0 = G - 80 + hop + jumpoff(jump) + (2 if int(beat) % 2 else 0)
    place(cv, d, spr, MX, y0)

KINDS.update({'jfk': (wrap(_jfk_mascot), jfk_setup), 'justica': (wrap(_jus_mascot), jus_setup), 'scarlett': (wrap(_sca_mascot), sca_setup)})

# ---------- 23/11: LIBERTA (final 2019), ONIBUS (Maduro), TIMBAL (Carlinhos Brown) ----------
def lib_setup(ctx):
    ctx['hits'] = _title_times(ctx, ('LIBERTADORES', 'GOOOL!'))
    for tt in ctx['hits']: ev('whistle', tt); ev('applause', tt + 0.2)
    P = 60/108*2; k = 0
    while k*P < ctx['total'] - 1: ev('drum', k*P, k=k); k += 1

def _lib_mascot(cv, d, base, th, t, talking, jump, ci, ctx, md=None):
    beat = t*th['bpm']/60
    # torcida ao fundo
    rr = random.Random(7)
    for k in range(34):
        px_ = 120 + (k*9) % 150; py_ = G - 100 + (k % 3)*7 + int(math.sin(t*3 + k)*2)
        d.rectangle((px_, py_, px_ + 5, py_ + 5), fill=rr.choice(((220, 30, 40), (25, 25, 25), (220, 30, 40), (240, 240, 240))))
    # trave com rede
    gx, gy = 214, G - 60
    d.rectangle((gx, gy, gx + 50, gy + 3), fill=(240, 240, 240)); d.rectangle((gx, gy, gx + 3, G), fill=(240, 240, 240)); d.rectangle((gx + 47, gy, gx + 50, G), fill=(240, 240, 240))
    for yy in range(gy + 8, G, 8): d.line([(gx + 3, yy), (gx + 47, yy)], fill=(200, 205, 210), width=1)
    for xx in range(gx + 10, gx + 47, 10): d.line([(xx, gy + 3), (xx, G)], fill=(200, 205, 210), width=1)
    hop = 0; kick = None
    for h in ctx['hits']:
        if 0 <= t - h < 1.2: hop = q(-abs(math.sin((t - h)*math.pi*3.0))*16); kick = t - h
    spr = face_sprite(base, t, talking)
    y0 = G - 80 + hop + jumpoff(jump) + (2 if int(beat) % 2 else 0)
    place(cv, d, spr, MX, y0)
    # camisa 10 generica
    d.rectangle((MX + 22, y0 + 74, MX + 34, y0 + 90), fill=(200, 25, 35)); d.rectangle((MX + 22, y0 + 80, MX + 34, y0 + 83), fill=(25, 25, 25)); f1 = font(PS2, 8); d.text((MX + 25, y0 + 77), '9', font=f1, fill=(255, 255, 255))
    # bola
    if kick is None:
        bx = MX + 84 + int(abs(math.sin(beat*math.pi))*0); by = G - 14 - int(abs(math.sin(beat*math.pi))*10)
    else:
        bx = MX + 84 + q(kick*110); by = G - 14 - q(math.sin(min(kick, 1.0)*math.pi)*30)
        bx = min(bx, gx + 36)
    d.rectangle((bx, by, bx + 12, by + 12), fill=(245, 245, 245)); d.rectangle((bx + 4, by + 4, bx + 8, by + 8), fill=(30, 30, 34)); d.rectangle((bx + 1, by + 1, bx + 3, by + 3), fill=(30, 30, 34)); d.rectangle((bx + 9, by + 9, bx + 11, by + 11), fill=(30, 30, 34))


def oni_setup(ctx):
    ctx['hits'] = _title_times(ctx, ('MADURO', 'CAPTURADO'))
    for tt in ctx['hits']: ev('thud', tt)
    for i, (s0, du, _) in enumerate(ctx['cards']):
        if i == 1: ev('horn', s0 + 0.4)
    P = 60/96*2; k = 0
    while k*P < ctx['total'] - 1: ev('tick', k*P, k=k); k += 1

def _oni_mascot(cv, d, base, th, t, talking, jump, ci, ctx, md=None):
    beat = t*th['bpm']/60
    # prédios ao fundo
    for k, (x0, h) in enumerate(((120, 70), (150, 100), (186, 84), (220, 120), (250, 76))):
        d.rectangle((x0, G - h, x0 + 26, G), fill=(70, 75, 95))
        for yy in range(G - h + 6, G - 8, 10):
            for xx in (x0 + 5, x0 + 15):
                if (xx + yy + int(t)) % 3: d.rectangle((xx, yy, xx + 4, yy + 4), fill=(250, 220, 120))
    # ônibus atravessando
    s0 = ctx['cards'][min(ci, len(ctx['cards']) - 1)][0]
    bx = 300 - int(((t - s0)*45) % 300)
    d.rectangle((bx, G - 34, bx + 70, G - 8), fill=(240, 200, 40)); d.rectangle((bx, G - 34, bx + 70, G - 30), fill=(200, 60, 50))
    for k in range(5): d.rectangle((bx + 4 + k*13, G - 28, bx + 14 + k*13, G - 19), fill=(170, 210, 240))
    for wx in (bx + 8, bx + 52): d.ellipse((wx, G - 12, wx + 11, G - 1), fill=(30, 30, 30))
    hop = 0
    for h in ctx['hits']:
        if 0 <= t - h < 0.7: hop = q(-abs(math.sin((t - h)*math.pi*3.3))*10)
    spr = face_sprite(base, t, talking)
    y0 = G - 80 + hop + jumpoff(jump) + (1 if int(beat) % 2 else 0)
    place(cv, d, spr, MX, y0)

def tim_setup(ctx):
    ctx['hits'] = _title_times(ctx, ('BROWN', 'TIMBALADA'))
    for tt in ctx['hits']: ev('applause', tt)
    P = 60/110/2; k = 0
    while k*P < ctx['total'] - 1: ev('drum', k*P, k=k); k += 1

def _tim_mascot(cv, d, base, th, t, talking, jump, ci, ctx, md=None):
    beat = t*th['bpm']/60
    cols = [(240, 60, 60), (250, 200, 40), (60, 170, 90), (60, 130, 230)]
    # timbaus coloridos
    for k in range(3):
        x0 = 168 + k*30; h = 40 + k*6; y0_ = G - h
        hit = int(beat*2) % 3 == k
        d.polygon([(x0, y0_), (x0 + 22, y0_), (x0 + 18, G), (x0 + 4, G)], fill=cols[k])
        d.rectangle((x0 - 1, y0_ - 3 + (2 if hit else 0), x0 + 23, y0_ + (2 if hit else 0)), fill=(240, 230, 200))
        for yy in (y0_ + 10, y0_ + 22): d.rectangle((x0 + 2, yy, x0 + 20, yy + 2), fill=cols[(k + 1) % 4])
        if hit:
            d.rectangle((x0 + 4, y0_ - 12, x0 + 8, y0_ - 8), fill=(255, 255, 255)); d.rectangle((x0 + 14, y0_ - 14, x0 + 18, y0_ - 10), fill=(255, 255, 255))
    # notas musicais
    for k in range(4):
        nx = 140 + k*34; ny = G - 120 - int(((t*25 + k*30) % 60))
        d.rectangle((nx, ny, nx + 4, ny + 4), fill=cols[k]); d.rectangle((nx + 3, ny - 10, nx + 4, ny), fill=cols[k]); d.rectangle((nx + 4, ny - 10, nx + 8, ny - 8), fill=cols[k])
    hop = 0
    for h in ctx['hits']:
        if 0 <= t - h < 0.9: hop = q(-abs(math.sin((t - h)*math.pi*3.3))*16)
    spr = face_sprite(base, t, talking)
    y0 = G - 80 + hop + jumpoff(jump) + (3 if int(beat*2) % 2 else 0)
    place(cv, d, spr, MX, y0)

KINDS.update({'liberta': (wrap(_lib_mascot), lib_setup), 'onibus': (wrap(_oni_mascot), oni_setup), 'timbal': (wrap(_tim_mascot), tim_setup)})

# ---------- 24/11: ROCK (palco com amplificadores), HOSP (hospital genérico), FOSSIL (escavação no deserto) ----------
def rock_setup(ctx):
    ctx['hits'] = _title_times(ctx, ('FREDDIE', 'TOPO DE NOVO!'))
    for i, tt in enumerate(ctx['hits']): ev('applause', tt)
    P = 60/100; k = 0
    while k*P < ctx['total'] - 1: ev('drum', k*P, k=k); k += 1

def _rock_mascot(cv, d, base, th, t, talking, jump, ci, ctx, md=None):
    beat = t*th['bpm']/60
    sad = ci == 1
    # amplificadores
    for x0 in (150, 210):
        for r in range(2):
            y0_ = G - 40 - r*38
            d.rectangle((x0, y0_, x0 + 52, y0_ + 36), fill=(30, 30, 32)); d.rectangle((x0 + 3, y0_ + 3, x0 + 49, y0_ + 33), fill=(55, 55, 58))
            for cx_ in (x0 + 14, x0 + 38):
                pulse = 2 if (int(beat*2) % 2 and not sad) else 0
                d.ellipse((cx_ - 9 - pulse, y0_ + 9 - pulse, cx_ + 9 + pulse, y0_ + 27 + pulse), fill=(20, 20, 22))
                d.ellipse((cx_ - 3, y0_ + 15, cx_ + 3, y0_ + 21), fill=(90, 90, 95))
    # holofotes coloridos no alto
    cols = [(255, 80, 120), (255, 210, 60), (90, 160, 255)]
    for k in range(3):
        if sad and k != 1: continue
        lx = 140 + k*50
        on = (int(beat) + k) % 3 != 0 or sad
        if on:
            for j in range(0, 60, 3):
                f = j/60; xa = int(lx - 4 - f*20); xb = int(lx + 4 + f*20)
                if (j//3 + int(t*6)) % 2 == 0: d.line([(xa, G - 190 + j*2), (xb, G - 190 + j*2)], fill=cols[k] if not sad else (200, 200, 230), width=1)
    # pedestal de microfone
    mx = MX + 64
    d.rectangle((mx, G - 64, mx + 2, G), fill=(170, 170, 175)); d.rectangle((mx - 8, G - 3, mx + 10, G), fill=(170, 170, 175))
    d.ellipse((mx - 3, G - 74, mx + 5, G - 62), fill=(40, 40, 45))
    hop = 0
    for h in ctx['hits']:
        if 0 <= t - h < 0.9: hop = q(-abs(math.sin((t - h)*math.pi*3.3))*16)
    spr = face_sprite(base, t, talking)
    y0 = G - 80 + hop + jumpoff(jump) + (0 if sad else (2 if int(beat) % 2 else 0))
    place(cv, d, spr, MX, y0)

def hosp_setup(ctx):
    ctx['hits'] = _title_times(ctx, ('KATHERINE', 'EMMY!'))
    for tt in ctx['hits']: ev('ding', tt)
    P = 60/104*2; k = 0
    while k*P < ctx['total'] - 1: ev('tick', k*P, k=k); k += 1

def _hosp_mascot(cv, d, base, th, t, talking, jump, ci, ctx, md=None):
    beat = t*th['bpm']/60
    # monitor cardíaco
    mx0, my0 = 166, G - 110
    d.rectangle((mx0, my0, mx0 + 70, my0 + 46), fill=(60, 64, 70)); d.rectangle((mx0 + 4, my0 + 4, mx0 + 66, my0 + 40), fill=(10, 25, 20))
    pts = []
    for x in range(62):
        ph = (x + int(t*40)) % 31
        yy = 22 + (-14 if ph == 10 else (10 if ph == 12 else (-4 if ph == 8 else 0)))
        pts.append((mx0 + 4 + x, my0 + yy))
    d.line(pts, fill=(80, 255, 120), width=1)
    d.rectangle((mx0 + 32, my0 + 46, mx0 + 36, G), fill=(120, 124, 130)); d.rectangle((mx0 + 20, G - 3, mx0 + 48, G), fill=(120, 124, 130))
    # cruz vermelha
    d.rectangle((250, G - 150, 258, G - 126), fill=(230, 50, 60)); d.rectangle((242, G - 142, 266, G - 134), fill=(230, 50, 60))
    # troféu dourado genérico
    tx, ty = 246, G - 36
    d.rectangle((tx + 6, ty + 26, tx + 20, ty + 36), fill=(120, 90, 40))
    d.rectangle((tx + 11, ty + 14, tx + 15, ty + 26), fill=(240, 200, 70))
    d.ellipse((tx + 3, ty, tx + 23, ty + 18), fill=(250, 210, 80))
    if int(t*3) % 2: d.rectangle((tx + 7, ty + 4, tx + 9, ty + 6), fill=(255, 255, 220))
    hop = 0
    for h in ctx['hits']:
        if 0 <= t - h < 0.9: hop = q(-abs(math.sin((t - h)*math.pi*3.3))*16)
    spr = face_sprite(base, t, talking)
    y0 = G - 80 + hop + jumpoff(jump) + (2 if int(beat) % 2 else 0)
    place(cv, d, spr, MX, y0)
    # estetoscópio no pescoço
    d.arc((MX + 14, y0 + 62, MX + 46, y0 + 88), 0, 180, fill=(60, 60, 70), width=2)
    d.ellipse((MX + 40, y0 + 80, MX + 48, y0 + 88), fill=(180, 180, 190))

def fos_setup(ctx):
    ctx['hits'] = _title_times(ctx, ('LUCY', 'DE PÉ!'))
    for tt in ctx['hits']: ev('chime', tt)
    P = 60/96*2; k = 0
    while k*P < ctx['total'] - 1: ev('tick', k*P, k=k); k += 1

def _fos_mascot(cv, d, base, th, t, talking, jump, ci, ctx, md=None):
    beat = t*th['bpm']/60
    # dunas e cacto
    d.polygon([(110, G), (170, G - 40), (230, G - 10), (270, G - 50), (270, G)], fill=(210, 160, 100))
    # ossos no chão (revelados aos poucos)
    s0 = ctx['cards'][min(ci, len(ctx['cards']) - 1)][0]
    rev = min(1.0, (t - s0)/2.0) if ci >= 1 else 0.3
    bx, by = 172, G - 14
    bones = [(0, 0, 22, 4), (26, -4, 40, 0), (6, -10, 18, -6), (44, 0, 64, 4), (30, 6, 46, 10)]
    for k, (a, b, c, e) in enumerate(bones):
        if k/len(bones) <= rev:
            d.rectangle((bx + a, by + b, bx + c, by + e), fill=(245, 235, 210))
            d.ellipse((bx + a - 2, by + b - 2, bx + a + 3, by + e + 2), fill=(245, 235, 210)); d.ellipse((bx + c - 3, by + b - 2, bx + c + 2, by + e + 2), fill=(245, 235, 210))
    # pincel de arqueólogo balançando
    sw = int(math.sin(t*6)*6)
    d.line([(bx + 30 + sw, by - 30), (bx + 36 + sw, by - 6)], fill=(140, 90, 50), width=2)
    d.rectangle((bx + 34 + sw, by - 8, bx + 40 + sw, by - 2), fill=(230, 200, 120))
    # gravador de fita (tela 2)
    if ci == 2:
        rx, ry = 236, G - 22
        d.rectangle((rx, ry, rx + 30, ry + 18), fill=(50, 50, 55)); d.ellipse((rx + 4, ry + 4, rx + 12, ry + 12), fill=(200, 200, 200)); d.ellipse((rx + 18, ry + 4, rx + 26, ry + 12), fill=(200, 200, 200))
        nx = rx + 10 + int((t*20) % 20); ny = ry - 10 - int((t*15) % 20)
        d.rectangle((nx, ny, nx + 3, ny + 3), fill=(255, 220, 90)); d.rectangle((nx + 3, ny - 7, nx + 4, ny), fill=(255, 220, 90))
    hop = 0
    for h in ctx['hits']:
        if 0 <= t - h < 0.9: hop = q(-abs(math.sin((t - h)*math.pi*3.3))*16)
    spr = face_sprite(base, t, talking)
    y0 = G - 80 + hop + jumpoff(jump) + (2 if int(beat) % 2 else 0)
    place(cv, d, spr, MX, y0)

KINDS.update({'rock': (wrap(_rock_mascot), rock_setup), 'hosp': (wrap(_hosp_mascot), hosp_setup), 'fossil': (wrap(_fos_mascot), fos_setup)})

# ---------- 25/11: BEST (camisa 7 vermelha), ACARAJE (tabuleiro da baiana) ----------
def best_setup(ctx):
    ctx['hits'] = _title_times(ctx, ('BEST', 'GOOOL!'))
    for tt in ctx['hits']: ev('whistle', tt); ev('applause', tt + 0.2)
    P = 60/108*2; k = 0
    while k*P < ctx['total'] - 1: ev('drum', k*P, k=k); k += 1

def _best_mascot(cv, d, base, th, t, talking, jump, ci, ctx, md=None):
    beat = t*th['bpm']/60
    # torcida ao fundo
    rr = random.Random(7)
    for k in range(34):
        px_ = 120 + (k*9) % 150; py_ = G - 100 + (k % 3)*7 + int(math.sin(t*3 + k)*2)
        d.rectangle((px_, py_, px_ + 5, py_ + 5), fill=rr.choice(((220, 30, 40), (25, 25, 25), (220, 30, 40), (240, 240, 240))))
    # trave com rede
    gx, gy = 214, G - 60
    d.rectangle((gx, gy, gx + 50, gy + 3), fill=(240, 240, 240)); d.rectangle((gx, gy, gx + 3, G), fill=(240, 240, 240)); d.rectangle((gx + 47, gy, gx + 50, G), fill=(240, 240, 240))
    for yy in range(gy + 8, G, 8): d.line([(gx + 3, yy), (gx + 47, yy)], fill=(200, 205, 210), width=1)
    for xx in range(gx + 10, gx + 47, 10): d.line([(xx, gy + 3), (xx, G)], fill=(200, 205, 210), width=1)
    hop = 0; kick = None
    for h in ctx['hits']:
        if 0 <= t - h < 1.2: hop = q(-abs(math.sin((t - h)*math.pi*3.0))*16); kick = t - h
    spr = face_sprite(base, t, talking)
    y0 = G - 80 + hop + jumpoff(jump) + (2 if int(beat) % 2 else 0)
    place(cv, d, spr, MX, y0)
    # camisa 10 generica
    d.rectangle((MX + 22, y0 + 74, MX + 34, y0 + 90), fill=(200, 25, 35)); d.rectangle((MX + 22, y0 + 80, MX + 34, y0 + 83), fill=(25, 25, 25)); f1 = font(PS2, 8); d.text((MX + 25, y0 + 77), '7', font=f1, fill=(255, 255, 255))
    # bola
    if kick is None:
        bx = MX + 84 + int(abs(math.sin(beat*math.pi))*0); by = G - 14 - int(abs(math.sin(beat*math.pi))*10)
    else:
        bx = MX + 84 + q(kick*110); by = G - 14 - q(math.sin(min(kick, 1.0)*math.pi)*30)
        bx = min(bx, gx + 36)
    d.rectangle((bx, by, bx + 12, by + 12), fill=(245, 245, 245)); d.rectangle((bx + 4, by + 4, bx + 8, by + 8), fill=(30, 30, 34)); d.rectangle((bx + 1, by + 1, bx + 3, by + 3), fill=(30, 30, 34)); d.rectangle((bx + 9, by + 9, bx + 11, by + 11), fill=(30, 30, 34))


def acar_setup(ctx):
    ctx['hits'] = _title_times(ctx, ('BAIANA', 'PATRIMÔNIO'))
    for tt in ctx['hits']: ev('chime', tt)
    P = 60/104/2; k = 0
    while k*P < ctx['total'] - 1: ev('drum', k*P, k=k); k += 1

def _acar_mascot(cv, d, base, th, t, talking, jump, ci, ctx, md=None):
    beat = t*th['bpm']/60
    # tabuleiro
    tx, ty = 168, G - 40
    d.rectangle((tx + 6, ty + 10, tx + 10, G), fill=(120, 80, 45)); d.rectangle((tx + 82, ty + 10, tx + 86, G), fill=(120, 80, 45))
    d.rectangle((tx, ty, tx + 92, ty + 10), fill=(150, 100, 55)); d.rectangle((tx, ty - 2, tx + 92, ty), fill=(240, 240, 235))
    # acarajés
    for k in range(4):
        ax = tx + 6 + k*14
        d.ellipse((ax, ty - 9, ax + 12, ty), fill=(205, 110, 40)); d.rectangle((ax + 3, ty - 6, ax + 9, ty - 4), fill=(240, 180, 60))
    # tacho de dendê borbulhando
    px = tx + 64
    d.rectangle((px, ty - 14, px + 24, ty), fill=(60, 60, 65)); d.rectangle((px + 2, ty - 13, px + 22, ty - 9), fill=(235, 140, 30))
    for k in range(3):
        if int(t*6 + k) % 2: d.ellipse((px + 4 + k*7, ty - 16, px + 8 + k*7, ty - 12), fill=(250, 190, 60))
    # vapor
    for k in range(3):
        sy = ty - 20 - int(((t*20) + k*10) % 30)
        d.rectangle((px + 6 + k*6, sy, px + 8 + k*6, sy + 3), fill=(230, 230, 230))
    # fitas coloridas penduradas
    for k in range(6):
        fx = 120 + k*26; fl = int(math.sin(t*3 + k)*3)
        d.line([(fx, G - 170), (fx + fl, G - 140)], fill=[(240, 60, 60), (250, 200, 40), (60, 170, 90), (60, 130, 230), (230, 90, 180), (250, 250, 250)][k], width=3)
    d.line([(110, G - 170), (270, G - 170)], fill=(120, 80, 45), width=1)
    hop = 0
    for h in ctx['hits']:
        if 0 <= t - h < 0.9: hop = q(-abs(math.sin((t - h)*math.pi*3.3))*14)
    spr = face_sprite(base, t, talking)
    y0 = G - 80 + hop + jumpoff(jump) + (2 if int(beat) % 2 else 0)
    place(cv, d, spr, MX, y0)
    # torso branco (turbante de baiana)
    d.ellipse((MX + 4, y0 - 14, MX + 56, y0 + 10), fill=(250, 250, 248)); d.ellipse((MX + 18, y0 - 22, MX + 42, y0 - 6), fill=(250, 250, 248))
    d.rectangle((MX + 10, y0 - 2, MX + 50, y0 + 2), fill=(230, 200, 120))

KINDS.update({'best': (wrap(_best_mascot), best_setup), 'acaraje': (wrap(_acar_mascot), acar_setup)})

# ---------- 27/11: BLACK FRIDAY (vitrine), DOJO (artes marciais) ----------
def bf_setup(ctx):
    ctx['hits'] = _title_times(ctx, ('BLACK FRIDAY', 'DESCONTO!'))
    for tt in ctx['hits']: ev('chime', tt)
    P = 60/118/2; k = 0
    while k*P < ctx['total'] - 1: ev('tick', k*P, k=k); k += 1

def _bf_mascot(cv, d, base, th, t, talking, jump, ci, ctx, md=None):
    beat = t*th['bpm']/60
    # vitrine
    d.rectangle((150, G - 70, 266, G), fill=(25, 25, 30)); d.rectangle((154, G - 66, 262, G - 4), fill=(45, 40, 55))
    blink = int(t*3) % 2
    d.rectangle((150, G - 84, 266, G - 70), fill=(230, 40, 60) if blink else (200, 30, 50))
    # sacolas
    for k, col in enumerate([(240, 200, 40), (220, 60, 90), (60, 160, 230)]):
        bx = 162 + k*32; by = G - 34 - (k % 2)*6
        d.rectangle((bx, by, bx + 24, G - 4), fill=col); d.arc((bx + 6, by - 8, bx + 18, by + 4), 180, 360, fill=(30, 30, 30), width=2)
    # etiquetas % caindo
    for k in range(5):
        fy = G - 150 + int((t*30 + k*23) % 60)
        fx = 120 + k*30 + int(math.sin(t*2 + k)*6)
        d.rectangle((fx, fy, fx + 16, fy + 10), fill=(255, 230, 80)); d.text((fx + 4, fy), "%", fill=(200, 30, 40))
    hop = 0
    for h in ctx['hits']:
        if 0 <= t - h < 0.9: hop = q(-abs(math.sin((t - h)*math.pi*3.3))*16)
    spr = face_sprite(base, t, talking)
    y0 = G - 80 + hop + jumpoff(jump) + (2 if int(beat) % 2 else 0)
    place(cv, d, spr, MX, y0)
    # carrinho
    cx = MX + 66
    d.rectangle((cx, G - 30, cx + 34, G - 12), outline=(200, 200, 210), width=2)
    d.line([(cx, G - 30), (cx - 8, G - 40)], fill=(200, 200, 210), width=2)
    d.ellipse((cx + 3, G - 10, cx + 9, G - 4), fill=(200, 200, 210)); d.ellipse((cx + 25, G - 10, cx + 31, G - 4), fill=(200, 200, 210))

def dojo_setup(ctx):
    ctx['hits'] = _title_times(ctx, ('BRUCE LEE', 'KIAI!'))
    for tt in ctx['hits']: ev('thud', tt)
    P = 60/100; k = 0
    while k*P < ctx['total'] - 1: ev('drum', k*P, k=k); k += 1

def _dojo_mascot(cv, d, base, th, t, talking, jump, ci, ctx, md=None):
    beat = t*th['bpm']/60
    # parede de madeira e pergaminho
    for k in range(6):
        d.line([(110 + k*28, G - 170), (110 + k*28, G)], fill=(90, 55, 30), width=1)
    d.rectangle((196, G - 110, 222, G - 66), fill=(240, 230, 200)); d.rectangle((194, G - 112, 224, G - 108), fill=(110, 60, 30)); d.rectangle((194, G - 68, 224, G - 64), fill=(110, 60, 30))
    for k in range(3): d.rectangle((204, G - 102 + k*11, 214, G - 99 + k*11), fill=(30, 30, 30))
    # boneco de madeira
    wx = 236
    d.rectangle((wx, G - 80, wx + 18, G), fill=(140, 90, 50)); d.rectangle((wx - 12, G - 60, wx, G - 54), fill=(120, 75, 40)); d.rectangle((wx - 10, G - 40, wx, G - 35), fill=(120, 75, 40))
    # tábua quebrando nos hits
    broke = any(0 <= t - h < 1.2 for h in ctx['hits'])
    bx, by = 150, G - 50
    if broke:
        d.rectangle((bx, by, bx + 14, by + 8), fill=(200, 160, 100)); d.rectangle((bx + 22, by + 4, bx + 36, by + 12), fill=(200, 160, 100))
    else:
        d.rectangle((bx, by, bx + 36, by + 8), fill=(200, 160, 100))
    d.rectangle((bx + 4, by + 8, bx + 8, G), fill=(80, 50, 30)); d.rectangle((bx + 28, by + 8, bx + 32, G), fill=(80, 50, 30))
    hop = 0
    for h in ctx['hits']:
        if 0 <= t - h < 0.9: hop = q(-abs(math.sin((t - h)*math.pi*3.3))*18)
    spr = face_sprite(base, t, talking)
    y0 = G - 80 + hop + jumpoff(jump) + (2 if int(beat) % 2 else 0)
    place(cv, d, spr, MX, y0)

KINDS.update({'bfriday': (wrap(_bf_mascot), bf_setup), 'dojo': (wrap(_dojo_mascot), dojo_setup)})

# ---------- 28-30/11: MEMORIAL, VILA, QUANTUM, STREET, THRILLER ----------
def thr_setup(ctx):
    ctx['hits'] = _title_times(ctx, ('THRILLER', 'RECORDE!'))
    for i, tt in enumerate(ctx['hits']): ev('applause', tt)
    P = 60/100; k = 0
    while k*P < ctx['total'] - 1: ev('drum', k*P, k=k); k += 1

def _thr_mascot(cv, d, base, th, t, talking, jump, ci, ctx, md=None):
    beat = t*th['bpm']/60
    sad = False
    # amplificadores
    for x0 in (150, 210):
        for r in range(2):
            y0_ = G - 40 - r*38
            d.rectangle((x0, y0_, x0 + 52, y0_ + 36), fill=(30, 30, 32)); d.rectangle((x0 + 3, y0_ + 3, x0 + 49, y0_ + 33), fill=(55, 55, 58))
            for cx_ in (x0 + 14, x0 + 38):
                pulse = 2 if (int(beat*2) % 2 and not sad) else 0
                d.ellipse((cx_ - 9 - pulse, y0_ + 9 - pulse, cx_ + 9 + pulse, y0_ + 27 + pulse), fill=(20, 20, 22))
                d.ellipse((cx_ - 3, y0_ + 15, cx_ + 3, y0_ + 21), fill=(90, 90, 95))
    # holofotes coloridos no alto
    cols = [(255, 80, 120), (255, 210, 60), (90, 160, 255)]
    for k in range(3):
        if sad and k != 1: continue
        lx = 140 + k*50
        on = (int(beat) + k) % 3 != 0 or sad
        if on:
            for j in range(0, 60, 3):
                f = j/60; xa = int(lx - 4 - f*20); xb = int(lx + 4 + f*20)
                if (j//3 + int(t*6)) % 2 == 0: d.line([(xa, G - 190 + j*2), (xb, G - 190 + j*2)], fill=cols[k] if not sad else (200, 200, 230), width=1)
    # pedestal de microfone
    mx = MX + 64
    d.rectangle((mx, G - 64, mx + 2, G), fill=(170, 170, 175)); d.rectangle((mx - 8, G - 3, mx + 10, G), fill=(170, 170, 175))
    d.ellipse((mx - 3, G - 74, mx + 5, G - 62), fill=(40, 40, 45))
    hop = 0
    for h in ctx['hits']:
        if 0 <= t - h < 0.9: hop = q(-abs(math.sin((t - h)*math.pi*3.3))*16)
    spr = face_sprite(base, t, talking)
    y0 = G - 80 + hop + jumpoff(jump) + (0 if sad else (2 if int(beat) % 2 else 0))
    place(cv, d, spr, MX, y0)

def hosp_setup(ctx):
    ctx['hits'] = _title_times(ctx, ('KATHERINE', 'EMMY!'))
    for tt in ctx['hits']: ev('ding', tt)
    P = 60/104*2; k = 0
    while k*P < ctx['total'] - 1: ev('tick', k*P, k=k); k += 1

def _hosp_mascot(cv, d, base, th, t, talking, jump, ci, ctx, md=None):
    beat = t*th['bpm']/60
    # monitor cardíaco
    mx0, my0 = 166, G - 110
    d.rectangle((mx0, my0, mx0 + 70, my0 + 46), fill=(60, 64, 70)); d.rectangle((mx0 + 4, my0 + 4, mx0 + 66, my0 + 40), fill=(10, 25, 20))
    pts = []
    for x in range(62):
        ph = (x + int(t*40)) % 31
        yy = 22 + (-14 if ph == 10 else (10 if ph == 12 else (-4 if ph == 8 else 0)))
        pts.append((mx0 + 4 + x, my0 + yy))
    d.line(pts, fill=(80, 255, 120), width=1)
    d.rectangle((mx0 + 32, my0 + 46, mx0 + 36, G), fill=(120, 124, 130)); d.rectangle((mx0 + 20, G - 3, mx0 + 48, G), fill=(120, 124, 130))
    # cruz vermelha
    d.rectangle((250, G - 150, 258, G - 126), fill=(230, 50, 60)); d.rectangle((242, G - 142, 266, G - 134), fill=(230, 50, 60))
    # troféu dourado genérico
    tx, ty = 246, G - 36
    d.rectangle((tx + 6, ty + 26, tx + 20, ty + 36), fill=(120, 90, 40))
    d.rectangle((tx + 11, ty + 14, tx + 15, ty + 26), fill=(240, 200, 70))
    d.ellipse((tx + 3, ty, tx + 23, ty + 18), fill=(250, 210, 80))
    if int(t*3) % 2: d.rectangle((tx + 7, ty + 4, tx + 9, ty + 6), fill=(255, 255, 220))
    hop = 0
    for h in ctx['hits']:
        if 0 <= t - h < 0.9: hop = q(-abs(math.sin((t - h)*math.pi*3.3))*16)
    spr = face_sprite(base, t, talking)
    y0 = G - 80 + hop + jumpoff(jump) + (2 if int(beat) % 2 else 0)
    place(cv, d, spr, MX, y0)
    # estetoscópio no pescoço
    d.arc((MX + 14, y0 + 62, MX + 46, y0 + 88), 0, 180, fill=(60, 60, 70), width=2)
    d.ellipse((MX + 40, y0 + 80, MX + 48, y0 + 88), fill=(180, 180, 190))

def fos_setup(ctx):
    ctx['hits'] = _title_times(ctx, ('LUCY', 'DE PÉ!'))
    for tt in ctx['hits']: ev('chime', tt)
    P = 60/96*2; k = 0
    while k*P < ctx['total'] - 1: ev('tick', k*P, k=k); k += 1

def _fos_mascot(cv, d, base, th, t, talking, jump, ci, ctx, md=None):
    beat = t*th['bpm']/60
    # dunas e cacto
    d.polygon([(110, G), (170, G - 40), (230, G - 10), (270, G - 50), (270, G)], fill=(210, 160, 100))
    # ossos no chão (revelados aos poucos)
    s0 = ctx['cards'][min(ci, len(ctx['cards']) - 1)][0]
    rev = min(1.0, (t - s0)/2.0) if ci >= 1 else 0.3
    bx, by = 172, G - 14
    bones = [(0, 0, 22, 4), (26, -4, 40, 0), (6, -10, 18, -6), (44, 0, 64, 4), (30, 6, 46, 10)]
    for k, (a, b, c, e) in enumerate(bones):
        if k/len(bones) <= rev:
            d.rectangle((bx + a, by + b, bx + c, by + e), fill=(245, 235, 210))
            d.ellipse((bx + a - 2, by + b - 2, bx + a + 3, by + e + 2), fill=(245, 235, 210)); d.ellipse((bx + c - 3, by + b - 2, bx + c + 2, by + e + 2), fill=(245, 235, 210))
    # pincel de arqueólogo balançando
    sw = int(math.sin(t*6)*6)
    d.line([(bx + 30 + sw, by - 30), (bx + 36 + sw, by - 6)], fill=(140, 90, 50), width=2)
    d.rectangle((bx + 34 + sw, by - 8, bx + 40 + sw, by - 2), fill=(230, 200, 120))
    # gravador de fita (tela 2)
    if ci == 2:
        rx, ry = 236, G - 22
        d.rectangle((rx, ry, rx + 30, ry + 18), fill=(50, 50, 55)); d.ellipse((rx + 4, ry + 4, rx + 12, ry + 12), fill=(200, 200, 200)); d.ellipse((rx + 18, ry + 4, rx + 26, ry + 12), fill=(200, 200, 200))
        nx = rx + 10 + int((t*20) % 20); ny = ry - 10 - int((t*15) % 20)
        d.rectangle((nx, ny, nx + 3, ny + 3), fill=(255, 220, 90)); d.rectangle((nx + 3, ny - 7, nx + 4, ny), fill=(255, 220, 90))
    hop = 0
    for h in ctx['hits']:
        if 0 <= t - h < 0.9: hop = q(-abs(math.sin((t - h)*math.pi*3.3))*16)
    spr = face_sprite(base, t, talking)
    y0 = G - 80 + hop + jumpoff(jump) + (2 if int(beat) % 2 else 0)
    place(cv, d, spr, MX, y0)

def mem_setup(ctx):
    ctx['hits'] = _title_times(ctx, ('CHAPECOENSE', 'HOMENAGEM'))
    for tt in ctx['hits']: ev('chime', tt)

def _mem_mascot(cv, d, base, th, t, talking, jump, ci, ctx, md=None):
    # bandeira verde e branca ondulando
    fx, fy = 206, G - 96
    d.rectangle((fx - 2, fy, fx, G), fill=(200, 200, 205))
    for j in range(0, 50, 2):
        w = int(math.sin(t*3 + j*0.15)*3)
        col = (20, 140, 70) if (j//10) % 2 == 0 else (240, 240, 240)
        d.rectangle((fx + j, fy + w, fx + j + 2, fy + 24 + w), fill=col)
    # velas acesas
    for k in range(5):
        vx = 140 + k*24; vy = G - 22 - (k % 2)*4
        d.rectangle((vx, vy, vx + 6, G), fill=(245, 240, 225))
        fl = 1 if int(t*7 + k) % 2 else 0
        d.ellipse((vx, vy - 9 - fl, vx + 6, vy - 1), fill=(255, 180, 60)); d.ellipse((vx + 2, vy - 6 - fl, vx + 4, vy - 2), fill=(255, 250, 210))
    spr = face_sprite(base, t, talking)
    y0 = G - 80 + jumpoff(jump)
    place(cv, d, spr, MX, y0)
    # fita de luto verde no peito
    d.polygon([(MX + 26, y0 + 58), (MX + 34, y0 + 58), (MX + 38, y0 + 72), (MX + 30, y0 + 64), (MX + 22, y0 + 72)], fill=(20, 140, 70))

def vila_setup(ctx):
    ctx['hits'] = _title_times(ctx, ('CHESPIRITO', 'SUCESSO!'))
    for tt in ctx['hits']: ev('applause', tt)
    P = 60/112; k = 0
    while k*P < ctx['total'] - 1: ev('blip', k*P, k=k); k += 1

def _vila_mascot(cv, d, base, th, t, talking, jump, ci, ctx, md=None):
    beat = t*th['bpm']/60
    # muro de tijolos do pátio
    for r in range(6):
        for c in range(6):
            bx = 130 + c*24 + (12 if r % 2 else 0); by = G - 120 + r*12
            if bx < 268: d.rectangle((bx, by, min(bx + 22, 268), by + 10), fill=(180, 110, 80))
    # barril de madeira
    bx, by = 196, G - 56
    d.rectangle((bx, by, bx + 40, G), fill=(150, 95, 50))
    for k in range(4): d.line([(bx + 6 + k*9, by), (bx + 6 + k*9, G)], fill=(110, 70, 35), width=1)
    for yy in (by + 8, G - 10): d.rectangle((bx - 2, yy, bx + 42, yy + 4), fill=(90, 90, 95))
    d.ellipse((bx, by - 6, bx + 40, by + 6), fill=(120, 75, 40))
    # sanduíche pulando nos hits
    hop2 = 0
    for h in ctx['hits']:
        if 0 <= t - h < 0.8: hop2 = int(-abs(math.sin((t - h)*math.pi*2.5))*14)
    sx, sy = 150, G - 20 + hop2
    d.rectangle((sx, sy, sx + 22, sy + 5), fill=(225, 180, 110)); d.rectangle((sx, sy + 5, sx + 22, sy + 8), fill=(240, 150, 150)); d.rectangle((sx, sy + 8, sx + 22, sy + 13), fill=(225, 180, 110))
    hop = 0
    for h in ctx['hits']:
        if 0 <= t - h < 0.9: hop = q(-abs(math.sin((t - h)*math.pi*3.3))*16)
    spr = face_sprite(base, t, talking)
    y0 = G - 80 + hop + jumpoff(jump) + (2 if int(beat) % 2 else 0)
    place(cv, d, spr, MX, y0)

def qua_setup(ctx):
    ctx['hits'] = _title_times(ctx, ('SCHRODINGER', 'VIVO E MORTO?'))
    for tt in ctx['hits']: ev('ding', tt)
    P = 60/96; k = 0
    while k*P < ctx['total'] - 1: ev('tick', k*P, k=k); k += 1

def _qua_mascot(cv, d, base, th, t, talking, jump, ci, ctx, md=None):
    beat = t*th['bpm']/60
    # caixa fechada
    bx, by = 178, G - 60
    d.rectangle((bx, by, bx + 70, G), fill=(170, 125, 70)); d.rectangle((bx - 4, by - 8, bx + 74, by), fill=(150, 105, 55))
    d.line([(bx, by + 20), (bx + 70, by + 20)], fill=(140, 100, 50), width=1)
    # simbolo de alerta
    d.polygon([(bx + 35, by + 26), (bx + 47, by + 48), (bx + 23, by + 48)], fill=(250, 210, 40)); d.rectangle((bx + 34, by + 32, bx + 36, by + 41), fill=(30, 30, 30)); d.rectangle((bx + 34, by + 43, bx + 36, by + 45), fill=(30, 30, 30))
    # orelhas de gato aparecendo e sumindo (superposição)
    vis = (math.sin(t*2.2) > 0)
    alpha_col = (60, 60, 65) if vis else (110, 110, 140)
    for ex in (bx + 22, bx + 42):
        d.polygon([(ex, by - 8), (ex + 6, by - 22), (ex + 12, by - 8)], fill=alpha_col if vis or int(t*10) % 2 else (40, 40, 60))
    # pontos de interrogação flutuando
    for k in range(3):
        qx = 140 + k*40; qy = G - 140 - int(((t*20 + k*25) % 50))
        d.text((qx, qy), "?", fill=(150, 220, 255))
    hop = 0
    for h in ctx['hits']:
        if 0 <= t - h < 0.9: hop = q(-abs(math.sin((t - h)*math.pi*3.3))*16)
    spr = face_sprite(base, t, talking)
    y0 = G - 80 + hop + jumpoff(jump) + (2 if int(beat) % 2 else 0)
    place(cv, d, spr, MX, y0)

def str_setup(ctx):
    ctx['hits'] = _title_times(ctx, ('PAUL WALKER', 'LEGADO'))
    for tt in ctx['hits']: ev('chime', tt)
    for k in range(int(ctx['total']//3)): ev('engine', 1.0 + k*3, dur=1.2)

def _str_mascot(cv, d, base, th, t, talking, jump, ci, ctx, md=None):
    beat = t*th['bpm']/60
    # palmeiras
    for px in (150, 236):
        d.rectangle((px, G - 110, px + 4, G), fill=(110, 75, 40))
        for k in range(5):
            ang = -1.2 + k*0.6
            d.line([(px + 2, G - 110), (px + 2 + int(math.cos(ang)*22), G - 110 + int(math.sin(ang)*10) + 6)], fill=(40, 140, 70), width=3)
    # estrada com faixa
    d.rectangle((0, G - 6, 270, G), fill=(50, 50, 55))
    for k in range(9):
        lx = int((k*36 - t*120) % 300) - 30
        d.rectangle((lx, G - 4, lx + 16, G - 3), fill=(240, 220, 90))
    # carro esportivo passando
    cx = int((t*90) % 420) - 120
    d.rectangle((cx, G - 20, cx + 54, G - 10), fill=(230, 50, 50)); d.polygon([(cx + 12, G - 20), (cx + 20, G - 30), (cx + 38, G - 30), (cx + 46, G - 20)], fill=(200, 40, 40))
    d.rectangle((cx + 22, G - 28, cx + 36, G - 21), fill=(160, 210, 240))
    for wx in (cx + 8, cx + 40): d.ellipse((wx, G - 14, wx + 10, G - 4), fill=(25, 25, 25))
    hop = 0
    for h in ctx['hits']:
        if 0 <= t - h < 0.9: hop = q(-abs(math.sin((t - h)*math.pi*3.3))*12)
    spr = face_sprite(base, t, talking)
    y0 = G - 86 + hop + jumpoff(jump)
    place(cv, d, spr, MX, y0)

KINDS.update({'thriller': (wrap(_thr_mascot), thr_setup), 'memorial': (wrap(_mem_mascot), mem_setup), 'vila': (wrap(_vila_mascot), vila_setup), 'quantum': (wrap(_qua_mascot), qua_setup), 'street': (wrap(_str_mascot), str_setup)})

# ---------- 1-4/12: LACO, MONTGOMERY, MEDELLIN, SAMBA, IMPERIO, DISCO, OZZY, CACTO, CD, JAYZ, ASTRO, OUTDOOR ----------
def _hopv(ctx, t, a=16):
    hop = 0
    for h in ctx['hits']:
        if 0 <= t - h < 0.9: hop = q(-abs(math.sin((t - h)*math.pi*3.3))*a)
    return hop

def _beat_setup(names, snd, bpm=100, k_snd='tick'):
    def s(ctx):
        ctx['hits'] = _title_times(ctx, names)
        for tt in ctx['hits']: ev(snd, tt)
        P = 60/bpm; k = 0
        while k*P < ctx['total'] - 1: ev(k_snd, k*P, k=k); k += 1
    return s

def _std_place(cv, d, base, th, t, talking, jump, ci, ctx, a=16):
    beat = t*th['bpm']/60
    spr = face_sprite(base, t, talking)
    y0 = G - 80 + _hopv(ctx, t, a) + jumpoff(jump) + (2 if int(beat) % 2 else 0)
    place(cv, d, spr, MX, y0)
    return y0

# --- 1/12 AIDS: laco vermelho pulsando, coracoes subindo, maos de apoio
def _laco_mascot(cv, d, base, th, t, talking, jump, ci, ctx, md=None):
    pul = 1 if int(t*2) % 2 else 0
    cx, cy = 206, G - 150
    red = (230, 40, 60)
    d.ellipse((cx - 14 - pul, cy - 14 - pul, cx + 14 + pul, cy + 14 + pul), outline=red, width=6)
    d.line([(cx, cy + 12), (cx - 22, cy + 70)], fill=red, width=7); d.line([(cx, cy + 12), (cx + 22, cy + 70)], fill=red, width=7)
    d.line([(cx - 10, cy + 30), (cx + 10, cy + 46)], fill=dark(red, .75), width=2)
    for k in range(4):
        hx = 150 + k*34 + int(math.sin(t*2 + k)*4); hy = G - 20 - int((t*22 + k*40) % 150)
        d.rectangle((hx, hy, hx + 3, hy + 3), fill=(255, 120, 140)); d.rectangle((hx + 5, hy, hx + 8, hy + 3), fill=(255, 120, 140)); d.rectangle((hx, hy + 3, hx + 8, hy + 5), fill=(255, 120, 140)); d.rectangle((hx + 2, hy + 5, hx + 6, hy + 7), fill=(255, 120, 140))
    for k in range(3):
        vx = 160 + k*30; d.rectangle((vx, G - 18, vx + 6, G), fill=(245, 240, 225))
        fl = 1 if int(t*7 + k) % 2 else 0; d.ellipse((vx, G - 27 - fl, vx + 6, G - 19), fill=(255, 180, 60))
    y0 = _std_place(cv, d, base, th, t, talking, jump, ci, ctx)
    d.polygon([(MX + 30, y0 + 58), (MX + 36, y0 + 58), (MX + 40, y0 + 70), (MX + 33, y0 + 64), (MX + 26, y0 + 70)], fill=red)

# --- 1/12 Rosa Parks: interior de onibus, janela com cidade passando, banco destacado
def _mont_mascot(cv, d, base, th, t, talking, jump, ci, ctx, md=None):
    wx0, wy0 = 138, G - 150
    d.rectangle((wx0 - 4, wy0 - 4, wx0 + 124, wy0 + 64), fill=(70, 80, 70)); d.rectangle((wx0, wy0, wx0 + 120, wy0 + 60), fill=(150, 190, 220))
    for k in range(5):
        bx = int((k*44 - t*28) % 200) - 40
        h = 20 + (k*13) % 28
        x1, x2 = max(wx0, wx0 + bx), min(wx0 + 120, wx0 + bx + 34)
        if x2 > x1: d.rectangle((x1, wy0 + 60 - h, x2, wy0 + 60), fill=(110 + k*12, 100, 100 - k*8))
    for k in range(2):
        sx = 144 + k*66
        d.rectangle((sx, G - 70, sx + 14, G - 22), fill=(150, 60, 50)); d.rectangle((sx, G - 30, sx + 56, G - 18), fill=(170, 70, 55)); d.rectangle((sx + 4, G - 18, sx + 8, G), fill=(60, 60, 65)); d.rectangle((sx + 48, G - 18, sx + 52, G), fill=(60, 60, 65))
    glow = 1 if int(t*3) % 2 else 0
    sx = 210
    d.rectangle((sx - 3, G - 74, sx + 17, G - 66), fill=(255, 225, 120) if glow else (230, 190, 90))
    d.rectangle((sx, G - 66, sx + 14, G - 22), fill=(60, 120, 180)); d.rectangle((sx, G - 30, sx + 56, G - 18), fill=(70, 130, 190))
    d.line([(138, G - 82), (262, G - 82)], fill=(190, 190, 195), width=2)
    for k in range(4): d.line([(150 + k*30, G - 82), (150 + k*30, G - 74)], fill=(190, 190, 195), width=1)
    _std_place(cv, d, base, th, t, talking, jump, ci, ctx)

# --- 1/12 Medellin: montanhas com casinhas, teleferico andando no cabo
def _med_mascot(cv, d, base, th, t, talking, jump, ci, ctx, md=None):
    d.polygon([(120, G), (170, G - 90), (210, G - 60), (250, G - 120), (270, G - 100), (270, G)], fill=(70, 110, 80))
    pal = [(230, 120, 90), (240, 200, 90), (120, 170, 220), (235, 235, 230), (200, 90, 110)]
    for r in range(5):
        for c in range(8):
            hx = 134 + c*15 + r*3; hy = G - 14 - r*14 - c*2
            if hx < 262: d.rectangle((hx, hy, hx + 10, hy + 8), fill=pal[(r*3 + c) % 5]); d.rectangle((hx, hy - 2, hx + 10, hy), fill=dark(pal[(r*3 + c) % 5], .7))
    d.line([(130, G - 150), (266, G - 110)], fill=(60, 60, 66), width=1)
    p = (t*0.12) % 1; px = int(130 + 136*p); py = int(G - 150 + 40*p)
    d.line([(px, py), (px, py + 8)], fill=(60, 60, 66), width=1)
    d.rectangle((px - 8, py + 8, px + 8, py + 22), fill=(230, 60, 60)); d.rectangle((px - 5, py + 11, px + 5, py + 16), fill=(180, 220, 240))
    for k in range(3):
        cxx = int((k*100 + t*6) % 330) - 40; d.ellipse((cxx, G - 190 + k*8, cxx + 40, G - 176 + k*8), fill=(235, 238, 245))
    _std_place(cv, d, base, th, t, talking, jump, ci, ctx)

# --- 2/12 Dom Pedro II: cortina, camera de daguerreotipo com flash, coroa e livros
def _imp_mascot(cv, d, base, th, t, talking, jump, ci, ctx, md=None):
    d.rectangle((126, G - 170, 270, G - 120), fill=(140, 20, 40))
    for k in range(8): d.rectangle((126 + k*18, G - 170, 128 + k*18, G - 120), fill=(110, 12, 30))
    d.rectangle((126, G - 124, 270, G - 120), fill=(230, 190, 70))
    cx = 200
    d.rectangle((cx, G - 70, cx + 40, G - 36), fill=(110, 80, 50)); d.rectangle((cx + 40, G - 62, cx + 52, G - 44), fill=(60, 60, 66)); d.ellipse((cx + 44, G - 58, cx + 54, G - 48), fill=(150, 200, 230))
    d.line([(cx + 8, G - 36), (cx - 2, G), ], fill=(80, 60, 40), width=2); d.line([(cx + 32, G - 36), (cx + 42, G)], fill=(80, 60, 40), width=2)
    if int(t*1.4) % 4 == 0 and (t*1.4) % 1 < 0.18: d.rectangle((cx + 50, G - 66, cx + 80, G - 40), fill=(255, 255, 230))
    for k in range(3): d.rectangle((150, G - 10 - k*9, 186 - k*4, G - 2 - k*9), fill=[(60, 90, 160), (160, 70, 70), (70, 130, 80)][k])
    bob = int(math.sin(t*3)*2)
    d.polygon([(154, G - 98 + bob), (158, G - 112 + bob), (164, G - 102 + bob), (170, G - 114 + bob), (176, G - 102 + bob), (182, G - 112 + bob), (186, G - 98 + bob)], fill=(250, 210, 70))
    d.rectangle((154, G - 98 + bob, 186, G - 92 + bob), fill=(230, 180, 50))
    _std_place(cv, d, base, th, t, talking, jump, ci, ctx)

# --- 2/12 Samba: reaproveita o palco de percussao do timbal com outras batidas
# --- 2/12 Britney (pop generico): bola de espelhos, microfone, luzes
def _disc_mascot(cv, d, base, th, t, talking, jump, ci, ctx, md=None):
    bx, by = 206, G - 150
    d.line([(bx, G - 200), (bx, by - 20)], fill=(150, 150, 160), width=1)
    d.ellipse((bx - 20, by - 20, bx + 20, by + 20), fill=(200, 205, 220))
    for k in range(16):
        a = k*0.5 + t*1.6; px = bx + int(math.cos(a)*16); py = by + int(math.sin(a*1.3)*14)
        d.rectangle((px, py, px + 3, py + 3), fill=(255, 255, 255) if k % 2 else (255, 150, 220))
    for k in range(10):
        a = k*0.63 + t*0.8; r = 50 + (k % 3)*14
        sx = bx + int(math.cos(a)*r); sy = G - 40 + int(math.sin(a)*(r*0.35))
        if (int(t*5) + k) % 3: d.rectangle((sx, sy, sx + 2, sy + 2), fill=(255, 190, 240))
    d.rectangle((250, G - 60, 252, G), fill=(170, 170, 175)); d.ellipse((246, G - 72, 256, G - 60), fill=(40, 40, 46))
    cols = [(255, 80, 190), (120, 90, 255), (80, 220, 255)]
    for k in range(3):
        if (int(t*3) + k) % 3 != 0:
            for j in range(0, 60, 4): d.line([(140 + k*48 - j//3, G - 190 + j*2), (146 + k*48 + j//3, G - 190 + j*2)], fill=cols[k], width=1)
    _std_place(cv, d, base, th, t, talking, jump, ci, ctx)

# --- 3/12 Juliette (generico): cacto florido, barra de votos enchendo, confete
def _cac_mascot(cv, d, base, th, t, talking, jump, ci, ctx, md=None):
    px, py = 214, G - 50
    d.rectangle((px, py + 30, px + 36, G), fill=(200, 110, 70)); d.rectangle((px - 3, py + 26, px + 39, py + 32), fill=(170, 90, 55))
    d.rectangle((px + 12, py - 26, px + 24, py + 26), fill=(60, 160, 90)); d.rectangle((px - 2, py - 6, px + 12, py + 2), fill=(60, 160, 90)); d.rectangle((px - 2, py - 18, px + 4, py - 6), fill=(60, 160, 90))
    d.rectangle((px + 24, py - 12, px + 38, py - 4), fill=(60, 160, 90)); d.rectangle((px + 32, py - 24, px + 38, py - 12), fill=(60, 160, 90))
    nb = min(3, ci + 1)
    for k in range(nb):
        fx, fy = [(px + 16, py - 34), (px - 2, py - 24), (px + 34, py - 30)][k]
        d.ellipse((fx - 4, fy - 4, fx + 4, fy + 4), fill=(255, 130, 190)); d.rectangle((fx - 1, fy - 1, fx + 1, fy + 1), fill=(255, 230, 120))
    s0 = ctx['cards'][min(ci, len(ctx['cards']) - 1)][0]
    fill = clamp((t - s0)/2.0) if ci >= 2 else 0.1
    d.rectangle((140, G - 150, 264, G - 138), fill=(50, 40, 70)); d.rectangle((142, G - 148, 142 + int(120*fill*0.9), G - 140), fill=(255, 200, 80))
    for k in range(10):
        cx_ = 140 + (k*29 + int(t*20)) % 124; cy_ = G - 130 + int((t*30 + k*17) % 90)
        d.rectangle((cx_, cy_, cx_ + 2, cy_ + 3), fill=[(255, 90, 140), (255, 210, 70), (90, 200, 255)][k % 3])
    _std_place(cv, d, base, th, t, talking, jump, ci, ctx)

# --- 3/12 PlayStation (console generico): disco girando, cartuchos saindo de cena
def _cd_mascot(cv, d, base, th, t, talking, jump, ci, ctx, md=None):
    bx, by = 160, G - 50
    d.rectangle((bx, by, bx + 90, by + 40), fill=(160, 162, 170)); d.rectangle((bx + 4, by + 4, bx + 86, by + 20), fill=(120, 122, 130))
    d.ellipse((bx + 26, by - 8, bx + 64, by + 10), fill=(220, 225, 235)); d.ellipse((bx + 41, by - 1, bx + 49, by + 4), fill=(90, 90, 100))
    ang = t*6
    d.line([(bx + 45, by - 2), (bx + 45 + int(math.cos(ang)*16), by - 2 + int(math.sin(ang)*5))], fill=(120, 200, 255), width=2)
    d.rectangle((bx + 8, by + 28, bx + 24, by + 32), fill=(70, 70, 76)); d.rectangle((bx + 70, by + 26, bx + 76, by + 30), fill=(90, 220, 120) if int(t*2) % 2 else (40, 100, 55))
    for k in range(3):
        kx = 266 - int((t*40 + k*45) % 170); ky = G - 160 + k*10 - int(((t*40 + k*45) % 170)*0.15)
        d.rectangle((kx, ky, kx + 16, ky + 12), fill=(90, 90, 98)); d.rectangle((kx + 3, ky + 3, kx + 13, ky + 7), fill=(200, 200, 70))
    px, py = 200, G - 110
    d.rectangle((px, py, px + 44, py + 18), fill=(80, 82, 90)); d.rectangle((px + 6, py + 6, px + 16, py + 10), fill=(170, 172, 180)); d.rectangle((px + 9, py + 3, px + 13, py + 13), fill=(170, 172, 180))
    d.ellipse((px + 28, py + 4, px + 34, py + 10), fill=(120, 190, 255)); d.ellipse((px + 36, py + 4, px + 42, py + 10), fill=(255, 130, 130))
    _std_place(cv, d, base, th, t, talking, jump, ci, ctx)

# --- 4/12 Astronauta (Jin): lua, foguete, estrelas piscando, capacete flutuando
def _ast_mascot(cv, d, base, th, t, talking, jump, ci, ctx, md=None):
    for k in range(16):
        sx = (k*47) % 130 + 134; sy = (k*29) % 150 + G - 190
        if (int(t*4) + k) % 4: d.rectangle((sx, sy, sx + 1, sy + 1), fill=(255, 255, 255))
    d.ellipse((190, G - 168, 250, G - 108), fill=(235, 230, 215)); d.ellipse((204, G - 154, 214, G - 144), fill=(205, 200, 185)); d.ellipse((226, G - 130, 238, G - 118), fill=(205, 200, 185))
    p = (t*0.07) % 1; rx = int(140 + 120*p); ry = int(G - 20 - 150*p)
    d.rectangle((rx, ry, rx + 8, ry + 20), fill=(235, 235, 240)); d.polygon([(rx, ry), (rx + 8, ry), (rx + 4, ry - 8)], fill=(230, 60, 80)); d.polygon([(rx - 4, ry + 20), (rx, ry + 12), (rx, ry + 20)], fill=(230, 60, 80)); d.polygon([(rx + 12, ry + 20), (rx + 8, ry + 12), (rx + 8, ry + 20)], fill=(230, 60, 80))
    if int(t*12) % 2: d.polygon([(rx + 1, ry + 20), (rx + 7, ry + 20), (rx + 4, ry + 32)], fill=(255, 190, 60))
    hy = G - 40 + int(math.sin(t*2)*4)
    d.ellipse((150, hy - 18, 184, hy + 14), fill=(235, 240, 250)); d.ellipse((156, hy - 12, 178, hy + 6), fill=(60, 80, 140)); d.rectangle((160, hy - 9, 166, hy - 5), fill=(150, 190, 255))
    _std_place(cv, d, base, th, t, talking, jump, ci, ctx)

# --- 4/12 Propaganda: outdoor, megafone, lampada
def _out_mascot(cv, d, base, th, t, talking, jump, ci, ctx, md=None):
    d.rectangle((160, G - 72, 164, G), fill=(90, 90, 96)); d.rectangle((240, G - 72, 244, G), fill=(90, 90, 96))
    d.rectangle((140, G - 150, 264, G - 72), fill=(40, 40, 46))
    cols = [(255, 90, 90), (255, 210, 70), (90, 200, 255), (120, 230, 140)]
    sel = int(t*1.2) % 4
    d.rectangle((144, G - 146, 260, G - 76), fill=cols[sel])
    d.ellipse((190, G - 130, 214, G - 106), fill=(255, 255, 255)); d.rectangle((150, G - 96, 250, G - 90), fill=(255, 255, 255)); d.rectangle((150, G - 86, 220, G - 82), fill=(255, 255, 255))
    for k in range(5): d.rectangle((146 + k*24, G - 150, 154 + k*24, G - 146), fill=(255, 245, 190) if (int(t*4) + k) % 2 else (120, 110, 70))
    mx, my = 250, G - 30
    d.polygon([(mx, my), (mx + 18, my - 12), (mx + 18, my + 12)], fill=(240, 200, 60)); d.rectangle((mx - 8, my - 4, mx, my + 4), fill=(80, 80, 90))
    for k in range(3):
        if (int(t*5) + k) % 3: d.arc((mx + 14 + k*9, my - 10 - k*3, mx + 26 + k*9, my + 10 + k*3), -60, 60, fill=(255, 255, 255), width=1)
    _std_place(cv, d, base, th, t, talking, jump, ci, ctx)

def _mk(names, snd, bpm=100): return _beat_setup(names, snd, bpm)
KINDS.update({
 'laco': (wrap(_laco_mascot), _mk(('DEZEMBRO VERMELHO', '1º DE DEZEMBRO'), 'chime', 88)),
 'montgomery': (wrap(_mont_mascot), _mk(('ROSA PARKS', 'NÃO!'), 'ding', 92)),
 'medellin': (wrap(_med_mascot), _mk(('MEDELLÍN', 'O FIM'), 'ding', 90)),
 'samba': (wrap(_tim_mascot), _mk(('DIA DO SAMBA', 'ARY BARROSO'), 'applause', 104)),
 'imperio': (wrap(_imp_mascot), _mk(('DOM PEDRO II', '49 ANOS'), 'chime', 96)),
 'disco': (wrap(_disc_mascot), _mk(('BRITNEY', 'PRINCESA DO POP'), 'applause', 112)),
 'ozzy': (wrap(_rock_mascot), _mk(('OZZY', 'PRÍNCIPE DAS TREVAS'), 'applause', 100)),
 'cacto': (wrap(_cac_mascot), _mk(('JULIETTE', '90,15%'), 'applause', 104)),
 'cd': (wrap(_cd_mascot), _mk(('PLAYSTATION', 'O CD VENCEU'), 'blip', 112)),
 'jayz': (wrap(_hiphop_mascot), _mk(('JAY-Z', 'BILIONÁRIO'), 'applause', 90)),
 'astro': (wrap(_ast_mascot), _mk(('JIN', 'THE ASTRONAUT'), 'chime', 96)),
 'outdoor': (wrap(_out_mascot), _mk(('PROPAGANDA', 'DESDE 1936'), 'ding', 108)),
})


# --- 5/12 Disney: bancada de animação (folhas de papel virando, lápis, estrelas) + castelo genérico ao fundo
def _anim_mascot(cv, d, base, th, t, talking, jump, ci, ctx, md=None):
    for k, (x0, h) in enumerate(((150, 60), (176, 90), (204, 70), (232, 100), (258, 56))):   # castelo de conto de fadas (genérico)
        d.rectangle((x0, G - h, x0 + 20, G), fill=(95, 105, 170)); d.polygon([(x0 - 2, G - h), (x0 + 10, G - h - 22), (x0 + 22, G - h)], fill=(190, 60, 90))
        d.rectangle((x0 + 7, G - 16, x0 + 13, G), fill=(40, 40, 80))
    fr = int(t*6) % 4
    px, py = 140, G - 70
    d.rectangle((px, py, px + 70, py + 50), fill=(245, 240, 225), outline=(60, 50, 40))
    # desenho animado: bolinha quicando em 4 quadros
    ox = [10, 26, 42, 56][fr]; oy = [30, 12, 24, 8][fr]
    d.ellipse((px + ox, py + oy, px + ox + 10, py + oy + 10), fill=(230, 60, 70))
    for k in range(4): d.rectangle((px + 4 + k*16, py + 54, px + 14 + k*16, py + 60), fill=(245, 200, 60) if k == fr else (90, 80, 70))
    for k in range(5):   # estrelinhas de ideia
        sx = 130 + k*30 + int(math.sin(t*2 + k)*3); sy = G - 120 - int((t*20 + k*28) % 70)
        d.rectangle((sx, sy, sx + 4, sy + 4), fill=(255, 235, 120)); d.rectangle((sx + 1, sy - 2, sx + 3, sy + 6), fill=(255, 235, 120))
    _std_place(cv, d, base, th, t, talking, jump, ci, ctx)

# --- 5/12 Mandela: janela de cela com grades que se abrem no meio do vídeo, pomba da paz, urna
def _esp_mascot(cv, d, base, th, t, talking, jump, ci, ctx, md=None):
    free = ci >= 2
    wx, wy = 150, G - 150
    d.rectangle((wx - 6, wy - 6, wx + 96, wy + 86), fill=(60, 60, 70)); d.rectangle((wx, wy, wx + 90, wy + 80), fill=(250, 200, 120) if free else (90, 100, 130))
    if free: d.ellipse((wx + 30, wy + 40, wx + 62, wy + 72), fill=(255, 240, 170))
    gap = min(1.0, max(0.0, (t - ctx['cards'][2][0]) / 1.2)) if free else 0.0
    for k in range(5):
        bx = wx + 8 + k*18
        if free: bx += (-1 if k < 2 else (1 if k > 2 else 0)) * int(gap*30)
        if free and k == 2: continue
        d.rectangle((bx, wy, bx + 4, wy + 80), fill=(40, 40, 50))
    if free:   # pomba voando
        dx = 250 + int(math.sin(t*1.5)*10); dy = G - 140 + int(math.sin(t*3)*6); wing = 1 if int(t*6) % 2 else -1
        d.rectangle((dx, dy, dx + 14, dy + 6), fill=(250, 250, 250)); d.rectangle((dx + 12, dy - 2, dx + 18, dy + 2), fill=(250, 250, 250))
        d.polygon([(dx + 4, dy), (dx + 10, dy - 12*wing), (dx + 12, dy)], fill=(235, 235, 245))
    ux = 270; d.rectangle((ux, G - 30, ux + 28, G), fill=(70, 100, 160)); d.rectangle((ux + 8, G - 34, ux + 20, G - 30), fill=(30, 30, 50))
    d.rectangle((ux + 6, G - 46 + int(math.sin(t*3)*2), ux + 22, G - 36), fill=(245, 245, 250))
    _std_place(cv, d, base, th, t, talking, jump, ci, ctx, a=6)

# --- 6/12 Santos rebaixado: placar, gol com rede, tabela com zona de rebaixamento e marcador que cai
def _queda_mascot(cv, d, base, th, t, talking, jump, ci, ctx, md=None):
    tg = [1, 1, 3, 4, 7, 7]
    def row(i): return tg[min(i, len(tg) - 1)]
    k0 = ctx['cards'][ci][0]; pr = row(ci - 1) if ci > 0 else row(0)
    pos = pr + (row(ci) - pr) * min(1.0, max(0.0, (t - k0) / 0.9))
    tx, ty, rh = 222, G - 140, 10
    for i in range(8):
        red = i >= 4
        d.rectangle((tx, ty + i*rh, tx + 32, ty + i*rh + rh - 2), fill=(170, 40, 50) if red else (60, 70, 100))
    fall = ci >= 4
    mx = tx - 6 + (int(math.sin(t*14)*2) if fall else 0); my = ty + int(pos*rh) - 1
    d.rectangle((mx, my, mx + 44, my + rh), fill=(245, 245, 250), outline=(20, 20, 30))
    f0 = font(PS2, 8); d.text((tx + 6, ty + 4*rh + 1), 'Z4', font=f0, fill=(255, 220, 220))
    bx, by = 84, G - 140
    d.rectangle((bx, by, bx + 100, by + 32), fill=(22, 22, 32), outline=(235, 235, 240))
    f1 = font(PS2, 14); sc = '1 X 2' if ci >= 4 else '0 X 0'
    d.text((bx + 50 - f1.getlength(sc)/2, by + 8), sc, font=f1, fill=(255, 90, 90) if (ci >= 4 and int(t*3) % 2) else (255, 255, 255))
    gx, gy = 96, G - 62
    d.rectangle((gx, gy, gx + 6, G), fill=(245, 245, 245)); d.rectangle((gx + 84, gy, gx + 90, G), fill=(245, 245, 245)); d.rectangle((gx, gy, gx + 90, gy + 6), fill=(245, 245, 245))
    for k in range(1, 6): d.line([(gx + 6 + k*14, gy + 6), (gx + 6 + k*14, G)], fill=(150, 150, 165), width=1)
    for k in range(1, 4): d.line([(gx + 6, gy + 6 + k*15), (gx + 84, gy + 6 + k*15)], fill=(150, 150, 165), width=1)
    bxp = 176 if ci < 4 else 128 + int(math.sin(t*2)*3); byp = G - 12 - (int(abs(math.sin(t*3))*8) if ci < 4 else 0)
    d.ellipse((bxp, byp, bxp + 12, byp + 12), fill=(250, 250, 250), outline=(30, 30, 40))
    _std_place(cv, d, base, th, t, talking, jump, ci, ctx, a=4)

# --- 7/12 Pearl Harbor: porto ao amanhecer, navios cinza, avioes cruzando, fumaca depois, bandeira a meio-mastro no fim
def _porto_mascot(cv, d, base, th, t, talking, jump, ci, ctx, md=None):
    wy = G - 30
    d.rectangle((70, wy, 270, G), fill=(30, 70, 120))
    for k in range(7):
        wx = 74 + k*28 + int((t*10 + k*9) % 14)
        d.rectangle((wx, wy + 8 + (k % 2)*8, wx + 10, wy + 10 + (k % 2)*8), fill=(70, 120, 170))
    for sx, sh in ((84, 0), (168, 1)):
        d.rectangle((sx, wy - 12, sx + 72, wy), fill=(110, 118, 132))
        d.polygon([(sx - 8, wy - 12), (sx, wy), (sx, wy - 12)], fill=(110, 118, 132))
        d.rectangle((sx + 16, wy - 26, sx + 44, wy - 12), fill=(130, 138, 152)); d.rectangle((sx + 28, wy - 40 - sh*4, sx + 34, wy - 26), fill=(95, 100, 115))
        d.rectangle((sx + 52, wy - 22, sx + 60, wy - 12), fill=(95, 100, 115))
        for gk in range(2): d.rectangle((sx + 6 + gk*50, wy - 18, sx + 14 + gk*50, wy - 15), fill=(60, 64, 76))
        if ci >= 3:
            for pk in range(4):
                px = sx + 36 + int(math.sin(t*1.3 + pk + sx)*5); py = wy - 44 - int((t*16 + pk*18) % 70)
                r = 4 + pk; g0 = 90 - pk*8
                d.ellipse((px - r, py - r, px + r, py + r), fill=(g0, g0, g0 + 6))
    if 2 <= ci <= 6:
        for pk in range(3):
            ax = 280 - int(((t*46 + pk*95) % 360)); ay = G - 128 + pk*10
            d.polygon([(ax, ay), (ax + 14, ay - 3), (ax + 20, ay), (ax + 14, ay + 3)], fill=(60, 62, 70))
            d.rectangle((ax + 4, ay - 8, ax + 7, ay + 8), fill=(70, 72, 80)); d.rectangle((ax + 18, ay - 4, ax + 20, ay + 4), fill=(70, 72, 80))
    if ci >= 7:
        d.rectangle((246, G - 112, 248, wy), fill=(200, 200, 210))
        d.rectangle((226, G - 40, 246, G - 28), fill=(240, 240, 245)); d.rectangle((226, G - 40, 234, G - 34), fill=(60, 70, 150))
    _std_place(cv, d, base, th, t, talking, jump, ci, ctx, a=4)

# --- 8/12 Lennon: edificio com janelas, vela acesa na janela no fim, notas subindo
def _dakota_mascot(cv, d, base, th, t, talking, jump, ci, ctx, md=None):
    bx = 168; by = G - 124
    d.rectangle((bx, by, bx + 84, G), fill=(70, 56, 52)); d.polygon([(bx - 4, by), (bx + 20, by - 14), (bx + 64, by - 14), (bx + 88, by)], fill=(95, 76, 68))
    for r in range(4):
        for c in range(3):
            wx, wy = bx + 8 + c*26, by + 10 + r*26
            lit = (r*3 + c*2 + int(t*0.4)) % 5 == 0
            d.rectangle((wx, wy, wx + 14, wy + 16), fill=(250, 215, 120) if lit else (36, 34, 48))
    if ci >= 7:
        wx, wy = bx + 8 + 26, by + 10 + 26*3
        d.rectangle((wx, wy, wx + 14, wy + 16), fill=(255, 235, 170)); d.rectangle((wx + 5, wy + 8, wx + 9, wy + 16), fill=(245, 245, 245))
        fl = 1 if int(t*8) % 2 else 0; d.ellipse((wx + 4, wy + 1 - fl, wx + 10, wy + 9), fill=(255, 190, 60))
    for k in range(4):
        nx = 100 + k*22 + int(math.sin(t*2 + k)*4); ny = G - 20 - int((t*18 + k*30) % 100)
        d.ellipse((nx, ny + 4, nx + 6, ny + 9), fill=(240, 240, 250)); d.rectangle((nx + 5, ny - 6, nx + 6, ny + 6), fill=(240, 240, 250))
    cx, cy = 118, G - 18
    d.ellipse((cx - 14, cy - 5, cx + 14, cy + 5), outline=(235, 235, 240), width=2)
    _std_place(cv, d, base, th, t, talking, jump, ci, ctx, a=4)

# --- 8/12 Tom Jobim: Pao de Acucar, mar, palmeira, notas subindo, aviao no fim
def _bossa_mascot(cv, d, base, th, t, talking, jump, ci, ctx, md=None):
    d.ellipse((150, G - 96, 214, G - 20), fill=(78, 92, 100)); d.rectangle((150, G - 58, 214, G), fill=(78, 92, 100))
    d.ellipse((190, G - 70, 246, G - 20), fill=(96, 110, 118)); d.rectangle((190, G - 46, 246, G), fill=(96, 110, 118))
    d.rectangle((226, G - 86, 228, G - 60), fill=(60, 60, 70)); d.rectangle((222, G - 88, 232, G - 84), fill=(200, 60, 60))
    d.rectangle((82, G - 70, 86, G), fill=(110, 80, 50))
    for k, (dx, dy) in enumerate(((-14, -4), (-8, -12), (4, -12), (12, -4), (0, -6))):
        d.line([(84, G - 70), (84 + dx*2, G - 70 + dy*2)], fill=(50, 150, 70), width=4)
    d.rectangle((70, G - 24, 270, G), fill=(40, 110, 170))
    for k in range(8):
        wx = 74 + k*26 + int((t*10 + k*7) % 12); d.rectangle((wx, G - 18 + (k % 2)*8, wx + 10, G - 16 + (k % 2)*8), fill=(110, 170, 220))
    for k in range(4):
        nx = 100 + k*34 + int(math.sin(t*2 + k)*4); ny = G - 30 - int((t*18 + k*28) % 90)
        d.ellipse((nx, ny + 4, nx + 6, ny + 9), fill=(250, 240, 200)); d.rectangle((nx + 5, ny - 6, nx + 6, ny + 6), fill=(250, 240, 200))
    if ci >= 7:
        ax = 280 - int((t*40) % 330); ay = G - 124
        d.rectangle((ax, ay, ax + 26, ay + 6), fill=(240, 240, 245)); d.polygon([(ax + 4, ay), (ax + 12, ay - 10), (ax + 16, ay - 10), (ax + 14, ay)], fill=(200, 205, 215)); d.rectangle((ax + 20, ay - 6, ax + 22, ay), fill=(60, 120, 190))
    _std_place(cv, d, base, th, t, talking, jump, ci, ctx, a=4)

# --- 8/12 URSS: 15 blocos que se afastam a cada fato; bandeira baixada no fim
def _uniao_mascot(cv, d, base, th, t, talking, jump, ci, ctx, md=None):
    sp = min(1.0, max(0, ci - 1)/6.0)
    ox, oy = 96, G - 124
    for r in range(3):
        for c in range(5):
            dx = int((c - 2)*sp*10 + math.sin(t*2 + r*5 + c)*sp*2); dy = int((r - 1)*sp*8)
            x = ox + c*30 + dx; y = oy + r*15 + dy
            d.rectangle((x, y, x + 26, y + 11), fill=(190 - r*10, 40 + c*4, 44), outline=(90, 20, 24))
    if ci >= 7:
        d.rectangle((240, G - 70, 242, G), fill=(210, 210, 220))
        fy = G - 22; d.rectangle((222, fy, 240, fy + 12), fill=(200, 40, 44)); d.rectangle((226, fy + 3, 230, fy + 7), fill=(245, 205, 60))
    else:
        d.rectangle((240, G - 70, 242, G), fill=(210, 210, 220)); d.rectangle((222, G - 70, 240, G - 58), fill=(200, 40, 44)); d.rectangle((226, G - 67, 230, G - 63), fill=(245, 205, 60))
    _std_place(cv, d, base, th, t, talking, jump, ci, ctx, a=4)

KINDS.update({
 'dakota': (wrap(_dakota_mascot), _mk(('JOHN LENNON', '1980'), 'chime', 72)),
 'bossa': (wrap(_bossa_mascot), _mk(('TOM JOBIM', '1994'), 'chime', 76)),
 'uniao': (wrap(_uniao_mascot), _mk(('URSS', '1991'), 'ding', 80)),
 'porto': (wrap(_porto_mascot), _mk(('PEARL HARBOR', '1941'), 'chime', 72)),
 'queda': (wrap(_queda_mascot), _mk(('SANTOS', '111 ANOS'), 'whistle', 84)),
 'anim': (wrap(_anim_mascot), _mk(('DISNEY', '125 ANOS'), 'chime', 100)),
 'esperanca': (wrap(_esp_mascot), _mk(('MANDELA', '27 ANOS'), 'chime', 72)),
})

# --- 9/12 Clarice Lispector: maquina de escrever, pilha de livros, folhas voando; estrela no fim
def _clarice_mascot(cv, d, base, th, t, talking, jump, ci, ctx, md=None):
    for k, (w, c) in enumerate(((60, (120, 70, 80)), (50, (70, 90, 120)), (56, (200, 170, 90)))):
        y = G - 14*(k + 1); d.rectangle((150, y, 150 + w, y + 13), fill=c, outline=(40, 30, 30))
    d.rectangle((226, G - 36, 262, G - 8), fill=(50, 50, 58)); d.rectangle((230, G - 50, 258, G - 36), fill=(80, 80, 90))
    d.rectangle((234, G - 62, 254, G - 50), fill=(245, 240, 225))
    for k in range(3):
        d.rectangle((232 + k*10, G - 30, 238 + k*10, G - 24), fill=(150, 150, 160))
    for k in range(4):
        px = 100 + k*40 + int(math.sin(t*2 + k*2)*8); py = G - 40 - int((t*14 + k*30) % 100)
        d.rectangle((px, py, px + 10, py + 13), fill=(245, 240, 225), outline=(180, 170, 150))
        d.line([(px + 2, py + 4), (px + 8, py + 4)], fill=(120, 110, 100)); d.line([(px + 2, py + 8), (px + 7, py + 8)], fill=(120, 110, 100))
    if ci >= 7:
        sx, sy = 190, G - 120 + int(math.sin(t*3)*3)
        d.polygon([(sx, sy - 9), (sx + 3, sy - 3), (sx + 9, sy - 3), (sx + 4, sy + 2), (sx + 6, sy + 9), (sx, sy + 5), (sx - 6, sy + 9), (sx - 4, sy + 2), (sx - 9, sy - 3), (sx - 3, sy - 3)], fill=(255, 225, 110))
    _std_place(cv, d, base, th, t, talking, jump, ci, ctx, a=4)

# --- 9/12 Primeiro semaforo: poste com bracos, lampada a gas; chama/clarao no fato 6
def _semaforo_mascot(cv, d, base, th, t, talking, jump, ci, ctx, md=None):
    px = 224
    d.rectangle((px, G - 100, px + 6, G), fill=(70, 70, 80)); d.rectangle((px - 6, G - 6, px + 12, G), fill=(55, 55, 65))
    up = (ci % 2 == 0)
    d.rectangle((px - 28, G - 96, px, G - 92), fill=(190, 40, 40) if not up else (230, 230, 230))
    d.rectangle((px + 6, G - 96 + (0 if up else 10), px + 30, G - 92 + (0 if up else 10)), fill=(190, 40, 40) if up else (230, 230, 230))
    d.rectangle((px - 6, G - 120, px + 12, G - 102), fill=(40, 40, 48), outline=(20, 20, 24))
    col = (230, 60, 50) if up else (70, 210, 100)
    d.ellipse((px - 2, G - 116, px + 8, G - 106), fill=col)
    if ci == 6:
        r = 8 + int((t*20) % 14); d.ellipse((px + 3 - r, G - 111 - r, px + 3 + r, G - 111 + r), outline=(255, 200, 70), width=3)
    for k in range(3):
        cx = 90 + k*34 - int((t*22 + k*40) % 120) + 60; cy = G - 14
        d.rectangle((cx, cy, cx + 22, cy + 8), fill=(120, 80, 50)); d.ellipse((cx + 1, cy + 6, cx + 8, cy + 13), fill=(40, 30, 30)); d.ellipse((cx + 14, cy + 6, cx + 21, cy + 13), fill=(40, 30, 30))
    _std_place(cv, d, base, th, t, talking, jump, ci, ctx, a=4)

KINDS.update({
 'clarice': (wrap(_clarice_mascot), _mk(('CLARICE LISPECTOR', '1977'), 'chime', 72)),
 'semaforo': (wrap(_semaforo_mascot), _mk(('1o SEMAFORO', '1868'), 'ding', 92)),
})

# --- 10/12 Nobel: medalhas e brilhos
def _nobel_mascot(cv, d, base, th, t, talking, jump, ci, ctx, md=None):
    for k in range(min(5, max(1, ci))):
        mx = 150 + k*34; my = G - 30 - int(abs(math.sin(t*2 + k))*6)
        d.ellipse((mx, my, mx + 26, my + 26), fill=(240, 200, 80), outline=(150, 110, 30), width=2)
        d.ellipse((mx + 7, my + 7, mx + 19, my + 19), outline=(190, 140, 40), width=2)
        d.rectangle((mx + 10, my - 12, mx + 16, my), fill=(60, 90, 160))
    for k in range(4):
        sx = 110 + k*45 + int(math.sin(t*3 + k)*6); sy = G - 150 - (k % 2)*20 + int(math.sin(t*4 + k*2)*4)
        d.polygon([(sx, sy - 7), (sx + 2, sy - 2), (sx + 7, sy), (sx + 2, sy + 2), (sx, sy + 7), (sx - 2, sy + 2), (sx - 7, sy), (sx - 2, sy - 2)], fill=(255, 235, 140))
    if ci == 6:
        r = 8 + int((t*20) % 14); d.ellipse((230 - r, G - 60 - r, 230 + r, G - 60 + r), outline=(255, 120, 60), width=3)
    _std_place(cv, d, base, th, t, talking, jump, ci, ctx, a=4)

# --- 10/12 Cassia Eller: microfone, guitarra, luzes de palco
def _cassia_mascot(cv, d, base, th, t, talking, jump, ci, ctx, md=None):
    for k in range(4):
        lx = 90 + k*70; on = (int(t*3) + k) % 2
        d.polygon([(lx, 0), (lx + 20, 0), (lx + 50 + on*20, G), (lx - 30 - on*20, G)], fill=(70, 50, 90) if on else (50, 36, 70))
    d.rectangle((236, G - 90, 240, G), fill=(60, 60, 70)); d.ellipse((230, G - 108, 246, G - 90), fill=(140, 140, 150), outline=(40, 40, 50), width=2)
    d.rectangle((150, G - 40, 190, G - 14), fill=(190, 60, 50), outline=(70, 20, 20), width=2)
    d.rectangle((190, G - 30, 228, G - 24), fill=(120, 80, 50)); d.ellipse((165, G - 32, 175, G - 22), fill=(30, 30, 30))
    for k in range(3):
        nx = 120 + k*50; ny = G - 140 - int((t*30 + k*40) % 60)
        d.ellipse((nx, ny, nx + 9, ny + 7), fill=(255, 220, 120)); d.line([(nx + 8, ny + 3), (nx + 8, ny - 12)], fill=(255, 220, 120), width=2)
    _std_place(cv, d, base, th, t, talking, jump, ci, ctx, a=4)

# --- 10/12 Dia do Palhaco: baloes, nariz vermelho, chapeu de circo
def _palhaco_mascot(cv, d, base, th, t, talking, jump, ci, ctx, md=None):
    cols = [(230, 60, 60), (70, 140, 230), (240, 200, 60), (80, 200, 110)]
    for k in range(4):
        bx = 120 + k*34; by = G - 150 - int(math.sin(t*1.5 + k)*10)
        d.line([(bx, by + 18), (210 + k*6, G - 20)], fill=(220, 220, 220))
        d.ellipse((bx - 11, by - 14, bx + 11, by + 18), fill=cols[k], outline=(40, 30, 30), width=2)
    d.polygon([(140, G), (200, G - 70), (260, G)], fill=(210, 50, 60)); d.polygon([(200, G - 70), (230, G), (260, G)], fill=(240, 240, 240))
    d.rectangle((196, G - 86, 204, G - 70), fill=(240, 200, 60))
    _std_place(cv, d, base, th, t, talking, jump, ci, ctx, a=4)

KINDS.update({
 'nobel': (wrap(_nobel_mascot), _mk(('1o NOBEL', '1901'), 'chime', 84)),
 'cassia': (wrap(_cassia_mascot), _mk(('CASSIA ELLER', '1962'), 'ding', 100)),
 'palhaco': (wrap(_palhaco_mascot), _mk(('DIA DO PALHACO', '10/12'), 'ding', 108)),
})


# --- 11/12 Mona Lisa recuperada: moldura, baú, seda vermelha, piramide do Louvre
def _mona_mascot(cv, d, base, th, t, talking, jump, ci, ctx, md=None):
    if ci in (0, 1, 2, 3):   # piramide do Louvre ao fundo
        d.polygon([(90, G - 30), (150, G - 100), (210, G - 30)], fill=(150, 200, 230), outline=(230, 245, 255))
        d.line([(150, G - 100), (150, G - 30)], fill=(230, 245, 255), width=2)
    fx0, fy0 = 160, G - 150
    d.rectangle((fx0, fy0, fx0 + 80, fy0 + 100), fill=(220, 175, 60), outline=(120, 80, 20), width=3)
    d.rectangle((fx0 + 7, fy0 + 7, fx0 + 73, fy0 + 93), fill=(225, 215, 190) if ci in (1, 2, 3, 4, 5) else (70, 80, 55))
    if ci in (1, 2, 3, 4, 5):   # moldura vazia: so os pregos
        for (nx, ny) in ((fx0 + 12, fy0 + 12), (fx0 + 66, fy0 + 12), (fx0 + 12, fy0 + 86), (fx0 + 66, fy0 + 86)): d.rectangle((nx, ny, nx + 3, ny + 3), fill=(120, 100, 80))
        q = (fx0 + 34, fy0 + 36); d.rectangle((q[0], q[1], q[0] + 12, q[1] + 4), fill=(190, 60, 60)); d.rectangle((q[0] + 8, q[1] + 4, q[0] + 12, q[1] + 14), fill=(190, 60, 60)); d.rectangle((q[0] + 3, q[1] + 14, q[0] + 7, q[1] + 18), fill=(190, 60, 60)); d.rectangle((q[0] + 3, q[1] + 24, q[0] + 7, q[1] + 28), fill=(190, 60, 60))
    else:                       # retrato com sorriso
        d.rectangle((fx0 + 20, fy0 + 20, fx0 + 60, fy0 + 90), fill=(50, 35, 25)); d.ellipse((fx0 + 26, fy0 + 24, fx0 + 54, fy0 + 58), fill=(225, 190, 140))
        d.rectangle((fx0 + 31, fy0 + 35, fx0 + 34, fy0 + 38), fill=(40, 30, 20)); d.rectangle((fx0 + 46, fy0 + 35, fx0 + 49, fy0 + 38), fill=(40, 30, 20))
        d.rectangle((fx0 + 33, fy0 + 47, fx0 + 47, fy0 + 49), fill=(150, 60, 50)); d.rectangle((fx0 + 31, fy0 + 45, fx0 + 33, fy0 + 47), fill=(150, 60, 50)); d.rectangle((fx0 + 47, fy0 + 45, fx0 + 49, fy0 + 47), fill=(150, 60, 50))
        d.rectangle((fx0 + 22, fy0 + 60, fx0 + 58, fy0 + 90), fill=(30, 45, 40))
    if ci == 4:                 # bau
        d.rectangle((140, G - 34, 214, G - 6), fill=(120, 75, 40), outline=(60, 35, 15), width=3); d.rectangle((140, G - 34, 214, G - 26), fill=(150, 95, 50)); d.rectangle((172, G - 24, 182, G - 14), fill=(245, 200, 60))
    if ci == 6:                 # seda vermelha com brilho
        d.polygon([(136, G - 8), (150, G - 34), (200, G - 34), (216, G - 8)], fill=(200, 40, 55), outline=(120, 20, 35))
        for k in range(3):
            sx = 160 + k*22; sy = G - 52 - int(abs(math.sin(t*3 + k))*8)
            d.polygon([(sx, sy - 6), (sx + 2, sy - 2), (sx + 6, sy), (sx + 2, sy + 2), (sx, sy + 6), (sx - 2, sy + 2), (sx - 6, sy), (sx - 2, sy - 2)], fill=(255, 235, 140))
    if ci == 7:
        for k in range(4):
            sx = 120 + k*45 + int(math.sin(t*3 + k)*6); sy = G - 165 + int(math.sin(t*4 + k*2)*4)
            d.polygon([(sx, sy - 6), (sx + 2, sy - 2), (sx + 6, sy), (sx + 2, sy + 2), (sx, sy + 6), (sx - 2, sy + 2), (sx - 6, sy), (sx - 2, sy - 2)], fill=(255, 235, 140))
    _std_place(cv, d, base, th, t, talking, jump, ci, ctx, a=4)

KINDS.update({
 'mona': (wrap(_mona_mascot), _mk(('MONA LISA', '1913'), 'chime', 88)),
})


# --- 12/12 Frank Sinatra: palco, microfone, skyline de Nova York, disco, Oscar, Maracana
def _sin_mascot(cv, d, base, th, t, talking, jump, ci, ctx, md=None):
    for k, (bx, bw, bh) in enumerate(((100, 26, 80), (130, 22, 110), (156, 30, 70), (190, 20, 100), (214, 28, 64), (246, 22, 90))):
        d.rectangle((bx, G - 6 - bh, bx + bw, G - 6), fill=(26, 32, 64))
        for wy in range(G - bh, G - 14, 14):
            for wx in range(bx + 4, bx + bw - 4, 8):
                if (wx + wy + k) % 3: d.rectangle((wx, wy, wx + 3, wy + 4), fill=(235, 205, 110))
    on = int(t*2) % 2
    d.polygon([(214, 0), (232, 0), (214 + 60, G), (214 - 40, G)], fill=(60, 66, 110) if on else (50, 56, 96))
    d.rectangle((228, G - 90, 231, G), fill=(150, 150, 160)); d.ellipse((222, G - 108, 238, G - 90), fill=(190, 190, 200), outline=(60, 60, 70), width=2)
    if ci == 5:   # Oscar
        d.rectangle((150, G - 26, 178, G - 6), fill=(245, 200, 60)); d.rectangle((158, G - 70, 170, G - 26), fill=(245, 200, 60)); d.ellipse((156, G - 86, 172, G - 68), fill=(255, 220, 90))
        d.rectangle((160, G - 62, 168, G - 54), fill=(255, 240, 160))
    elif ci == 7:   # Maracana lotado
        d.arc((90, G - 110, 270, G + 40), 180, 360, fill=(240, 240, 250), width=5)
        for k in range(18):
            px = 104 + k*9; py = G - 40 - int(abs(math.sin(t*4 + k))*6) - (k % 3)*10
            d.rectangle((px, py, px + 4, py + 4), fill=(250, 210, 80) if k % 2 else (80, 190, 110))
    elif ci == 3:   # radio de calouros
        d.rectangle((150, G - 44, 196, G - 6), fill=(120, 75, 40), outline=(60, 35, 15), width=3); d.ellipse((158, G - 38, 180, G - 16), fill=(200, 170, 110)); d.rectangle((184, G - 34, 190, G - 14), fill=(60, 35, 15))
    else:   # disco girando
        ang = t*4; cx, cy = 176, G - 26
        d.ellipse((cx - 22, cy - 22, cx + 22, cy + 22), fill=(20, 20, 26), outline=(80, 80, 96), width=2); d.ellipse((cx - 8, cy - 8, cx + 8, cy + 8), fill=(220, 60, 70))
        d.line([(cx, cy), (cx + int(math.cos(ang)*18), cy + int(math.sin(ang)*18))], fill=(120, 120, 140), width=2)
    _std_place(cv, d, base, th, t, talking, jump, ci, ctx, a=4)

KINDS.update({
 'sinatra': (wrap(_sin_mascot), _mk(('FRANK SINATRA', '1915'), 'chime', 84)),
})


# --- 13/12: Taylor Swift, Luiz Gonzaga/Forro, nota de R$2
def _tay_mascot(cv, d, base, th, t, talking, jump, ci, ctx, md=None):
    for k in range(7):   # refletores de palco
        x0 = 20 + k*40; on = (int(t*3) + k) % 2
        d.polygon([(x0, 0), (x0 + 10, 0), (x0 + 30 - 30*on, G), (x0 - 30 + 20*on, G)], fill=(74, 50, 120) if on else (58, 40, 100))
    if ci == 2:    # arvores de natal
        for bx in (110, 170, 230):
            for k in range(3): d.polygon([(bx, G - 70 + k*18), (bx - 22 + k*2, G - 40 + k*18), (bx + 22 - k*2, G - 40 + k*18)], fill=(40, 140, 70))
            d.rectangle((bx - 3, G - 8, bx + 3, G - 2), fill=(100, 60, 30)); d.rectangle((bx - 2, G - 74, bx + 2, G - 70), fill=(255, 220, 80))
    elif ci in (5, 4):   # numero 13 brilhando
        ff = font(PIX, 96); lab = '13'; wv = int(ff.getlength(lab)); pulse = abs(math.sin(t*4))
        ptext(d, (176 - wv//2 + 4, G - 130 + 4), lab, ff, (120, 60, 160)); ptext(d, (176 - wv//2, G - 130), lab, ff, (255, int(200 + 55*pulse), 120))
    elif ci == 7:  # estadio cheio de pulseiras e luzes
        for k in range(22):
            px = 96 + k*8; py = G - 20 - (k % 4)*8 - int(abs(math.sin(t*5 + k))*5)
            d.rectangle((px, py, px + 3, py + 3), fill=[(255, 120, 200), (120, 200, 255), (255, 230, 120)][k % 3])
    else:    # violao
        d.ellipse((140, G - 46, 186, G - 6), fill=(200, 140, 70), outline=(110, 70, 30), width=2); d.ellipse((156, G - 34, 170, G - 20), fill=(50, 30, 20))
        d.rectangle((182, G - 34, 236, G - 28), fill=(110, 70, 30)); d.rectangle((234, G - 38, 244, G - 24), fill=(80, 50, 20))
    _std_place(cv, d, base, th, t, talking, jump, ci, ctx, a=4)

def _forro_mascot(cv, d, base, th, t, talking, jump, ci, ctx, md=None):
    d.ellipse((190, 60, 250, 120), fill=(255, 190, 60))      # sol do sertao
    for x0 in range(0, 280, 28):                              # bandeirinhas
        sway = int(math.sin(t*3 + x0)*3)
        d.polygon([(x0, 12), (x0 + 22, 12), (x0 + 11, 36 + sway)], fill=[(230, 70, 70), (250, 200, 60), (70, 170, 90), (70, 120, 220)][(x0//28) % 4])
    d.line([(0, 12), (280, 12)], fill=(60, 40, 20), width=2)
    d.rectangle((250, G - 70, 258, G - 4), fill=(50, 120, 60)); d.rectangle((238, G - 52, 250, G - 46), fill=(50, 120, 60)); d.rectangle((238, G - 62, 244, G - 46), fill=(50, 120, 60))  # mandacaru
    sq = int(abs(math.sin(t*4))*8)
    if ci in (2, 4, 7):   # sanfona
        d.rectangle((120, G - 44, 134, G - 6), fill=(200, 40, 50)); d.rectangle((134 + sq, G - 42, 168 + sq, G - 8), fill=(240, 230, 210), outline=(80, 60, 40), width=1)
        for k in range(5): d.line([(138 + sq + k*6, G - 42), (138 + sq + k*6, G - 8)], fill=(80, 60, 40))
        d.rectangle((168 + sq, G - 44, 182 + sq, G - 6), fill=(200, 40, 50))
    elif ci in (3, 6):    # zabumba
        d.ellipse((130, G - 42, 190, G - 6), fill=(190, 130, 70), outline=(90, 55, 25), width=3); d.rectangle((150, G - 50 - sq//2, 154, G - 40), fill=(90, 55, 25))
    else:    # triangulo
        d.polygon([(130, G - 8), (160, G - 8), (145, G - 48 - sq//2)], outline=(230, 230, 240), fill=None); d.line([(130, G - 8), (160, G - 8), (145, G - 48 - sq//2), (130, G - 8)], fill=(230, 230, 240), width=3)
    _std_place(cv, d, base, th, t, talking, jump, ci, ctx, a=4)

def _nota_mascot(cv, d, base, th, t, talking, jump, ci, ctx, md=None):
    bob = int(math.sin(t*3)*3)
    # nota de 2 gigante ao fundo
    d.rectangle((100, G - 130, 270, G - 40), fill=(70, 150, 150), outline=(20, 70, 80), width=3)
    d.rectangle((108, G - 122, 262, G - 48), outline=(200, 240, 230), width=1)
    ff = font(PIX, 64); ptext(d, (118, G - 118), '2', ff, (240, 250, 240)); ptext(d, (232, G - 74), '2', ff, (240, 250, 240))
    # tartaruga-de-pente
    cx, cy = 190, G - 84 + bob
    d.ellipse((cx - 22, cy - 14, cx + 22, cy + 14), fill=(190, 140, 50), outline=(90, 60, 20), width=2)
    for k in range(3): d.rectangle((cx - 12 + k*10, cy - 4, cx - 6 + k*10, cy + 2), fill=(120, 80, 30))
    d.ellipse((cx + 18, cy - 7, cx + 34, cy + 7), fill=(90, 150, 90)); d.rectangle((cx + 28, cy - 3, cx + 30, cy - 1), fill=(10, 10, 10))
    fl = int(math.sin(t*5)*4)
    d.ellipse((cx - 18, cy - 20 + fl, cx - 2, cy - 10 + fl), fill=(90, 150, 90)); d.ellipse((cx - 18, cy + 10 - fl, cx - 2, cy + 20 - fl), fill=(90, 150, 90))
    d.ellipse((cx + 4, cy - 22 - fl, cx + 20, cy - 12 - fl), fill=(90, 150, 90)); d.ellipse((cx + 4, cy + 12 + fl, cx + 20, cy + 22 + fl), fill=(90, 150, 90))
    if ci == 7:   # meme: caramelo
        d.rectangle((226, G - 30, 252, G - 10), fill=(210, 150, 70)); d.rectangle((246, G - 38, 258, G - 24), fill=(210, 150, 70)); d.rectangle((252, G - 34, 255, G - 31), fill=(20, 20, 20))
    _std_place(cv, d, base, th, t, talking, jump, ci, ctx, a=4)

KINDS.update({
 'taylor': (wrap(_tay_mascot), _mk(('TAYLOR SWIFT', '1989'), 'chime', 100)),
 'forro': (wrap(_forro_mascot), _mk(('FORRO', '1912'), 'chime', 112)),
 'nota2': (wrap(_nota_mascot), _mk(('NOTA DE R$2', '2001'), 'chime', 92)),
})

# --- 14/12 Dia do Macaco: floresta, cipos, bananas, saguis, nota de 20, pedra quebrando caju
def _monkey_little(d, x, y, fur, belly, s=1.0):
    q_ = lambda v: int(v*s)
    d.line([(x + q_(16), y + q_(16)), (x + q_(26), y + q_(10)), (x + q_(24), y + q_(2))], fill=fur, width=3)
    d.rectangle((x, y + q_(10), x + q_(18), y + q_(28)), fill=fur); d.rectangle((x + q_(4), y + q_(16), x + q_(14), y + q_(28)), fill=belly)
    d.rectangle((x + q_(1), y - q_(6), x + q_(17), y + q_(10)), fill=fur); d.rectangle((x + q_(4), y - q_(2), x + q_(14), y + q_(9)), fill=belly)
    d.rectangle((x - q_(3), y - q_(3), x + q_(1), y + q_(3)), fill=fur); d.rectangle((x + q_(17), y - q_(3), x + q_(21), y + q_(3)), fill=fur)
    d.rectangle((x + q_(6), y, x + q_(7), y + 2), fill=(20, 12, 10)); d.rectangle((x + q_(11), y, x + q_(12), y + 2), fill=(20, 12, 10))

def _macaco_mascot(cv, d, base, th, t, talking, jump, ci, ctx, md=None):
    d.rectangle((246, G - 170, 260, G), fill=(105, 70, 40))
    for k, (lx, ly) in enumerate(((222, G - 186), (244, G - 198), (210, G - 166), (250, G - 170))):
        d.ellipse((lx, ly, lx + 40, ly + 28), fill=(50, 140, 70) if k % 2 else (70, 165, 80))
    d.rectangle((160, G - 120, 248, G - 114), fill=(105, 70, 40))
    for k in range(3):
        vx = 100 + k*38; sw = int(math.sin(t*1.8 + k)*5)
        d.line([(vx, G - 210), (vx + sw, G - 175 + k*6)], fill=(70, 130, 60), width=2)
    for k in range(3):
        bx = 224 + k*7; d.arc((bx, G - 110, bx + 16, G - 90), 20, 160, fill=(250, 215, 60), width=4)
    if ci == 3:   # sagui-leaozinho na palma
        _monkey_little(d, 182, G - 150 + int(math.sin(t*4)*2), (170, 140, 80), (225, 200, 140), 0.8)
    elif ci == 4: # muriqui grande
        _monkey_little(d, 164, G - 52, (200, 170, 120), (90, 70, 60), 1.8)
    elif ci == 5: # mico-leao-dourado + nota de 20
        _monkey_little(d, 188, G - 148, (240, 150, 30), (255, 200, 100), 1.2)
        d.rectangle((150, G - 70, 218, G - 36), fill=(235, 205, 90), outline=(150, 110, 30), width=2)
        for seg in (((158, G - 62), (170, G - 62), (170, G - 53), (158, G - 53), (158, G - 44), (170, G - 44)), ((176, G - 62), (188, G - 62), (188, G - 44), (176, G - 44), (176, G - 62))):
            d.line(list(seg), fill=(110, 80, 20), width=3)
        d.ellipse((194, G - 62, 212, G - 44), fill=(240, 150, 30))
    else:
        sw = int(math.sin(t*2.4)*10)
        d.line([(196, G - 116), (196 + sw, G - 100)], fill=(70, 45, 25), width=3)
        _monkey_little(d, 188 + sw, G - 94, (130, 85, 50), (235, 190, 150), 1.1)
    if ci >= 6:   # macaco-prego quebrando castanha com pedra
        up = (t*2.2) % 1 < 0.6
        d.rectangle((150, G - 12, 200, G), fill=(130, 130, 140)); d.ellipse((168, G - 20, 180, G - 11), fill=(190, 130, 60))
        _monkey_little(d, 202, G - 30, (110, 75, 45), (230, 200, 160), 1.0)
        d.rectangle((168, G - (52 if up else 30), 190, G - (38 if up else 17)), fill=(150, 150, 162), outline=(80, 80, 90), width=2)
        if not up:
            for dx in (-10, 26): d.line([(178 + dx, G - 24), (178 + dx + (-6 if dx < 0 else 6), G - 32)], fill=(255, 240, 150), width=2)
    _std_place(cv, d, base, th, t, talking, jump, ci, ctx, a=10)

# --- 14/12 Apollo 17: solo lunar, modulo, jipe, Terra, pegadas, rochas, foguete noturno
def _lunar17_mascot(cv, d, base, th, t, talking, jump, ci, ctx, md=None):
    d.ellipse((232, G - 205, 264, G - 173), fill=(60, 130, 220)); d.rectangle((240, G - 197, 250, G - 190), fill=(70, 180, 100)); d.rectangle((248, G - 186, 258, G - 181), fill=(240, 240, 250))
    d.rectangle((0, G - 2, 270, G + 3), fill=(150, 150, 160))
    for cx, w in ((96, 22), (150, 14), (240, 26)):
        d.ellipse((cx, G - 3, cx + w, G + 3), fill=(105, 105, 118))
    for k in range(6):
        fx = 92 + k*13; d.ellipse((fx, G - 2 - (k % 2)*3, fx + 7, G + 1 - (k % 2)*3), fill=(90, 90, 104))
    if ci == 5:   # foguete subindo a noite
        u = (t*0.35) % 1; ry = G - 30 - int(u*85)
        d.rectangle((192, ry - 46, 208, ry), fill=(240, 240, 245)); d.polygon([(192, ry - 46), (200, ry - 62), (208, ry - 46)], fill=(220, 60, 60))
        d.rectangle((192, ry - 30, 208, ry - 26), fill=(30, 30, 40)); d.polygon([(192, ry - 12), (184, ry + 2), (192, ry)], fill=(200, 60, 60)); d.polygon([(208, ry - 12), (216, ry + 2), (208, ry)], fill=(200, 60, 60))
        fl = int(t*14) % 3
        d.polygon([(193, ry), (200, ry + 26 + fl*5), (207, ry)], fill=(255, 190, 50)); d.polygon([(196, ry), (200, ry + 13 + fl*3), (204, ry)], fill=(255, 245, 170))
        d.rectangle((176, G - 14, 226, G - 2), fill=(70, 70, 82))
    elif ci == 6: # orbita Artemis
        d.ellipse((168, G - 110, 236, G - 42), fill=(175, 175, 186)); d.ellipse((182, G - 96, 196, G - 82), fill=(130, 130, 142)); d.ellipse((208, G - 72, 222, G - 60), fill=(130, 130, 142))
        a = t*1.8; ox = 202 + int(math.cos(a)*52); oy = G - 76 + int(math.sin(a)*24)
        d.ellipse((148, G - 102, 256, G - 50), outline=(255, 230, 120), width=1)
        d.rectangle((ox - 6, oy - 4, ox + 6, oy + 4), fill=(245, 245, 250)); d.rectangle((ox - 14, oy - 2, ox - 6, oy + 2), fill=(70, 110, 220)); d.rectangle((ox + 6, oy - 2, ox + 14, oy + 2), fill=(70, 110, 220))
    else:
        lx, ly = 196, G - 50
        d.rectangle((lx, ly, lx + 46, ly + 26), fill=(214, 178, 70)); d.rectangle((lx + 8, ly - 18, lx + 38, ly), fill=(215, 215, 225)); d.rectangle((lx + 16, ly - 12, lx + 30, ly - 4), fill=(40, 40, 60))
        for ox in (-9, 55): d.line([(lx + (5 if ox < 0 else 41), ly + 24), (lx + ox, G)], fill=(180, 180, 190), width=3)
        d.line([(lx + 2, ly), (lx + 2, ly + 40)], fill=(150, 150, 160), width=2)
    if ci in (2, 3):   # jipe lunar
        jx = 110 + int(((t*30) % 70))
        jy = G - 22 + (1 if int(t*8) % 2 else 0)
        d.rectangle((jx, jy, jx + 46, jy + 9), fill=(200, 200, 212)); d.rectangle((jx + 6, jy - 14, jx + 12, jy), fill=(90, 90, 105)); d.line([(jx + 38, jy), (jx + 38, jy - 20)], fill=(180, 180, 190), width=2); d.ellipse((jx + 30, jy - 30, jx + 48, jy - 20), fill=(240, 200, 80))
        for wx in (jx - 4, jx + 34): d.ellipse((wx, jy + 6, wx + 16, jy + 22), fill=(45, 45, 55), outline=(150, 150, 160), width=2)
        if ci == 2: d.ellipse((116, G - 8, 148, G + 2), fill=(235, 130, 40))
    if ci == 4:        # rochas lunares
        for k, (rx, ry) in enumerate(((120, 14), (142, 20), (166, 12), (132, 34))):
            d.polygon([(rx, G - ry), (rx + 9, G - ry - 9), (rx + 20, G - ry - 4), (rx + 17, G - ry + 10), (rx + 3, G - ry + 10)], fill=(120 + k*22, 118 + k*20, 130 + k*20), outline=(60, 60, 75))
    if ci in (0, 1, 7):  # bandeira listrada (sem brasao)
        d.rectangle((150, G - 80, 153, G), fill=(220, 220, 225))
        for k in range(5): d.rectangle((153, G - 80 + k*5, 184, G - 76 + k*5), fill=(210, 50, 60) if k % 2 == 0 else (245, 245, 245))
        d.rectangle((153, G - 80, 166, G - 70), fill=(50, 70, 150))
    for k in range(5):
        sx = 100 + k*37; sy = G - 180 - (k % 2)*22
        if int(t*3 + k) % 3: d.rectangle((sx, sy, sx + 2, sy + 2), fill=(255, 255, 255))
    _std_place(cv, d, base, th, t, talking, jump, ci, ctx, a=14)

# --- 14/12 Gol Iluminado 1975: trave, rede, torcida, raio de sol, bola
def _iluminado_mascot(cv, d, base, th, t, talking, jump, ci, ctx, md=None):
    for r in range(3):
        for k in range(30):
            cx = 2 + k*9 + (r % 2)*4; cy = G - 186 + r*9 + (1 if int(t*5 + k) % 3 == 0 else 0)
            d.rectangle((cx, cy, cx + 5, cy + 6), fill=((205, 35, 45), (245, 245, 245), (40, 70, 160), (205, 35, 45))[(k*3 + r) % 4])
    if ci in (0, 5, 7):
        ov = Image.new('RGBA', (LW, LH), (0, 0, 0, 0)); od = ImageDraw.Draw(ov)
        a = 95 + int(math.sin(t*5)*25)
        od.polygon([(120, 0), (150, 0), (214, G), (164, G)], fill=(255, 235, 130, a))
        od.ellipse((162, G - 8, 218, G + 4), fill=(255, 245, 170, 170))
        cv.alpha_composite(ov)
    gx0, gx1, gy = 150, 260, G - 100
    for x in range(gx0 + 8, gx1, 12): d.line([(x, gy), (x, G)], fill=(190, 195, 210), width=1)
    for y in range(gy + 10, G, 12): d.line([(gx0, y), (gx1, y)], fill=(190, 195, 210), width=1)
    d.rectangle((gx0 - 3, gy - 3, gx0 + 2, G), fill=(250, 250, 250)); d.rectangle((gx1 - 2, gy - 3, gx1 + 3, G), fill=(250, 250, 250)); d.rectangle((gx0 - 3, gy - 3, gx1 + 3, gy + 2), fill=(250, 250, 250))
    if ci in (4, 5):
        u = (t*0.7) % 1
        if ci == 4: bx = 108 + int(u*80); by = G - 12 - int(math.sin(u*math.pi)*120)
        else: bx = 180 + int(u*56); by = G - 120 + int(u*80)
    elif ci == 6:
        bx = 196 + int(math.sin(t*3)*12); by = G - 56
        for ox in (-20, 14):
            d.rectangle((bx + ox, by - 6, bx + ox + 14, by + 12), fill=(245, 190, 50), outline=(120, 80, 20))
    else:
        bx = 170; by = G - 12 - int(abs(math.sin(t*3))*14)
    d.ellipse((bx - 9, by - 9, bx + 9, by + 9), fill=(250, 250, 250), outline=(30, 30, 30), width=2); d.rectangle((bx - 3, by - 3, bx + 3, by + 3), fill=(30, 30, 30))
    if ci >= 7:
        tx, ty = 108, G - 62 + int(math.sin(t*3)*4)
        d.rectangle((tx, ty, tx + 26, ty + 22), fill=(245, 200, 50)); d.rectangle((tx - 6, ty + 3, tx, ty + 12), fill=(245, 200, 50)); d.rectangle((tx + 26, ty + 3, tx + 32, ty + 12), fill=(245, 200, 50)); d.rectangle((tx + 9, ty + 22, tx + 17, ty + 32), fill=(215, 170, 40)); d.rectangle((tx + 3, ty + 32, tx + 23, ty + 38), fill=(120, 80, 40))
    _std_place(cv, d, base, th, t, talking, jump, ci, ctx, a=16)

KINDS.update({
 'macaco': (wrap(_macaco_mascot), _mk(('DIA DO MACACO', 'IDADE DA PEDRA'), 'chime', 108)),
 'lunar17': (wrap(_lunar17_mascot), _mk(('APOLLO 17', '1972'), 'chime', 92)),
 'iluminado': (wrap(_iluminado_mascot), _mk(('GOL ILUMINADO', 'INTER CAMPEÃO'), 'applause', 108)),
})


# --- 15/12 Bosman: gramado, trave, bola, bandeira da Europa, martelo de juiz, papeis do contrato
def _bosman_mascot(cv, d, base, th, t, talking, jump, ci, ctx, md=None):
    d.rectangle((0, G - 4, 270, G + 4), fill=(60, 150, 70))
    for k in range(0, 270, 30): d.rectangle((k, G - 4, k + 14, G + 4), fill=(70, 165, 80))
    for k in range(3):
        for x in range(2, 270, 9):
            d.rectangle((x, G - 188 + k*9, x + 5, G - 182 + k*9), fill=((40, 70, 160), (245, 245, 245), (205, 35, 45))[(x//9 + k) % 3])
    if ci in (4, 5, 6, 7):   # bandeira da Europa (circulo de estrelas) + colunas do tribunal
        d.rectangle((150, G - 150, 246, G - 84), fill=(30, 70, 170), outline=(240, 240, 240), width=2)
        for k in range(12):
            a = k*math.pi/6 + t*0.6; sx = 198 + int(math.cos(a)*24); sy = G - 117 + int(math.sin(a)*24)
            d.rectangle((sx - 2, sy - 2, sx + 2, sy + 2), fill=(250, 210, 40))
        for cx in (156, 190, 224): d.rectangle((cx, G - 80, cx + 12, G - 6), fill=(225, 220, 205)); d.rectangle((cx - 3, G - 84, cx + 15, G - 80), fill=(205, 200, 185))
    if ci in (0, 1, 2, 3, 7):   # trave
        gx0, gx1, gy = 150, 256, G - 88
        for x in range(gx0 + 8, gx1, 12): d.line([(x, gy), (x, G)], fill=(190, 195, 210), width=1)
        for y in range(gy + 10, G, 12): d.line([(gx0, y), (gx1, y)], fill=(190, 195, 210), width=1)
        d.rectangle((gx0 - 3, gy - 3, gx0 + 2, G), fill=(250, 250, 250)); d.rectangle((gx1 - 2, gy - 3, gx1 + 3, G), fill=(250, 250, 250)); d.rectangle((gx0 - 3, gy - 3, gx1 + 3, gy + 2), fill=(250, 250, 250))
    if ci in (2, 3):   # contrato e dinheiro
        px, py = 112, G - 150 + int(math.sin(t*2)*4)
        d.rectangle((px, py, px + 40, py + 54), fill=(245, 245, 240), outline=(120, 120, 120), width=1)
        for k in range(5): d.rectangle((px + 5, py + 8 + k*8, px + 35, py + 10 + k*8), fill=(150, 150, 160))
        d.rectangle((px + 22, py + 42, px + 36, py + 48), fill=(205, 35, 45))
        if ci == 3:
            d.line([(px - 6, py - 6), (px + 46, py + 60)], fill=(230, 40, 50), width=4); d.line([(px + 46, py - 6), (px - 6, py + 60)], fill=(230, 40, 50), width=4)
    if ci in (5, 6):   # martelo de juiz batendo
        down = (t*2) % 1 < 0.2; hy = G - 30 if down else G - 52
        d.rectangle((120, hy, 150, hy + 14), fill=(120, 75, 40), outline=(60, 35, 15), width=1); d.rectangle((132, hy + 14, 138, hy + 38), fill=(150, 100, 55))
        d.rectangle((110, G - 12, 160, G - 4), fill=(90, 55, 30))
        if down:
            for dx in (-12, 26): d.line([(135 + dx, G - 14), (135 + dx, G - 24)], fill=(255, 240, 150), width=2)
    bx = 100 + int(((t*0.6) % 1)*70) if ci in (0, 1, 4, 7) else 120; by = G - 10 - int(abs(math.sin(t*3))*12)
    d.ellipse((bx - 8, by - 8, bx + 8, by + 8), fill=(250, 250, 250), outline=(30, 30, 30), width=2); d.rectangle((bx - 3, by - 3, bx + 3, by + 3), fill=(30, 30, 30))
    _std_place(cv, d, base, th, t, talking, jump, ci, ctx, a=14)

# --- 15/12 Niemeyer: Brasilia (cupulas do Congresso, Catedral, Alvorada), curvas de concreto, prancheta
def _niemeyer_mascot(cv, d, base, th, t, talking, jump, ci, ctx, md=None):
    con = (232, 230, 222); sh = (190, 188, 180)
    d.rectangle((0, G - 6, 270, G + 4), fill=(120, 170, 90))
    d.ellipse((222, G - 190, 254, G - 158), fill=(255, 225, 120))   # sol
    if ci in (0, 3, 7):   # Congresso: duas torres + duas cupulas
        d.rectangle((158, G - 120, 170, G - 8), fill=sh); d.rectangle((172, G - 120, 184, G - 8), fill=con)
        for k in range(10): d.rectangle((160, G - 116 + k*10, 168, G - 112 + k*10), fill=(90, 130, 170)); d.rectangle((174, G - 116 + k*10, 182, G - 112 + k*10), fill=(90, 130, 170))
        d.rectangle((110, G - 20, 262, G - 8), fill=con)
        d.pieslice((120, G - 52, 170, G - 8 + 14), 180, 360, fill=con, outline=sh)   # cupula aberta pra cima
        d.pieslice((200, G - 48, 252, G + 6), 0, 180, fill=con, outline=sh)       # cupula virada
    if ci in (1, 5, 6):   # Catedral: coroa de pilares curvos
        for k in range(8):
            bx = 190 + (k - 3.5)*7; d.line([(int(bx), G - 8), (int(190 + (k - 3.5)*3.2), G - 98)], fill=con, width=5)
        d.ellipse((172, G - 108, 208, G - 92), outline=sh, width=2); d.rectangle((168, G - 14, 212, G - 6), fill=sh)
        d.rectangle((188, G - 138, 192, G - 100), fill=con); d.rectangle((184, G - 130, 196, G - 127), fill=con)
    if ci in (2, 4):   # Alvorada: colunas em curva + MAC (disco) ou Sambodromo
        if ci == 2:
            d.rectangle((120, G - 74, 262, G - 66), fill=con)
            for k in range(7):
                cx = 128 + k*20; d.polygon([(cx, G - 66), (cx + 8, G - 66), (cx + 12, G - 40), (cx + 4, G - 8), (cx - 2, G - 40)], fill=con, outline=sh)
            d.rectangle((120, G - 10, 262, G - 6), fill=(90, 150, 200))
        else:
            d.ellipse((130, G - 60, 250, G - 32), fill=con, outline=sh, width=2); d.rectangle((182, G - 34, 198, G - 8), fill=sh)
            d.arc((130, G - 36, 250, G + 20), 200, 340, fill=(190, 60, 60), width=4)
    if ci == 6:   # globo ONU
        d.ellipse((124, G - 100, 152, G - 72), fill=(70, 140, 220)); d.line([(124, G - 86), (152, G - 86)], fill=(255, 255, 255), width=1); d.line([(138, G - 100), (138, G - 72)], fill=(255, 255, 255), width=1)
    if ci in (0, 4, 7):   # curva desenhada subindo
        for k in range(14):
            a = (k/13)*math.pi + t*0.8; d.rectangle((100 + int(k*9), G - 160 - int(math.sin(a)*18), 103 + int(k*9), G - 157 - int(math.sin(a)*18)), fill=(255, 255, 255))
    _std_place(cv, d, base, th, t, talking, jump, ci, ctx, a=10)

KINDS.update({
 'bosman': (wrap(_bosman_mascot), _mk(('DECISÃO BOSMAN', '1995'), 'applause', 108)),
 'niemeyer': (wrap(_niemeyer_mascot), _mk(('NIEMEYER', '1907'), 'chime', 92)),
})


# --- 16/12: Corinthians bi mundial (Yokohama), Beethoven (batismo/nascimento), Boston Tea Party
def _crowd(d, t, y0=G - 190, rows=3):
    for k in range(rows):
        for x in range(2, 270, 9):
            on = (x//9 + k + int(t*2)) % 2
            d.rectangle((x, y0 + k*9, x + 5, y0 + k*9 + 6), fill=((250, 250, 250), (25, 25, 30))[on])

def _corinthians_mascot(cv, d, base, th, t, talking, jump, ci, ctx, md=None):
    d.rectangle((0, G - 4, 270, G + 4), fill=(55, 150, 70))
    for k in range(0, 270, 30): d.rectangle((k, G - 4, k + 14, G + 4), fill=(66, 166, 82))
    _crowd(d, t)
    if ci in (1, 7):    # bandeira do Japao
        d.rectangle((150, G - 150, 246, G - 96), fill=(250, 250, 250), outline=(120, 120, 120), width=2); d.ellipse((182, G - 138, 214, G - 108), fill=(205, 30, 45))
        d.rectangle((146, G - 154, 150, G - 4), fill=(190, 190, 195))
    if ci in (0, 3, 7, 2):   # trave com rede
        gx0, gx1, gy = 150, 256, G - 88
        for x in range(gx0 + 8, gx1, 12): d.line([(x, gy), (x, G)], fill=(190, 195, 210), width=1)
        for y in range(gy + 10, G, 12): d.line([(gx0, y), (gx1, y)], fill=(190, 195, 210), width=1)
        d.rectangle((gx0 - 3, gy - 3, gx0 + 2, G), fill=(250, 250, 250)); d.rectangle((gx1 - 2, gy - 3, gx1 + 3, G), fill=(250, 250, 250)); d.rectangle((gx0 - 3, gy - 3, gx1 + 3, gy + 2), fill=(250, 250, 250))
    if ci == 2:   # placar 1 x 0
        d.rectangle((96, G - 160, 168, G - 112), fill=(20, 22, 30), outline=(250, 250, 250), width=2)
        d.text((108, G - 150), "1 x 0", fill=(255, 220, 60))
    if ci == 4:   # luvas de goleiro
        for ox in (0, 44):
            d.rectangle((112 + ox, G - 100 + int(math.sin(t*5 + ox)*6), 142 + ox, G - 62 + int(math.sin(t*5 + ox)*6)), fill=(250, 200, 40), outline=(120, 90, 10), width=2)
    if ci == 5:   # cartao vermelho
        d.rectangle((150, G - 130 + int(math.sin(t*3)*4), 180, G - 80 + int(math.sin(t*3)*4)), fill=(220, 30, 40), outline=(120, 10, 20), width=2)
    if ci == 6:   # taca
        tx, ty = 150, G - 120 + int(math.sin(t*2)*4)
        d.polygon([(tx, ty), (tx + 56, ty), (tx + 44, ty + 40), (tx + 12, ty + 40)], fill=(245, 200, 50), outline=(150, 110, 20))
        d.rectangle((tx + 24, ty + 40, tx + 32, ty + 60), fill=(215, 165, 30)); d.rectangle((tx + 12, ty + 60, tx + 44, ty + 68), fill=(150, 110, 20))
        d.rectangle((tx - 8, ty + 4, tx, ty + 20), outline=(245, 200, 50), width=3); d.rectangle((tx + 56, ty + 4, tx + 64, ty + 20), outline=(245, 200, 50), width=3)
    if ci in (0, 1, 3, 7):
        u = (t*0.7) % 1; bx = 100 + int(u*110) if ci != 3 else 200; by = G - 10 - int(abs(math.sin(u*math.pi))*40) if ci != 3 else G - 50
    else:
        bx = 120; by = G - 10 - int(abs(math.sin(t*3))*14)
    d.ellipse((bx - 9, by - 9, bx + 9, by + 9), fill=(250, 250, 250), outline=(30, 30, 30), width=2); d.rectangle((bx - 3, by - 3, bx + 3, by + 3), fill=(30, 30, 30))
    _std_place(cv, d, base, th, t, talking, jump, ci, ctx, a=16)

def _beethoven_mascot(cv, d, base, th, t, talking, jump, ci, ctx, md=None):
    d.rectangle((0, G - 6, 270, G + 4), fill=(110, 80, 60))
    # piano de cauda lateral
    d.rectangle((120, G - 56, 262, G - 40), fill=(28, 26, 34)); d.rectangle((126, G - 40, 134, G - 6), fill=(28, 26, 34)); d.rectangle((248, G - 40, 256, G - 6), fill=(28, 26, 34))
    d.rectangle((126, G - 62, 256, G - 56), fill=(245, 245, 240))
    for x in range(128, 256, 8):
        d.rectangle((x, G - 62, x + 1, G - 56), fill=(30, 30, 30))
    k = int(t*6) % 14; d.rectangle((128 + k*8, G - 62, 134 + k*8, G - 56), fill=(255, 200, 120))
    for i in range(5):   # notas subindo
        u = ((t*0.5 + i*0.2) % 1); nx = 140 + i*24 + int(math.sin(u*6 + i)*8); ny = G - 70 - int(u*110)
        d.ellipse((nx, ny, nx + 8, ny + 6), fill=(250, 235, 160)); d.rectangle((nx + 7, ny - 12, nx + 8, ny + 2), fill=(250, 235, 160))
    if ci in (1, 2):   # pergaminho / certidao
        px, py = 118, G - 150 + int(math.sin(t*2)*3)
        d.rectangle((px, py, px + 56, py + 62), fill=(240, 225, 185), outline=(120, 90, 50), width=2)
        for j in range(5): d.rectangle((px + 6, py + 10 + j*9, px + 50, py + 12 + j*9), fill=(120, 95, 60))
        d.text((px + 8, py + 46), "17/12" if ci == 1 else "1770?", fill=(150, 30, 30))
    if ci == 4:   # orelha tapada + ondas
        d.ellipse((140, G - 130, 176, G - 90), fill=(235, 190, 150), outline=(150, 100, 70), width=2)
        d.line([(136, G - 134), (180, G - 86)], fill=(220, 40, 50), width=5); d.line([(180, G - 134), (136, G - 86)], fill=(220, 40, 50), width=5)
    if ci == 5:   # coro
        for i in range(5):
            cx = 150 + i*20; d.rectangle((cx, G - 126, cx + 10, G - 112), fill=(235, 190, 150)); d.rectangle((cx - 2, G - 112, cx + 12, G - 90), fill=(30, 40, 90))
    if ci == 6:   # lua
        d.ellipse((190, G - 190, 236, G - 144), fill=(250, 245, 210)); d.ellipse((204, G - 184, 244, G - 150), fill=(20, 22, 50))
        d.ellipse((190, G - 190, 236, G - 144), outline=(250, 245, 210), width=2)
    _std_place(cv, d, base, th, t, talking, jump, ci, ctx, a=12)

def _tea_mascot(cv, d, base, th, t, talking, jump, ci, ctx, md=None):
    for x in range(0, LW, 2):
        h = q(2 + math.sin(t*4 + x*0.12)*2)
        d.rectangle((x, G - 10 - h, x + 1, G + 10), fill=(36, 90, 150))
        if (x + int(t*30)) % 22 < 4: d.rectangle((x, G - 10 - h, x + 1, G - 9 - h), fill=(190, 220, 245))
    # navio
    sx = 118; bob = int(math.sin(t*2)*3)
    d.polygon([(sx, G - 40 + bob), (sx + 140, G - 40 + bob), (sx + 124, G - 10 + bob), (sx + 16, G - 10 + bob)], fill=(110, 70, 40), outline=(60, 35, 15))
    d.rectangle((sx + 70, G - 150 + bob, sx + 74, G - 40 + bob), fill=(90, 55, 30)); d.rectangle((sx + 30, G - 120 + bob, sx + 34, G - 40 + bob), fill=(90, 55, 30))
    d.polygon([(sx + 36, G - 116 + bob), (sx + 66, G - 112 + bob), (sx + 66, G - 70 + bob), (sx + 36, G - 74 + bob)], fill=(240, 232, 210), outline=(150, 140, 110))
    d.polygon([(sx + 78, G - 146 + bob), (sx + 120, G - 140 + bob), (sx + 120, G - 80 + bob), (sx + 78, G - 86 + bob)], fill=(240, 232, 210), outline=(150, 140, 110))
    n = min(ci + 1, 6)
    for i in range(n):   # caixas caindo no mar
        u = ((t*0.8 + i*0.31) % 1); cx = sx + 20 + i*18; cy = G - 58 + int(u*52)
        d.rectangle((cx, cy, cx + 14, cy + 12), fill=(150, 100, 50), outline=(70, 40, 15), width=1); d.line([(cx, cy + 6), (cx + 14, cy + 6)], fill=(70, 40, 15))
    if ci in (3, 6, 7):   # xicara de cha
        cx, cy = 100, G - 70 + int(math.sin(t*3)*3)
        d.rectangle((cx, cy, cx + 20, cy + 16), fill=(250, 250, 248), outline=(120, 120, 130), width=1); d.rectangle((cx + 20, cy + 3, cx + 26, cy + 11), outline=(250, 250, 248), width=2)
        d.rectangle((cx - 4, cy + 16, cx + 24, cy + 19), fill=(220, 220, 225))
    if ci in (4, 5):   # bandeira colonial: listras
        for k in range(7): d.rectangle((150, G - 190 + k*6, 230, G - 185 + k*6), fill=((205, 40, 50), (250, 250, 250))[k % 2])
        d.rectangle((150, G - 190, 180, G - 160), fill=(40, 70, 150))
    _std_place(cv, d, base, th, t, talking, jump, ci, ctx, a=12)

KINDS.update({
 'corinthians': (wrap(_corinthians_mascot), _mk(('CORINTHIANS', 'BI MUNDIAL'), 'applause', 108)),
 'beethoven': (wrap(_beethoven_mascot), _mk(('BEETHOVEN', 'SINFONIA'), 'chime', 88)),
 'teaparty': (wrap(_tea_mascot), _mk(('BOSTON', '1773'), 'splash', 96)),
})


# --- 17/12: estreia da serie na TV (televisor), primeiro voo dos irmaos Wright, Inter campeao mundial 2006
def _tvshow_mascot(cv, d, base, th, t, talking, jump, ci, ctx, md=None):
    d.rectangle((0, G - 6, 270, G + 4), fill=(96, 62, 120))
    tx0, ty0, tx1, ty1 = 112, G - 170, 258, G - 70
    d.rectangle((tx0 + 24, ty0 - 24, tx0 + 28, ty0 - 2), fill=(190, 190, 200)); d.rectangle((tx1 - 28, ty0 - 24, tx1 - 24, ty0 - 2), fill=(190, 190, 200))
    _px_line(d, tx0 + 26, ty0 - 2, tx0 + 6, ty0 - 40, (200, 200, 210)); _px_line(d, tx1 - 26, ty0 - 2, tx1 - 4, ty0 - 40, (200, 200, 210))
    d.rectangle((tx0, ty0, tx1, ty1), fill=(110, 72, 44), outline=(60, 36, 20), width=3)
    d.rectangle((tx0 + 8, ty0 + 8, tx1 - 8, ty1 - 8), fill=(20, 22, 30))
    bars = [(235, 235, 235), (235, 220, 50), (60, 200, 220), (70, 200, 80), (220, 70, 200), (225, 55, 55), (60, 80, 220)]
    sx0, sx1 = tx0 + 12, tx1 - 12; w = (sx1 - sx0)//7
    off = int(t*3) % 7
    for k in range(7):
        c = bars[(k + off) % 7] if ci in (0, 3) else bars[k]
        d.rectangle((sx0 + k*w, ty0 + 12, sx0 + k*w + w - 1, ty1 - 12), fill=c)
    for y in range(ty0 + 12, ty1 - 12, 4): d.line([(sx0, y), (sx1, y)], fill=(0, 0, 0), width=1)
    d.rectangle((tx0 + 12, ty0 + 12, tx0 + 40, ty0 + 20), fill=(255, 255, 255))
    lab = {1: "17/12/1989", 2: "ANO: 1987", 3: "ATRASO!", 4: "EP. 8", 5: "NATAL", 6: "JAN/1990", 7: "RECORDE!"}.get(ci)
    if lab:
        d.rectangle((sx0 + 6, ty0 + 36, sx1 - 6, ty0 + 62), fill=(20, 22, 30), outline=(255, 255, 255), width=2)
        d.text((sx0 + 14, ty0 + 44), lab, fill=(255, 225, 70))
    d.rectangle((tx0 + 40, ty1, tx1 - 40, ty1 + 14), fill=(70, 44, 26)); d.rectangle((tx0 + 20, ty1 + 14, tx1 - 20, G - 6), fill=(80, 50, 30))
    d.rectangle((tx1 - 22, ty1 - 24, tx1 - 12, ty1 - 14), fill=(220, 220, 225)); d.rectangle((tx1 - 22, ty1 - 10, tx1 - 12, ty1), fill=(220, 220, 225))
    if ci == 5:   # arvore de natal + neve
        for k in range(3): d.polygon([(46 + 64, G - 30 - k*22), (46 + 64 + 28 + k*10, G - 30 - k*22), (46 + 64 + 14 + k*5, G - 56 - k*22)], fill=(40, 140, 70))
    for i in range(6 if ci == 5 else 0):
        sxx = (i*45 + int(t*30)) % 270; syy = (int(t*50) + i*37) % 200 + 10
        d.rectangle((sxx, syy, sxx + 3, syy + 3), fill=(250, 250, 255))
    _std_place(cv, d, base, th, t, talking, jump, ci, ctx, a=14)

def _wright_mascot(cv, d, base, th, t, talking, jump, ci, ctx, md=None):
    d.rectangle((0, G - 6, 270, G + 4), fill=(224, 198, 132))
    d.polygon([(0, G - 6), (60, G - 22), (130, G - 6)], fill=(214, 186, 118)); d.polygon([(150, G - 6), (210, G - 28), (270, G - 6)], fill=(214, 186, 118))
    u = (t*0.25) % 1
    px = 112 + int(u*120) if ci not in (1, 7) else 130
    py = G - 120 + int(math.sin(t*2)*4) - (0 if ci in (0, 2, 3, 5) else 40)
    if ci in (1, 7): py = G - 40
    wing = (240, 226, 180); wd = (150, 120, 70)
    d.rectangle((px, py, px + 80, py + 7), fill=wing, outline=wd); d.rectangle((px, py + 22, px + 80, py + 29), fill=wing, outline=wd)
    for sxx in (px + 6, px + 40, px + 74): d.rectangle((sxx, py + 7, sxx + 2, py + 22), fill=wd)
    d.rectangle((px + 30, py + 16, px + 46, py + 20), fill=(60, 50, 40)); d.rectangle((px + 34, py + 12, px + 42, py + 16), fill=(235, 190, 150))
    d.rectangle((px + 84, py + 6, px + 86, py + 24), fill=(60, 60, 70) if int(t*14) % 2 else (150, 150, 160))
    d.rectangle((px - 20, py + 6, px, py + 12), fill=wing, outline=wd)
    if ci in (0, 2, 3, 4, 6):
        for i in range(4): d.line([(30 + ((i*70 - int(t*90)) % 240), py - 10 + i*14), (60 + ((i*70 - int(t*90)) % 240), py - 10 + i*14)], fill=(255, 255, 255), width=2)
    if ci == 1:   # relogio 10:35
        cx, cy = 200, G - 130
        d.ellipse((cx - 32, cy - 32, cx + 32, cy + 32), fill=(250, 250, 245), outline=(60, 50, 40), width=3)
        d.line([(cx, cy), (cx + int(6), cy - 18)], fill=(30, 30, 30), width=3); d.line([(cx, cy), (cx + 12, cy + 18)], fill=(30, 30, 30), width=2)
        d.text((cx - 18, cy + 36), "10:35", fill=(60, 40, 20))
    if ci == 2:   # contador de segundos
        d.rectangle((150, G - 190, 250, G - 150), fill=(30, 28, 36), outline=(250, 250, 250), width=2); d.text((166, G - 176), f"{min(12, int(t*3) % 13):02d} SEG", fill=(255, 220, 60))
    if ci == 5:   # camera / foto
        d.rectangle((160, G - 150, 220, G - 110), fill=(60, 60, 70), outline=(250, 250, 250), width=2); d.ellipse((178, G - 142, 202, G - 118), fill=(120, 170, 220), outline=(250, 250, 250), width=2)
    if ci == 6:   # rajada de vento
        for i in range(5): d.arc((120 + i*24, G - 90 + (i % 2)*10, 160 + i*24, G - 50 + (i % 2)*10), 200, 340, fill=(255, 255, 255), width=3)
    if ci == 7:   # museu
        d.rectangle((150, G - 150, 262, G - 130), fill=(235, 235, 230)); d.polygon([(146, G - 150), (206, G - 176), (266, G - 150)], fill=(215, 215, 210))
        for k in range(5): d.rectangle((156 + k*22, G - 130, 164 + k*22, G - 70), fill=(235, 235, 230))
    _std_place(cv, d, base, th, t, talking, jump, ci, ctx, a=12)

def _inter_mascot(cv, d, base, th, t, talking, jump, ci, ctx, md=None):
    d.rectangle((0, G - 4, 270, G + 4), fill=(55, 150, 70))
    for k in range(0, 270, 30): d.rectangle((k, G - 4, k + 14, G + 4), fill=(66, 166, 82))
    for k in range(3):
        for x in range(2, 270, 9):
            on = (x//9 + k + int(t*2)) % 2
            d.rectangle((x, G - 190 + k*9, x + 5, G - 190 + k*9 + 6), fill=((250, 250, 250), (205, 30, 40))[on])
    if ci in (0, 1, 7):   # bandeira do Japao
        d.rectangle((150, G - 150, 246, G - 96), fill=(250, 250, 250), outline=(120, 120, 120), width=2); d.ellipse((182, G - 138, 214, G - 108), fill=(205, 30, 45)); d.rectangle((146, G - 154, 150, G - 4), fill=(190, 190, 195))
    if ci in (2, 3, 4, 5):   # trave com rede
        gx0, gx1, gy = 150, 256, G - 88
        for x in range(gx0 + 8, gx1, 12): d.line([(x, gy), (x, G)], fill=(190, 195, 210), width=1)
        for y in range(gy + 10, G, 12): d.line([(gx0, y), (gx1, y)], fill=(190, 195, 210), width=1)
        d.rectangle((gx0 - 3, gy - 3, gx0 + 2, G), fill=(250, 250, 250)); d.rectangle((gx1 - 2, gy - 3, gx1 + 3, G), fill=(250, 250, 250)); d.rectangle((gx0 - 3, gy - 3, gx1 + 3, gy + 2), fill=(250, 250, 250))
    if ci == 2:
        d.rectangle((96, G - 160, 168, G - 112), fill=(20, 22, 30), outline=(250, 250, 250), width=2); d.text((108, G - 150), "1 x 0", fill=(255, 220, 60))
    if ci == 3:   # bola na rede
        d.ellipse((190, G - 70, 208, G - 52), fill=(250, 250, 250), outline=(30, 30, 30), width=2); d.rectangle((196, G - 64, 202, G - 58), fill=(30, 30, 30))
    if ci == 4:   # camisas azul-grená do rival (sem rostos)
        for k in range(4):
            sx = 118 + k*34; sy = G - 150 + int(math.sin(t*2 + k)*4)
            d.rectangle((sx, sy, sx + 24, sy + 30), fill=(170, 20, 70)); d.rectangle((sx + 8, sy, sx + 16, sy + 30), fill=(30, 60, 160)); d.rectangle((sx - 6, sy, sx, sy + 12), fill=(30, 60, 160)); d.rectangle((sx + 24, sy, sx + 30, sy + 12), fill=(30, 60, 160))
    if ci == 5:   # luvas do goleiro
        for ox in (0, 44):
            d.rectangle((112 + ox, G - 120 + int(math.sin(t*5 + ox)*6), 142 + ox, G - 82 + int(math.sin(t*5 + ox)*6)), fill=(250, 200, 40), outline=(120, 90, 10), width=2)
    if ci == 6:   # taca da Libertadores
        tx, ty = 150, G - 150 + int(math.sin(t*2)*4)
        d.polygon([(tx, ty), (tx + 56, ty), (tx + 44, ty + 40), (tx + 12, ty + 40)], fill=(245, 200, 50), outline=(150, 110, 20)); d.rectangle((tx + 24, ty + 40, tx + 32, ty + 60), fill=(215, 165, 30)); d.rectangle((tx + 12, ty + 60, tx + 44, ty + 68), fill=(150, 110, 20))
    if ci == 7:   # taca de campeao do mundo + globo
        d.ellipse((150, G - 120, 210, G - 60), fill=(70, 140, 220), outline=(250, 250, 250), width=2); d.line([(150, G - 90), (210, G - 90)], fill=(250, 250, 250), width=1); d.line([(180, G - 120), (180, G - 60)], fill=(250, 250, 250), width=1)
        d.polygon([(214, G - 150), (254, G - 150), (246, G - 120), (222, G - 120)], fill=(245, 200, 50), outline=(150, 110, 20)); d.rectangle((230, G - 120, 238, G - 100), fill=(215, 165, 30))
    u = (t*0.7) % 1; bx = 110 + int(u*90); by = G - 10 - int(abs(math.sin(u*math.pi))*36)
    if ci == 3: bx, by = 195, G - 61
    d.ellipse((bx - 9, by - 9, bx + 9, by + 9), fill=(250, 250, 250), outline=(30, 30, 30), width=2); d.rectangle((bx - 3, by - 3, bx + 3, by + 3), fill=(30, 30, 30))
    _std_place(cv, d, base, th, t, talking, jump, ci, ctx, a=16)

KINDS.update({
 'tvshow': (wrap(_tvshow_mascot), _mk(('ESTREIA NA TV', '1989'), 'chime', 100)),
 'wright': (wrap(_wright_mascot), _mk(('PRIMEIRO VOO', '1903'), 'engine', 96)),
 'inter': (wrap(_inter_mascot), _mk(('INTER', 'MUNDIAL 2006'), 'applause', 108)),
})


# ---------- 18/12: FINAL DA COPA 2022 e QUEBRA-NOZES ----------
def _copa22_mascot(cv, d, base, th, t, talking, jump, ci, ctx, md=None):
    d.rectangle((0, G - 4, 270, G + 4), fill=(48, 140, 66))
    for k in range(0, 270, 30): d.rectangle((k, G - 4, k + 14, G + 4), fill=(60, 158, 80))
    for k in range(3):   # arquibancada com torcida celeste e branca
        for x in range(2, 270, 9):
            on = (x//9 + k + int(t*2)) % 2
            d.rectangle((x, G - 190 + k*9, x + 5, G - 190 + k*9 + 6), fill=((120, 190, 235), (250, 250, 250))[on])
    def board(txt):
        d.rectangle((100, G - 170, 176, G - 128), fill=(20, 22, 30), outline=(250, 250, 250), width=2); d.text((110, G - 158), txt, fill=(255, 220, 60))
    def goal():
        gx0, gx1, gy = 160, 256, G - 88
        for x in range(gx0 + 8, gx1, 12): d.line([(x, gy), (x, G)], fill=(190, 195, 210), width=1)
        for y in range(gy + 10, G, 12): d.line([(gx0, y), (gx1, y)], fill=(190, 195, 210), width=1)
        d.rectangle((gx0 - 3, gy - 3, gx0 + 2, G), fill=(250, 250, 250)); d.rectangle((gx1 - 2, gy - 3, gx1 + 3, G), fill=(250, 250, 250)); d.rectangle((gx0 - 3, gy - 3, gx1 + 3, gy + 2), fill=(250, 250, 250))
    def cup(tx, ty):
        d.polygon([(tx, ty), (tx + 40, ty), (tx + 32, ty + 34), (tx + 8, ty + 34)], fill=(245, 200, 50), outline=(150, 110, 20)); d.ellipse((tx + 6, ty - 10, tx + 34, ty + 8), fill=(250, 215, 80), outline=(150, 110, 20)); d.rectangle((tx + 16, ty + 34, tx + 24, ty + 50), fill=(215, 165, 30)); d.rectangle((tx + 6, ty + 50, tx + 34, ty + 58), fill=(150, 110, 20))
    if ci == 0: board("3 x 3"); cup(190, G - 150 + int(math.sin(t*2)*4))
    if ci == 1:   # estadio e placar de data
        d.rectangle((110, G - 150, 250, G - 110), fill=(235, 225, 190), outline=(150, 120, 60), width=2); d.text((122, G - 138), "LUSAIL - CATAR", fill=(120, 30, 50))
        for k in range(6): d.rectangle((116 + k*22, G - 110, 122 + k*22, G - 70), fill=(220, 210, 175))
    if ci == 2: board("2 x 0"); goal()
    if ci == 3:
        board("2 x 2" if int(t*2) % 2 else "2 x 1"); goal()
        d.rectangle((110, G - 120, 170, G - 100), fill=(250, 220, 60), outline=(30, 30, 30), width=2); d.text((116, G - 116), "97 SEG", fill=(30, 30, 30))
    if ci == 4: board("3 x 3"); goal()
    if ci == 5:
        for k in range(3):
            bx = 130 + k*40; by = G - 120 - int(abs(math.sin(t*3 + k))*10)
            d.ellipse((bx - 11, by - 11, bx + 11, by + 11), fill=(250, 250, 250), outline=(30, 30, 30), width=2); d.rectangle((bx - 3, by - 3, bx + 3, by + 3), fill=(30, 30, 30))
        d.text((128, G - 90), "HAT-TRICK", fill=(255, 220, 60))
    if ci == 6: board("4 x 2"); goal(); d.ellipse((190, G - 14, 206, G + 2), fill=(250, 250, 250), outline=(30, 30, 30), width=2)
    if ci == 7:
        cup(176, G - 140 + int(math.sin(t*2)*4))
        for k, yr in enumerate(("1978", "1986", "2022")): d.text((112, G - 150 + k*18), yr, fill=(255, 220, 60))
    u = (t*0.7) % 1; bx = 110 + int(u*70); by = G - 10 - int(abs(math.sin(u*math.pi))*30)
    if ci in (0, 1, 2, 3, 4, 6, 7):
        d.ellipse((bx - 8, by - 8, bx + 8, by + 8), fill=(250, 250, 250), outline=(30, 30, 30), width=2); d.rectangle((bx - 3, by - 3, bx + 3, by + 3), fill=(30, 30, 30))
    _std_place(cv, d, base, th, t, talking, jump, ci, ctx, a=16)

def _quebra_mascot(cv, d, base, th, t, talking, jump, ci, ctx, md=None):
    d.rectangle((0, G - 4, 270, G + 4), fill=(225, 230, 240))
    for k in range(40):   # neve caindo
        sx = (k*47 + int(t*30)) % 270; sy = (k*83 + int(t*45)) % (G - 6)
        d.rectangle((sx, sy, sx + 2, sy + 2), fill=(255, 255, 255))
    def tree(x, y):
        d.polygon([(x, y), (x + 40, y), (x + 20, y - 40)], fill=(30, 120, 70)); d.polygon([(x + 4, y - 30), (x + 36, y - 30), (x + 20, y - 66)], fill=(40, 140, 80)); d.rectangle((x + 16, y, x + 24, y + 10), fill=(110, 70, 40))
        d.rectangle((x + 18, y - 70, x + 22, y - 66), fill=(250, 220, 60))
    if ci in (0, 7): tree(190, G - 20)
    if ci == 1:   # teatro / data
        d.rectangle((110, G - 140, 250, G - 100), fill=(235, 225, 190), outline=(150, 120, 60), width=2); d.text((124, G - 128), "MARIINSKY 1892", fill=(120, 30, 50))
        for k in range(6): d.rectangle((116 + k*22, G - 100, 122 + k*22, G - 62), fill=(220, 210, 175))
    if ci == 2:   # livro
        d.rectangle((120, G - 130, 240, G - 80), fill=(150, 40, 50), outline=(250, 220, 90), width=2); d.rectangle((126, G - 124, 234, G - 86), fill=(245, 235, 210)); d.text((140, G - 112), "HOFFMANN 1816", fill=(90, 40, 40))
    if ci == 3:   # bengala / prancheta + mao doente
        d.rectangle((150, G - 130, 210, G - 70), fill=(245, 245, 240), outline=(120, 120, 120), width=2); d.rectangle((174, G - 118, 186, G - 82), fill=(205, 40, 50)); d.rectangle((162, G - 106, 198, G - 94), fill=(205, 40, 50))
    if ci == 4:   # duas cortinas = programa duplo
        d.rectangle((110, G - 150, 250, G - 80), fill=(60, 30, 60)); d.rectangle((110, G - 150, 140, G - 80), fill=(190, 30, 50)); d.rectangle((220, G - 150, 250, G - 80), fill=(190, 30, 50)); d.text((150, G - 120), "OPERA + BALE", fill=(250, 220, 90))
    if ci == 5:   # celesta (teclado pequeno) com notas
        d.rectangle((110, G - 100, 250, G - 70), fill=(110, 70, 40), outline=(60, 40, 20), width=2)
        for k in range(10): d.rectangle((116 + k*13, G - 98, 124 + k*13, G - 76), fill=(250, 250, 245), outline=(100, 100, 100))
        for k in range(3):
            nx = 140 + k*36; ny = G - 150 - int(abs(math.sin(t*2 + k))*18)
            d.ellipse((nx, ny, nx + 12, ny + 9), fill=(250, 220, 90)); d.rectangle((nx + 10, ny - 18, nx + 12, ny + 4), fill=(250, 220, 90))
    if ci == 6:   # estrelas de critica negativas
        for k in range(3):
            d.text((130 + k*34, G - 130 + int(math.sin(t*3 + k)*4)), "X", fill=(205, 40, 50)); d.rectangle((126 + k*34, G - 134, 146 + k*34, G - 114), outline=(205, 40, 50), width=2)
    _std_place(cv, d, base, th, t, talking, jump, ci, ctx, a=14)

KINDS.update({
 'copa22': (wrap(_copa22_mascot), _mk(('FINAL DA COPA', '2022'), 'applause', 108)),
 'quebra': (wrap(_quebra_mascot), _mk(('QUEBRA-NOZES', '1892'), 'chime', 96)),
})
