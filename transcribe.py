#!/usr/bin/env python3
"""
whisper-transcriber — Transcription automatique de fichiers audio/vidéo
Utilise OpenAI Whisper en local, aucune API key requise.
"""

import argparse
import os
import sys
import time
from pathlib import Path

try:
    import whisper
except ImportError:
    print("❌ Whisper non installé. Lance : pip install openai-whisper")
    sys.exit(1)

SUPPORTED_FORMATS = {".mp3", ".mp4", ".wav", ".m4a", ".mkv", ".avi", ".mov", ".flac", ".ogg", ".webm"}
MODELS = ["tiny", "base", "small", "medium", "large"]


def format_timestamp(seconds: float) -> str:
    """Convertit des secondes en timestamp SRT (HH:MM:SS,mmm)."""
    ms = int((seconds % 1) * 1000)
    s = int(seconds) % 60
    m = int(seconds // 60) % 60
    h = int(seconds // 3600)
    return f"{h:02d}:{m:02d}:{s:02d},{ms:03d}"


def save_txt(segments, output_path: Path):
    """Sauvegarde la transcription en texte brut."""
    with open(output_path, "w", encoding="utf-8") as f:
        for seg in segments:
            f.write(seg["text"].strip() + "\n")
    print(f"✅ TXT sauvegardé : {output_path}")


def save_srt(segments, output_path: Path):
    """Sauvegarde la transcription au format SRT (sous-titres)."""
    with open(output_path, "w", encoding="utf-8") as f:
        for i, seg in enumerate(segments, start=1):
            start = format_timestamp(seg["start"])
            end = format_timestamp(seg["end"])
            text = seg["text"].strip()
            f.write(f"{i}\n{start} --> {end}\n{text}\n\n")
    print(f"✅ SRT sauvegardé : {output_path}")


def transcribe(input_path: str, model_name: str, language: str | None, output_dir: str | None):
    path = Path(input_path)

    # Vérifications
    if not path.exists():
        print(f"❌ Fichier introuvable : {input_path}")
        sys.exit(1)

    if path.suffix.lower() not in SUPPORTED_FORMATS:
        print(f"❌ Format non supporté : {path.suffix}")
        print(f"   Formats acceptés : {', '.join(SUPPORTED_FORMATS)}")
        sys.exit(1)

    # Dossier de sortie
    out_dir = Path(output_dir) if output_dir else path.parent
    out_dir.mkdir(parents=True, exist_ok=True)
    base_name = path.stem

    print(f"\n🎙️  Fichier   : {path.name}")
    print(f"🤖 Modèle    : {model_name}")
    print(f"🌍 Langue    : {language if language else 'auto-détection'}")
    print(f"📁 Sortie    : {out_dir}\n")

    # Chargement du modèle
    print(f"⏳ Chargement du modèle '{model_name}'...")
    model = whisper.load_model(model_name)

    # Transcription
    print("⏳ Transcription en cours...\n")
    start_time = time.time()

    options = {"language": language} if language else {}
    result = model.transcribe(str(path), **options, verbose=False)

    elapsed = time.time() - start_time
    detected_lang = result.get("language", "inconnu")

    print(f"✅ Terminé en {elapsed:.1f}s")
    print(f"🌍 Langue détectée : {detected_lang}\n")

    # Sauvegarde
    segments = result["segments"]
    save_txt(segments, out_dir / f"{base_name}.txt")
    save_srt(segments, out_dir / f"{base_name}.srt")


def main():
    parser = argparse.ArgumentParser(
        description="Transcription automatique audio/vidéo avec Whisper",
        formatter_class=argparse.RawTextHelpFormatter,
        epilog="""
Exemples :
  python transcribe.py video.mp4
  python transcribe.py podcast.mp3 --model medium
  python transcribe.py interview.wav --model large --language fr
  python transcribe.py cours.mkv --output ./transcriptions
        """
    )

    parser.add_argument("input", help="Chemin vers le fichier audio ou vidéo")
    parser.add_argument(
        "--model", "-m",
        choices=MODELS,
        default="base",
        help="Modèle Whisper à utiliser (défaut: base)\n"
             "  tiny   → rapide, moins précis\n"
             "  base   → bon compromis vitesse/précision\n"
             "  small  → meilleure précision\n"
             "  medium → très bonne précision\n"
             "  large  → meilleur, mais lent"
    )
    parser.add_argument(
        "--language", "-l",
        default=None,
        help="Langue du fichier (ex: fr, en, es) — auto-détection si non spécifié"
    )
    parser.add_argument(
        "--output", "-o",
        default=None,
        help="Dossier de sortie pour les fichiers générés (défaut: même dossier que l'input)"
    )

    args = parser.parse_args()
    transcribe(args.input, args.model, args.language, args.output)


if __name__ == "__main__":
    main()
