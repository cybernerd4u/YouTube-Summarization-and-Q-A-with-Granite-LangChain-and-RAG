# utils/whisper_utils.py

import os
import whisper
import subprocess
from datetime import datetime
from utils.logger import logger

def transcribe_with_whisper(video_url: str) -> str:
    try:
        timestamp = datetime.now().strftime("%Y%m%d%H%M%S")
        download_dir = "downloads"
        os.makedirs(download_dir, exist_ok=True)
        audio_path = os.path.join(download_dir, f"{timestamp}.mp3")

        logger.info("Downloading audio with yt_dlp...")

        command = [
            "yt-dlp",
            "--cookies", "youtube_cookies.txt",
            "-x", "--audio-format", "mp3",
            "-o", audio_path,
            video_url
        ]

        subprocess.run(command, check=True)

        logger.info("Running Whisper transcription...")
        model = whisper.load_model("base")
        result = model.transcribe(audio_path)

        return result["text"]
    
    except subprocess.CalledProcessError as e:
        logger.error(f"yt_dlp download failed: {e}")
        return ""
    except Exception as e:
        logger.error(f"Whisper transcription failed: {e}")
        return ""
