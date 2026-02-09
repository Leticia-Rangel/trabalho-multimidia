import re

# Abrir o arquivo original
with open("transcricao_com_tempo.txt", "r", encoding="utf-8") as f:
    linhas = f.readlines()

# Regex para separar por pontuação
splitter = re.compile(r'([.!?,;])')

linhas_processadas = []
for linha in linhas:
    match = re.match(r"\[(.*?)\]\s*(.*)", linha)
    if match:
        tempo = match.group(1)
        frase = match.group(2).strip()

        # Quebrar por pontuação mantendo o delimitador
        partes = splitter.split(frase)
        # Rejuntar delimitador com a frase anterior
        subfrases = ["".join(partes[i:i+2]).strip() for i in range(0, len(partes), 2)]

        # Filtrar subfrases não vazias
        for sub in subfrases:
            if sub:
                linhas_processadas.append(f"[{tempo}] {sub}\n")

# Salvar em novo arquivo
with open("transcricao_por_pontuacao.txt", "w", encoding="utf-8") as f:
    f.writelines(linhas_processadas)

print("Arquivo separado por pontuação gerado com sucesso!")
