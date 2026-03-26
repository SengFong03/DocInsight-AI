# DocInsight AI 📚🤖
**A Resilient, Localized Retrieval-Augmented Generation (RAG) PDF Q&A Assistant**

DocInsight AI is a full-stack web application that allows users to upload multiple PDF documents and interact with them in real-time. By utilizing a hybrid AI architecture, it ensures high availability, zero-latency inference, and enhanced data privacy.

## 🌟 Key Features
* **High-Fidelity Document Parsing:** Replaced legacy PDF loaders with Docling, enabling accurate Table-to-Markdown conversion and preserving structural integrity for complex layouts.
* **Source-Aware Retrieval:** Implemented Contextual Metadata Injection to prepend source identifiers to text chunks, ensuring accurate document attribution and eliminating "hallucinations" in multi-document queries.
* **Dynamic Hyperparameter Tuning:** Features a real-time Streamlit Sidebar for adjusting Top-K, Chunk Size, and Overlap, allowing manual optimization for different document types (Resumes vs. Research Papers).
* **LPU-Powered Inference:** Leveraged Groq (Llama 3.1) to deliver high-speed conversational responses, ensuring a lag-free user experience even with large-scale document contexts.

## 🛠️ Tech Stack
* **Parser:** Docling (IBM’s Document Understanding engine)
* **Orchestration:** LangChain
* **LLM:** Groq API (`llama-3.1-8b-instant`) for high-speed generation
* **Embeddings:** HuggingFace (`BAAI/bge-large-en-v1.5`) for local, offline vectorization
* **Vector Database:** FAISS (Facebook AI Similarity Search)

## 🚀 How It Works
1. **Structural Ingestion:** Docling analyzes the PDF, converting elements like tables and headers into structured Markdown.
2. **Metadata Injection:** The filename is injected into each text chunk (e.g., DOCUMENT_SOURCE: resume.pdf), forcing the LLM to perform strict Source Grounding.
3. **Optimized Retrieval:** User-defined Top-K parameters guide the FAISS index search, retrieving only the most semantically relevant and attributed fragments.
4. **Fast Generation:** The Groq LPU synthesizes the final answer with sub-second latency, providing real-time analysis.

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