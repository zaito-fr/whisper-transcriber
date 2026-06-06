# 🎙️ Whisper Transcriber

Transcription automatique de fichiers **audio et vidéo** en local, sans API key, sans internet.  
Génère un fichier `.txt` (texte brut) et un fichier `.srt` (sous-titres) prêts à l'emploi.

Basé sur [OpenAI Whisper](https://github.com/openai/whisper).

---

## ✨ Fonctionnalités

- 🎵 Supporte MP3, MP4, WAV, MKV, AVI, MOV, FLAC, OGG, WEBM
- 🌍 Détection automatique de la langue (ou spécification manuelle)
- 📄 Export `.txt` (texte brut) + `.srt` (sous-titres avec timestamps)
- 🤖 Choix du modèle Whisper selon tes besoins (vitesse vs précision)
- 🔒 100% local — aucune donnée envoyée à un serveur

---

## ⚡ Installation

### Prérequis

- Python 3.9+
- [ffmpeg](https://ffmpeg.org/download.html) installé sur le système

**Windows :**
```bash
winget install ffmpeg
```

**macOS :**
```bash
brew install ffmpeg
```

**Linux :**
```bash
sudo apt install ffmpeg
```

### Installation des dépendances Python

```bash
pip install -r requirements.txt
```

---

## 🚀 Utilisation

### Utilisation basique

```bash
python transcribe.py video.mp4
```

### Choisir un modèle

```bash
python transcribe.py podcast.mp3 --model medium
```

| Modèle | Vitesse | Précision | VRAM requise |
|--------|---------|-----------|--------------|
| tiny   | ⚡⚡⚡⚡ | ⭐        | ~1 GB        |
| base   | ⚡⚡⚡  | ⭐⭐      | ~1 GB        |
| small  | ⚡⚡    | ⭐⭐⭐    | ~2 GB        |
| medium | ⚡      | ⭐⭐⭐⭐  | ~5 GB        |
| large  | 🐢      | ⭐⭐⭐⭐⭐ | ~10 GB      |

### Spécifier la langue

```bash
python transcribe.py interview.wav --model large --language fr
```

### Choisir le dossier de sortie

```bash
python transcribe.py cours.mkv --output ./transcriptions
```

---

## 📁 Exemple de sortie

Pour un fichier `conference.mp4`, le script génère :

**`conference.txt`**
```
Bonjour à tous et bienvenue dans cette conférence.
Aujourd'hui nous allons parler de l'intelligence artificielle.
```

**`conference.srt`**
```
1
00:00:00,000 --> 00:00:03,500
Bonjour à tous et bienvenue dans cette conférence.

2
00:00:03,500 --> 00:00:07,200
Aujourd'hui nous allons parler de l'intelligence artificielle.
```

---

## 📄 Licence

MIT
