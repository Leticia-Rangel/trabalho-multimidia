import whisper_timestamped as whisper
from keybert import KeyBERT
from collections import Counter
from sentence_transformers import SentenceTransformer
from sklearn.cluster import KMeans
import matplotlib.pyplot as plt


# Carregar modelo (pode ser "tiny", "base", "small", "medium", "large")
model = whisper.load_model("small")

# Transcrever o áudio extraído com FFmpeg
result = model.transcribe("C:/Users/letic/Downloads/audio.wav")

# Cada segmento já vem com texto + tempo inicial/final
segments = result["segments"]

print("Transcrição com temporizador:\n")
for seg in segments:
    start = seg["start"]   # tempo inicial em segundos
    end = seg["end"]       # tempo final em segundos
    text = seg["text"]
    print(f"[{start:.2f} - {end:.2f}] {text}")

# Se quiser salvar em arquivo:
with open("transcricao_com_tempo.txt", "w", encoding="utf-8") as f:
    for seg in segments:
        f.write(f"[{seg['start']:.2f} - {seg['end']:.2f}] {seg['text']}\n")
