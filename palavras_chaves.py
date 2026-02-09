import re
import json
from sentence_transformers import SentenceTransformer
from keybert import KeyBERT

# 1. Ler frases do txt
frases = []
with open("transcricao_filtrada.txt", "r", encoding="utf-8") as f:
    for linha in f:
        match = re.match(r"\[(.*?)\]\s*(.*)", linha)
        if match:
            tempo = match.group(1)
            texto = match.group(2).strip()
            if texto:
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

# 3. Extrair palavras-chave
kw_model = KeyBERT()
for f in frases:
    keywords = kw_model.extract_keywords(f["text"], top_n=3)
    f["keywords"] = [kw for kw, score in keywords]


# 5. Categorias
categorias = {
    "music": 0,
    "people": 1,
    "gaming": 2,
    "sports": 3,
    "news": 4,
    "education": 5,
    "tv shows": 6,
    "movie": 7,
    "animation": 8,
    "vehicles": 9,
    "howto": 10,
    "travel": 11,
    "science": 12,
    "animals": 13,
    "kids": 14,
    "documentary": 15,
    "food": 16,
    "cooking": 17,
    "fashion": 18,
    "advertisement": 19
}

# 6. Mapear keywords para categorias (mesmo que não tenha)
saida = []
for f in frases:
    categorias_detectadas = []
    for kw in f["keywords"]:
        categoria_encontrada = None
        for cat, idx in categorias.items():
            if cat in kw.lower():
                categoria_encontrada = {"categoria": cat, "id": idx, "keyword": kw}
                break
        if categoria_encontrada:
            categorias_detectadas.append(categoria_encontrada)
        else:
            # mantém keyword sem categoria
            categorias_detectadas.append({"categoria": None, "id": None, "keyword": kw})

    saida.append({
        "start": f["start"],
        "end": f["end"],
        "text": f["text"],
        "categorias": categorias_detectadas
    })


# 7. Salvar resultado
with open("palavras_chave_categorias.json", "w", encoding="utf-8") as f:
    json.dump(saida, f, indent=4, ensure_ascii=False)

print("Arquivo salvo com palavras-chave, categorias e timestamps.")
