from utils.transcript_utils import get_transcript
from utils.processing_utils import process, chunk_text
from utils.embeddings_utils import get_embeddings, build_faiss_index
from utils.summarizer_utils import get_llm, summarize_text
from utils.qa_utils import retrieve_context, get_qa_chain, generate_answer
from config import CHUNK_SIZE, CHUNK_OVERLAP
from utils.logger import logger
from utils.whisper_utils import transcribe_with_whisper  # added

def run_pipeline():
    url = input("Enter YouTube video URL: ").strip()
    question = input("Enter your question: ").strip()

    # Step 1: Try to fetch YouTube transcript
    transcript = get_transcript(url)

    if not transcript:
        logger.warning("Transcript not found from YouTube API. Using Whisper fallback...")
        transcript = transcribe_with_whisper(url)

    if not transcript:
        logger.error(" Unable to retrieve transcript by any method.")
        return

    # Step 2: Process & Chunk
    processed = process(transcript)
    chunks = chunk_text(processed, CHUNK_SIZE, CHUNK_OVERLAP)

    # Step 3: Build Embeddings & FAISS Index
    embeddings = get_embeddings()
    faiss_index = build_faiss_index(chunks, embeddings)

    # Step 4: Summarize
    llm = get_llm()
    summary = summarize_text(llm, processed)
    print("\nSummary:\n", summary)

    # Step 5: Q&A
    context = retrieve_context(faiss_index, question)
    qa_chain = get_qa_chain(llm)
    answer = generate_answer(qa_chain, context, question)

    print("\nAnswer:\n", answer)

if __name__ == "__main__":
    run_pipeline()
