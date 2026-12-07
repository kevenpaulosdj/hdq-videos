import json
def cfg(acc,panel,mascot,**kw):
    c=dict(acc=acc,kick=[255,255,255],panel=panel,border=acc,mascot=mascot,accessory="none",bpm=104,ped=[210,190,150],brand=[255,255,255]); c.update(kw); return c
T=lambda s:["text",s]
FIM2="Segue pra saber *o que se comemora amanhã*!"
def C(acc,pan,bpm,top,bot,hills,ground,cloud,mc=[230,190,150],stars=True):
    return cfg(acc,pan,mc,bpm=bpm,sky_top=top,sky_bot=bot,stars=stars,hills=hills,ground=ground,ped=[ground[0]-10,ground[1]-10,ground[2]-10],cloud=cloud)
S={}
S['lennon']=dict(mkind='dakota',face='sad',dress=['scarf'],label='MORTE DE JOHN LENNON',
 theme=C([240,215,150],[16,14,30,232],72,[18,20,50],[70,50,90],[30,28,60],[40,38,70],[200,200,230]),
 cards=[
 ("o cantor mais famoso do mundo foi morto na porta de casa, em Nova York! Hoje faz quarenta e seis anos da morte de John Lennon. São sete fatos, e o último ainda acontece todo ano.",
  [["hook","Morto na *porta de casa*!"],["kicker","8 DE DEZEMBRO DE 1980"],["kicker","A MORTE DE"],["title","JOHN LENNON"]]),
 ("Um: foi às dez e cinquenta da noite, em frente ao edifício Dakota, em Nova York. Lennon tinha quarenta anos.",
  [T("Fato *1*: *22h50*."),T("Na porta do *Dakota*."),T("Ele tinha *40* anos.")]),
 ("Dois: foram cinco tiros, e quatro acertaram suas costas. Tudo a poucos metros da entrada.",
  [T("Fato *2*: *5* tiros."),T("*4* acertaram."),T("A poucos metros da *entrada*.")]),
 ("Três: horas antes, ele tinha dado um autógrafo no disco Double Fantasy para o próprio assassino. Depois foi ao estúdio mixar uma música com a Yoko Ono.",
  [T("Fato *3*: horas antes."),T("Autografou o disco *Double Fantasy*."),T("Foi ao *estúdio* com a Yoko.")]),
 ("Quatro: ele chegou ao hospital Roosevelt sem vida, e a morte foi declarada às onze e quinze da noite.",
  [T("Fato *4*: hospital *Roosevelt*."),T("Morte às *23h15*."),T("Chegou *sem vida*.")]),
 ("Cinco: o mundo soube pela televisão, quando o narrador Howard Cosell anunciou a notícia durante uma partida de futebol americano ao vivo.",
  [T("Fato *5*: *ao vivo* na TV."),T("Anunciada em uma *partida*."),T("O mundo *parou*.")]),
 ("Seis: seis dias depois, milhões de pessoas fizeram dez minutos de silêncio. Mais de cem mil se reuniram no Central Park.",
  [T("Fato *6*: *10 minutos* de silêncio."),T("*Milhões* de pessoas."),T("*100 mil* no Central Park.")]),
 ("Sete: até hoje, todo dia oito de dezembro, a Yoko acende uma vela na janela do Dakota. E o assassino já teve a liberdade negada catorze vezes. Salva e manda pra um amigo que ama música! Segue pra saber o que se comemora amanhã! E aquela noite mudou a história porque, às dez e cinquenta,",
  [T("Fato *7*: toda *8/12*."),T("Uma *vela* na janela."),T("*Salva* e manda pro amigo!"),T(FIM2)]),
 ])
