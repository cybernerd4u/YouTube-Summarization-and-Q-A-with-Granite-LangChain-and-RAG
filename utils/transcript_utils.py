import re
from youtube_transcript_api import YouTubeTranscriptApi
from utils.logger import logger

def get_video_id(url: str) -> str:
    pattern = r"https:\/\/www\.youtube\.com\/watch\?v=([a-zA-Z0-9_-]{11})"
    match = re.search(pattern, url)
    return match.group(1) if match else None

def get_transcript(url: str):
    video_id = get_video_id(url)
    if not video_id:
        logger.error("Invalid YouTube URL.")
        return None
    try:
        srt = YouTubeTranscriptApi.list_transcripts(video_id)
        transcript = None
        for i in srt:
            if i.is_generated and not transcript:
                transcript = i.fetch()
            elif not i.is_generated:
                transcript = i.fetch()
        return transcript
    except Exception as e:
        logger.error(f"Transcript fetch failed: {e}")
        return None

