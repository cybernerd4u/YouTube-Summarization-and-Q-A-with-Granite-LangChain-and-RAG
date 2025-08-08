from langchain.prompts import PromptTemplate
from langchain.chains import LLMChain

def retrieve_context(faiss_index, query, k=7):
    return "\n".join([doc.page_content for doc in faiss_index.similarity_search(query, k=k)])

def get_qa_chain(llm):
    qa_prompt = PromptTemplate(
        input_variables=["context", "question"],
        template="""
You are an expert assistant providing detailed answers based on the following video content.

Relevant Video Context: {context}

Based on the above context, please answer the following question:
Question: {question}
"""
    )
    return LLMChain(llm=llm, prompt=qa_prompt, verbose=False)

def generate_answer(chain, context, question):
    return chain.predict(context=context, question=question)