S['jobim']=dict(mkind='bossa',face='sad',dress=['panama'],label='MORTE DE TOM JOBIM',
 theme=C([245,200,110],[16,30,44,232],76,[250,170,110],[250,225,160],[60,130,110],[40,110,150],[255,235,210],stars=False),
 cards=[
 ("e o homem que fez o mundo inteiro cantar o Brasil morreu longe de casa! Hoje faz trinta e dois anos da morte de Tom Jobim. São sete fatos, e o último é o mais brasileiro.",
  [["hook","O Brasil *chorou* o Tom!"],["kicker","8 DE DEZEMBRO DE 1994"],["kicker","A MORTE DE"],["title","TOM JOBIM"]]),
 ("Um: Antônio Carlos Jobim nasceu na Tijuca, no Rio de Janeiro, em vinte e cinco de janeiro de mil novecentos e vinte e sete.",
  [T("Fato *1*: nasceu na *Tijuca*."),T("*25/1/1927*."),T("No *Rio de Janeiro*.")]),
 ("Dois: ele morreu em Nova York, aos sessenta e sete anos, de parada cardíaca, depois de uma cirurgia de câncer na bexiga.",
  [T("Fato *2*: morreu em *Nova York*."),T("Aos *67* anos."),T("Depois de uma *cirurgia*.")]),
 ("Três: Garota de Ipanema é uma das músicas mais gravadas da história, com mais de duzentas e quarenta versões.",
  [T("Fato *3*: *Garota de Ipanema*."),T("Mais de *240* versões."),T("Uma das *mais gravadas* do mundo.")]),
 ("Quatro: em mil novecentos e sessenta e cinco, a gravação com Stan Getz e João Gilberto ganhou o Grammy de gravação do ano. O disco levou também o de álbum do ano.",
  [T("Fato *4*: *Grammy* de 1965."),T("*Gravação* do ano."),T("E *álbum* do ano.")]),
 ("Cinco: ele também escreveu Águas de Março, uma das músicas mais amadas do Brasil.",
  [T("Fato *5*: *Águas de Março*."),T("Obra do *Tom*."),T("Amada por *todo* o Brasil.")]),
 ("Seis: foi enterrado no Rio, no cemitério São João Batista, doze dias depois, em vinte de dezembro.",
  [T("Fato *6*: enterrado no *Rio*."),T("Cemitério *São João Batista*."),T("Em *20/12/1994*.")]),
 ("Sete: o aeroporto do Galeão, no Rio, foi rebatizado com o nome dele em cinco de janeiro de mil novecentos e noventa e nove. Salva e manda pra um amigo que ama bossa nova! Segue pra saber o que se comemora amanhã! E o mundo ouviu o Brasil porque, de um apartamento no Rio,",
  [T("Fato *7*: o *Galeão*."),T("Tem o nome do *Tom*."),T("*Salva* e manda pro amigo!"),T(FIM2)]),
 ])
S['urss']=dict(mkind='uniao',face='happy',dress=['ushanka'],label='FIM DA URSS',
 theme=C([235,60,60],[30,12,16,232],80,[60,20,30],[200,70,60],[90,30,40],[70,40,50],[240,200,190]),
 cards=[
 ("o maior país do mundo deixou de existir em uma assinatura! Hoje faz trinta e cinco anos do acordo que acabou com a União Soviética. São sete fatos, e o último fechou a história.",
  [["hook","O maior país *deixou de existir*!"],["kicker","8 DE DEZEMBRO DE 1991"],["kicker","O FIM DA"],["title","URSS"]]),
 ("Um: o acordo foi assinado em oito de dezembro de mil novecentos e noventa e um, pelos líderes da Rússia, da Bielorrússia e da Ucrânia.",
  [T("Fato *1*: *8/12/1991*."),T("Líderes de *3* países."),T("Rússia, Bielorrússia e *Ucrânia*.")]),
 ("Dois: eles declararam que a União Soviética não existia mais, e criaram a Comunidade de Estados Independentes.",
  [T("Fato *2*: a URSS *não existia mais*."),T("Nasceu a *CEI*."),T("Tudo em *um papel*.")]),
 ("Três: a União Soviética tinha vinte e dois milhões e quatrocentos mil quilômetros quadrados. Era o maior país do mundo, com um sexto das terras do planeta.",
  [T("Fato *3*: *22,4 milhões* de km²."),T("O *maior* país do mundo."),T("*1/6* das terras do planeta.")]),
 ("Quatro: viviam ali mais de duzentos e noventa milhões de pessoas, em quinze repúblicas.",
  [T("Fato *4*: *290 milhões* de pessoas."),T("Em *15* repúblicas."),T("Um país *gigante*.")]),
 ("Cinco: ela existia desde trinta de dezembro de mil novecentos e vinte e dois. Durou menos de setenta anos.",
  [T("Fato *5*: criada em *1922*."),T("Durou menos de *70 anos*."),T("Caiu em *1991*.")]),
 ("Seis: em vinte e cinco de dezembro, Gorbachev renunciou, e entregou o controle dos códigos nucleares a Boris Iéltsin. A bandeira soviética foi baixada do Kremlin pela última vez.",
  [T("Fato *6*: *25/12/1991*."),T("Gorbachev *renunciou*."),T("A bandeira *desceu* do Kremlin.")]),
 ("Sete: no dia vinte e seis, o parlamento soviético se dissolveu, e o fim ficou oficial. Salva e manda pra um amigo que ama história! Segue pra saber o que se comemora amanhã! E a Guerra Fria acabou porque, em apenas um dia,",
  [T("Fato *7*: *26/12/1991*."),T("O fim ficou *oficial*."),T("*Salva* e manda pro amigo!"),T(FIM2)]),
 ])
for n,s in S.items():
    spec=dict(name=n,theme="generic",mkind=s['mkind'],face=s['face'],dress=s['dress'],label=s['label'],theme_cfg=s['theme'],cards=[[a,b] for a,b in s['cards']])
    json.dump(spec,open(f'spec_{n}.json','w'),ensure_ascii=False,indent=1)
    json.dump([c[0] for c in s['cards']],open(f'nar_{n}.json','w'),ensure_ascii=False,indent=1)
    print(n,sum(len(c[0].split()) for c in s['cards']))
