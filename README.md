# DocInsight AI 📚🤖
**A Resilient, Localized Retrieval-Augmented Generation (RAG) PDF Q&A Assistant**

DocInsight AI is a full-stack web application that allows users to upload multiple PDF documents and interact with them in real-time. By utilizing a hybrid AI architecture, it ensures high availability, zero-latency inference, and enhanced data privacy.

## 🌟 Key Features
* **Semantic PDF Chat:** Ask complex questions and get accurate answers based strictly on the uploaded document context.
* **Hybrid Architecture for Resilience:** Overcomes regional API limitations and cloud throttling by executing **document vectorization (Embeddings) entirely locally** via HuggingFace, while offloading LLM inference to the ultra-fast Groq LPU.
* **Data Privacy:** Your PDF text is chunked and embedded locally using FAISS. Only the highly relevant chunks are sent to the LLM, minimizing data exposure.
* **Conversational Memory:** Maintains chat history context across the session for natural, multi-turn conversations.

## 🛠️ Tech Stack
* **Frontend:** Streamlit
* **Orchestration:** LangChain
* **LLM:** Groq API (`llama-3.1-8b-instant`) for high-speed generation
* **Embeddings:** HuggingFace (`all-MiniLM-L6-v2`) for local, offline vectorization
* **Vector Database:** FAISS (Facebook AI Similarity Search)
* **Document Parsing:** PyPDF2

## 🚀 How It Works
1. **Document Ingestion:** Extracts text from uploaded PDFs and splits it into manageable, overlapping chunks using LangChain's `CharacterTextSplitter`.
2. **Local Vectorization:** Converts text chunks into mathematical vectors using a lightweight local HuggingFace model, storing them in a FAISS index.
3. **Semantic Retrieval:** When a user asks a question, the system queries the FAISS index to retrieve the most semantically relevant text chunks.
4. **Generation:** The retrieved context and the user's question are passed to the Groq API (Llama 3.1), which generates a precise, context-aware response.

## 💻 Installation & Setup

**1. Clone the repository**
```bash
git clone [https://github.com/YourUsername/DocInsight-AI.git](https://github.com/YourUsername/DocInsight-AI.git)
cd DocInsight-AI
```

**2. Create a virtual environment**
```bash
python -m venv venv
source venv/bin/activate  # On Windows use: venv\Scripts\activate
```

**3. Install dependencies**
```bash
pip install -r requirements.txt
```

**4. Set up environment variables**
Create a `.env` file in the root directory and add your Groq API key:
```text
GROQ_API_KEY=your_groq_api_key_here
```

**5. Run the application**
```bash
streamlit run app.py
```

## 📸 Screenshots
![DocInsight Web Interface](demo.png)