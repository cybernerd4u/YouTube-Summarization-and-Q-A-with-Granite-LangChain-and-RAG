from langchain.prompts import PromptTemplate
from langchain.chains import LLMChain
from langchain_ibm import WatsonxLLM
from config import MODEL_ID, IBM_API_URL, IBM_PROJECT_ID

params = {
    "decoding_method": "greedy",
    "min_new_tokens": 1,
    "max_new_tokens": 500,
    "stop_sequences": ["\n\n"],
}

def get_llm():
    return WatsonxLLM(
        model_id=MODEL_ID,
        url=IBM_API_URL,
        project_id=IBM_PROJECT_ID,
        params=params
    )

def summarize_text(llm, text: str):
    prompt = PromptTemplate(
        input_variables=["transcript"],
        template="""
Summarize the following YouTube video transcript in terms of paragraph:

{transcript}

Your summary should have concise summary in terms of paragraph. Ignore any timestamps.
"""
    )
    chain = LLMChain(llm=llm, prompt=prompt, verbose=False)
    return chain.predict(transcript=text)
