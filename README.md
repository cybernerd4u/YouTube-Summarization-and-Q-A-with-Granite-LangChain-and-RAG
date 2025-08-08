#  YouTube Summarization and Q&A with Granite, LangChain and RAG

A robust local application for **automatic YouTube video summarization and question answering**, using IBM Granite LLM, LangChain, FAISS-based RAG, and Whisper fallback transcription.

---

##  Features

-  Extracts and summarizes YouTube video transcripts.
-  Accepts natural language questions and answers based on the video.
-  Automatic fallback to **Whisper transcription** when subtitles are unavailable.
-  Uses **IBM Granite** (via Watsonx.ai SDK) for summarization and Q&A.
-  **FAISS** vector index for semantic retrieval (RAG).
-  Modular, production-ready structure with logging and error handling.

---

##  Project Structure

```

youtube-summarization/
├── main.py                     # Entry point for the app
├── config.py                   # Configuration constants (e.g., chunk size)
├── requirements.txt
├── downloads/                  # Audio files from Whisper fallback
├── utils/
│   ├── logger.py               # Logging setup
│   ├── transcript\_utils.py     # YouTube transcript extractor
│   ├── whisper\_utils.py        # Whisper fallback transcription
│   ├── processing\_utils.py     # Cleaning, chunking text
│   ├── embeddings\_utils.py     # FAISS index + embedding model
│   ├── summarizer\_utils.py     # Granite LLM summarizer
│   └── qa\_utils.py             # Q\&A chain with LangChain

````

---

##  Installation

```bash
git clone https://github.com/cybernerd4u/YouTube-Summarization-and-Q-A-with-Granite-LangChain-and-RAG.git
cd YouTube-Summarization-and-Q-A-with-Granite-LangChain-and-RAG

# Create virtual environment
python -m venv venv
venv\Scripts\activate on Windows

# Install dependencies
pip install -r requirements.txt
````

---

##  Configuration

Edit `config.py` to adjust:

```python
CHUNK_SIZE = 800
CHUNK_OVERLAP = 100
```

Also make sure to configure your IBM Watsonx credentials using environment variables or credentials file.

---

##  Usage

```bash
python main.py
```

Then follow the prompts:

```text
Enter YouTube video URL: https://www.youtube.com/watch?v=abc123
Enter your question: What is this video about?
```

If no transcript is available from YouTube, Whisper is automatically used.

---

##  Fallback Logic

1.  Try `youtube_transcript_api` first.
2.  If subtitles are unavailable, fallback to:

   * Download audio via `yt_dlp`
   * Transcribe using `Whisper`
3.  If `yt_dlp` fails (e.g., CAPTCHA, login required), you'll see:

   * `Sign in to confirm you're not a bot`
   * Solution: Follow [yt-dlp cookie instructions](https://github.com/yt-dlp/yt-dlp/wiki/FAQ#how-do-i-pass-cookies-to-yt-dlp)

---

##  Troubleshooting

### 🔹 Error: `Whisper transcription failed: HTTP Error 400`

* Check Whisper model setup (are you using `openai-whisper`, `faster-whisper`, or API-based?)
* Make sure audio file path is valid and file is downloaded.

### 🔹 Error: `Sign in to confirm you're not a bot`

* The video requires login.
* Workaround:

  * Export your cookies using browser extensions
  * Pass them to `yt_dlp` using `--cookies-from-browser chrome`

---

##  Tech Stack

| Tool                                                                          | Purpose                   |
| ----------------------------------------------------------------------------- | ------------------------- |
| [`youtube-transcript-api`](https://github.com/jdepoix/youtube-transcript-api) | Fetch YouTube subtitles   |
| [`yt-dlp`](https://github.com/yt-dlp/yt-dlp)                                  | Download YouTube audio    |
| [`Whisper`](https://github.com/openai/whisper)                                | Fallback transcription    |
| [`LangChain`](https://www.langchain.com/)                                     | LLM orchestration         |
| [`FAISS`](https://github.com/facebookresearch/faiss)                          | Similarity search         |
| [`ibm-watsonx-ai`](https://pypi.org/project/ibm-watsonx-ai/)                  | Access to IBM Granite LLM |

---

##  Sample Output

```
Summary:
The video discusses the fundamentals of quantum computing...

Answer:
Quantum computing is a method of computation that uses qubits...
```

---

##  To-Do

* [ ] Add CLI options (e.g., `--url`, `--question`)
* [ ] Web interface with Streamlit or Gradio
* [ ] Unit tests
* [ ] Dockerfile for deployment

---

##  License

MIT License. See `LICENSE` for details.

---

##  Acknowledgements

* OpenAI Whisper
* IBM watsonx.ai
* LangChain
* yt-dlp contributors

---

##  Contributions Welcome!

PRs, issues, and feedback are warmly encouraged.

```

