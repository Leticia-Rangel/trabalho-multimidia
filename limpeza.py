import re

# Abrir o arquivo original
with open("transcricao_por_pontuacao.txt", "r", encoding="utf-8") as f:
    linhas = f.readlines()

MIN_CARACTERES = 15   # mínimo de caracteres
MIN_PALAVRAS = 4      # mínimo de palavras

linhas_filtradas = []
for linha in linhas:
    match = re.match(r"\[(.*?)\]\s*(.*)", linha)
    if match:
        tempo = match.group(1)
        frase = match.group(2).strip()

        # Só mantém se tiver contexto suficiente
        if len(frase) >= MIN_CARACTERES or len(frase.split()) >= MIN_PALAVRAS:
            linhas_filtradas.append(f"[{tempo}] {frase}\n")

# Salvar em novo arquivo
with open("transcricao_filtrada.txt", "w", encoding="utf-8") as f:
    f.writelines(linhas_filtradas)

print("Arquivo filtrado gerado com sucesso!")
