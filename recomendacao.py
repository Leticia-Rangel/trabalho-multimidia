import json
from collections import defaultdict

# Carregar o JSON das palavras-chave + categorias
with open("palavras_chave_categorias.json", "r", encoding="utf-8") as f:
    frases = json.load(f)

# Configurações
BLOCO_TEMPO = 60   # segundos por bloco
COOLDOWN = 60      # intervalo mínimo entre recomendações
MAX_RECOMENDACOES = 5

# Função para agrupar por bloco de tempo
def agrupar_por_bloco(frases, bloco_tempo):
    blocos = defaultdict(list)
    for f in frases:
        bloco_id = int(f["start"] // bloco_tempo)
        blocos[bloco_id].append(f)
    return blocos

# Agrupar frases em blocos
blocos = agrupar_por_bloco(frases, BLOCO_TEMPO)

# Aplicar cooldown e gerar recomendações
recomendacoes = []
ultimo_tempo = -COOLDOWN

for bloco_id in sorted(blocos.keys()):
    bloco_frases = blocos[bloco_id]
    tempo_inicio = bloco_frases[0]["start"]

    # Verifica cooldown
    if tempo_inicio - ultimo_tempo < COOLDOWN:
        continue

    # Junta keywords do bloco
    keywords = []
    for f in bloco_frases:
        for cat in f["categorias"]:
            keywords.append(cat["keyword"])

    # Remove duplicadas
    keywords = list(set(keywords))

    if keywords:
        # Seleciona até 5 keywords como recomendações
        videos = keywords[:MAX_RECOMENDACOES]
        recomendacoes.append({
            "tempo": tempo_inicio,
            "recomendacoes": videos
        })
        ultimo_tempo = tempo_inicio

# Salvar resultado
with open("recomendacoes_video.json", "w", encoding="utf-8") as f:
    json.dump(recomendacoes, f, indent=4, ensure_ascii=False)

print("Recomendações salvas em recomendacoes_video.json")
