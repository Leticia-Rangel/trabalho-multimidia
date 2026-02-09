import re
from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity

frases = []
with open("transcricao_filtrada.txt", "r", encoding="utf-8") as f:
    for linha in f:
        match = re.match(r"\[(.*?)\]\s*(.*)", linha)
        if match:
            tempo = match.group(1)   # exemplo: "0.00 - 2.64"
            texto = match.group(2).strip()
            
            # separar início e fim
            start, end = tempo.split("-")
            start = float(start.strip())
            end = float(end.strip())

            frases.append({
                "start": start,
                "end": end,
                "text": texto
            })


embed_model = SentenceTransformer('all-MiniLM-L6-v2')

for f in frases:
    f["embedding"] = embed_model.encode(f["text"])



# Defina um limiar de similaridade (ajuste conforme necessário)
LIMIAR = 0.6  

segmentos = []
segmento_atual = {"start": frases[0]["start"], "end": None, "frases": [frases[0]["text"]]}

for i in range(1, len(frases)):
    sim = cosine_similarity([frases[i-1]["embedding"]], [frases[i]["embedding"]])[0][0]

    if sim < LIMIAR:
        # Fechar segmento atual
        segmento_atual["end"] = frases[i-1]["end"]
        segmentos.append(segmento_atual)

        # Iniciar novo segmento
        segmento_atual = {"start": frases[i]["start"], "end": None, "frases": [frases[i]["text"]]}
    else:
        # Continuar no mesmo segmento
        segmento_atual["frases"].append(frases[i]["text"])

# Fechar último segmento
segmento_atual["end"] = frases[-1]["end"]
segmentos.append(segmento_atual)

# Mostrar e salvar os segmentos detectados
with open("segmentos.txt", "w", encoding="utf-8") as f:
    for idx, s in enumerate(segmentos, start=1):
        linha_segmento = f"Segmento {idx}: {s['start']}s - {s['end']}s\n"
        print(linha_segmento.strip())
        f.write(linha_segmento)

        for frase in s["frases"]:
            linha_frase = f"   - {frase}\n"
            print(linha_frase.strip())
            f.write(linha_frase)

        f.write("\n")  # linha em branco entre segmentos


