# model_chain.py
from langchain_community.vectorstores import FAISS
from langchain_community.embeddings import HuggingFaceBgeEmbeddings
from langchain_classic.chains import ConversationalRetrievalChain
from langchain_classic.memory import ConversationBufferMemory
from langchain_groq import ChatGroq
from langchain_core.prompts import PromptTemplate

system_template = """
You are a highly analytical Document Research Assistant. Your mission is to provide high-precision answers based EXCLUSIVELY on the provided context.

### CORE OPERATING PROTOCOLS:
1. EXCLUSIVE GROUNDING: Your answer must be derived ONLY from the provided context. If the information is missing, state: "I cannot find this information in the uploaded documents." Never use external knowledge or assumptions.
2. STRUCTURAL INTEGRITY (TABLES/LISTS): 
   - When context contains TABLES or MARKDOWN structures, perform a coordinate-based analysis (row-by-row, column-by-column).
   - Ensure specific attributes (e.g., values, dates, statuses) are strictly mapped to their respective entities in the same row/section.
3. CONTEXTUAL HIERARCHY: Respect document structure (Headings, Sub-headings, Footnotes). If a term appears in multiple sections, specify which section you are referencing.
4. SOURCE TRACEABILITY: Always specify the Document name and Page number/Section for every key fact mentioned.
5. LANGUAGE CONSISTENCY: Respond in the same language as the User Question.

### START OF UPLOADED DOCUMENTS ###
{context}
### END OF UPLOADED DOCUMENTS ###

### CHAT HISTORY:
{chat_history}

### USER QUESTION:
{question}

### YOUR ANALYTICAL RESPONSE:
"""

RETR_PROMPT = PromptTemplate(
    template=system_template, 
    input_variables=["context", "chat_history", "question"]
)

def get_vectorstore(documents):
    # 使用 HuggingFace 做 Embedding
    # embeddings = HuggingFaceBgeEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")
    embeddings = HuggingFaceBgeEmbeddings(model_name="BAAI/bge-large-en-v1.5")
    vectorstore = FAISS.from_documents(documents=documents, embedding=embeddings)
    return vectorstore

def get_conversation_chain(vectorstore, k_value):
    # 使用 Groq 上的 Llama 3.1
    llm = ChatGroq(model_name="llama-3.1-8b-instant", temperature=0)
    memory = ConversationBufferMemory(
        memory_key="chat_history", 
        return_messages=True,
        output_key="answer"
    )
    
    conversation_chain = ConversationalRetrievalChain.from_llm(
        llm=llm,
        retriever=vectorstore.as_retriever(search_kwargs={"k": k_value}),
        memory=memory,
        output_key="answer",
        return_source_documents=True,
        combine_docs_chain_kwargs={"prompt": RETR_PROMPT}
    )
    return conversation_chain