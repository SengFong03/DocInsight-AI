# app.py
import os
import streamlit as st
import tempfile
from dotenv import load_dotenv
from htmlTemplates import css, bot_template, user_template

# 👉 核心秘密在这里：从你刚建的文件里导入函数！
from data_ingestion import extract_pdf_with_doclings
from model_chain import get_vectorstore, get_conversation_chain

def handle_userinput(user_question):
    response = st.session_state.conversation({'question': user_question})
    st.session_state.chat_history = response['chat_history']

    for i, message in enumerate(st.session_state.chat_history):
        if i % 2 == 0:
            st.write(user_template.replace("{{MSG}}", message.content), unsafe_allow_html=True)
        else:
            st.write(bot_template.replace("{{MSG}}", message.content), unsafe_allow_html=True)

    st.write("Retrieved Context Chunks:", response['source_documents'])

def main():
    load_dotenv()
    st.set_page_config(page_title="Chat with multiple PDFs", page_icon=":books:")
    st.write(css, unsafe_allow_html=True)

    if "conversation" not in st.session_state:
        st.session_state.conversation = None
    if "chat_history" not in st.session_state:
        st.session_state.chat_history = None
    
    st.header("Chat with multiple PDFs :books:")
    user_question = st.text_input("Ask a question about the PDFs:", key="user_input")
    if user_question:
        if "conversation" in st.session_state and st.session_state.conversation is not None:
            handle_userinput(user_question)
        else:
            st.warning("Please upload and process PDFs first to start chatting.")

    with st.sidebar:
        st.subheader("Configuration")
        chunk_size = st.slider("Chunk Size (characters)", min_value=1000, max_value=10000, value=4000, step=500)
        chunk_overlap = st.slider("Chunk Overlap (characters)", min_value=0, max_value=5000, value=200, step=100)
        k_value = st.slider("Number of Retrieved Chunks (k)", min_value=1, max_value=20, value=5)


        st.subheader("Upload your PDFs")
        pdf_docs = st.file_uploader("Upload PDFs", type=["pdf"], accept_multiple_files=True)
        if st.button("Process"):
            if not pdf_docs:
                st.warning("Please upload at least one PDF file.")
                return
            else:
                with st.spinner("Processing PDFs..."):
                    # 1. 数据清洗 (调用 data_ingestion.py)
                    # raw_text = get_pdf_text(pdf_docs)
                    # text_chunks = get_text_chunks(raw_text)
                    # # text_chunks = extract_pdf_chunks(pdf_docs[0])
                    all_documents = []
                    for pdf in pdf_docs:
                        with tempfile.NamedTemporaryFile(delete=False) as tmp_file:
                            tmp_file.write(pdf.read())
                            tmp_path = tmp_file.name
                            tmp_file.close()
                        try:
                            # elements = extract_pdf_chunks(tmp_path)
                            # documents = process_elements_for_vectorstore(elements)
                            documents = extract_pdf_with_doclings(tmp_path, pdf.name, chunk_size, chunk_overlap)
                            all_documents.extend(documents)
                        except Exception as e:
                            st.error(f"Error processing {pdf.name}: {str(e)}")
                        # finally:
                        #     if os.path.exists(tmp_path):
                        #         os.remove(tmp_path)
                        st.write("TOTAL DOCUMENTS:", len(all_documents))

                    # 2. AI 核心处理 (调用 model_chain.py)
                    if len(all_documents) == 0:
                        st.error("No documents were processed successfully. Please check your PDFs and try again.")
                        return
                    vectorstore = get_vectorstore(all_documents)
                    st.session_state.conversation = get_conversation_chain(vectorstore, k_value)

                    st.success("✅ Done! You can now chat with the PDFs.")
                    st.write("Total chunks:", len(all_documents))


        st.markdown("---") # 加个分隔线，区分开
        if st.button("Clear Chat History"):
            # 1. 清空聊天记录
            st.session_state.chat_history = None
            # 2. 清空对话链状态（强制重新初始化）
            if "conversation" in st.session_state:
                del st.session_state.conversation
            # 3. 立即刷新页面
            st.rerun()

if __name__ == '__main__':
    main()