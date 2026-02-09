import re
from sklearn.cluster import KMeans
from sentence_transformers import SentenceTransformer
from keybert import KeyBERT
import json

# 1. Ler o arquivo txt
frases = []
with open("transcricao_filtrada.txt", "r", encoding="utf-8") as f:
    for linha in f:
        match = re.match(r"\[(.*?)\]\s*(.*)", linha)
        if match:
            tempo = match.group(1)
            texto = match.group(2).strip()
            if texto:  # evita linhas vazias
                start, end = tempo.split("-")
                frases.append({
                    "start": float(start.strip()),
                    "end": float(end.strip()),
                    "text": texto
                })

# 2. Gerar embeddings
embed_model = SentenceTransformer('all-MiniLM-L6-v2')
for f in frases:
    f["embedding"] = embed_model.encode(f["text"])

# 3. Clusterização
embeddings = [f["embedding"] for f in frases]
n_clusters = 5
clustering_model = KMeans(n_clusters=n_clusters, random_state=42)
labels = clustering_model.fit_predict(embeddings)

for i, f in enumerate(frases):
    f["cluster"] = int(labels[i])

# 4. Extrair palavras-chave por cluster
kw_model = KeyBERT()
clusters = {}
for f in frases:
    cluster_id = f["cluster"]
    if cluster_id not in clusters:
        clusters[cluster_id] = []
    clusters[cluster_id].append(f)

saida = {}
for cluster_id, frases_cluster in clusters.items():
    textos = [fc["text"] for fc in frases_cluster]
    texto_unido = " ".join(textos)
    keywords = kw_model.extract_keywords(texto_unido, top_n=5)

    saida[cluster_id] = []
    for kw, score in keywords:
        ocorrencias = [f for f in frases_cluster if kw.lower() in f["text"].lower()]
        for oc in ocorrencias:
            saida[cluster_id].append({
                "keyword": kw,
                "score": score,
                "start": oc["start"],
                "end": oc["end"],
                "text": oc["text"]
            })

# 5. Salvar resultado
with open("clusters_com_tempo.json", "w", encoding="utf-8") as f:
    json.dump(saida, f, indent=4, ensure_ascii=False)

print("Clusters com palavras-chave e tempos salvos em clusters_com_tempo.json")
