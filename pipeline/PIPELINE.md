# Pipeline diário (formato lista, ~1 min)
Scripts de referência (copie para uma pasta de trabalho, ex. /home/claude/dNN, e ajuste os caminhos dNN):
1. mkspec.py: gera spec_<n>.json (cards do motor) e nar_<n>.json (texto por card). Veja exemplo_spec.json / exemplo_nar.json.
2. Prévia: HDQ_WORK=<w> python3 motor/run.py spec_<n>.json --stills 1,12,24,34 (conferir layout; texto até y≈83 da camada, mascote x 22–62).
3. ElevenLabs: creative_create_flow; um nó tts (eleven_v4, voz 1GUkxQUjtQUnYfNagjql) por card; creative_run_flow_nodes (generations_count 1, nunca repetir); creative_get_flow_run_status (media[].url; re-consultar se pendente); dl.py baixa para v_<n>/NN.mp3.
4. bash prep3.sh <n> (atempo 1.65 + loudnorm) e python3 build.py <n> -> final_<n>.mp4 (card = voz + 0,45 s, mín 4 s). Alvo 50–60 s, 215–250 palavras.
5. QA de quadros, copiar para videos/AAAA-MM-DD/ e motor/specs/, commit e push.
Regras: tudo em LISTA; gancho chocante; fim em loop (narração de abertura começa no meio da frase; último card = CTA + 1ª metade dessa frase); sem rostos reais (só mascote e objetos); fatos confirmados em 2 fontes; sem ordinais.
Novos tipos de mascote: motor/mascot2.py (KINDS.update) e sons em motor/sound.py.
Legenda: gancho + "Salva e manda pra um amigo…! Segue pra saber o que se comemora amanhã." + hashtags. NÃO incluir linha "Busca:" nem "Vídeo feito com IA" e NÃO marcar isAiGenerated (pedido do dono do canal).
Buffer: org 6afa219be98b15041079c510; IG 6afa3dffece6dfde5fda764c (reel, shouldShareToFeed, isAiGenerated false), TikTok 6afa21d0ece6dfde5fd8c128 (isAiGenerated false), YouTube 6afa22cdece6dfde5fd8cbab (short, categoryId 22, public, madeForKids false, isAiGenerated false). customScheduled + dueAt em -03:00. Limite 10 agendados por canal; ~1 YouTube/24 h.
URL da mídia: https://raw.githubusercontent.com/kevenpaulosdj/hdq-videos/<commit>/videos/<data>/<arquivo>.mp4
