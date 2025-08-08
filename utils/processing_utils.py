from langchain.text_splitter import RecursiveCharacterTextSplitter

def process(transcript: list) -> str:
    return "\n".join(
        [f"Text: {entry['text']} Start: {entry['start']}" for entry in transcript]
    )

def chunk_text(text: str, chunk_size: int, overlap: int):
    splitter = RecursiveCharacterTextSplitter(chunk_size=chunk_size, chunk_overlap=overlap)
    return splitter.split_text(text)
