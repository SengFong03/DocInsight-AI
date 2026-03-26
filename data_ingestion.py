# data_ingestion.py
import os
# import unstructured_pytesseract
from dotenv import load_dotenv
# from PyPDF2 import PdfReader
from langchain_text_splitters import RecursiveCharacterTextSplitter
# from unstructured.partition.pdf import partition_pdf
from docling.document_converter import DocumentConverter, PdfFormatOption
from docling.datamodel.base_models import InputFormat
from docling.datamodel.pipeline_options import PdfPipelineOptions
from pathlib import Path
from langchain_core.documents import Document

load_dotenv()

# unstructured_pytesseract.pytesseract.tesseract_cmd = os.getenv("TESSERACT_CMD_PATH")


# def get_pdf_text(pdf_docs):
#     text = ""
#     for pdf in pdf_docs:
#         pdf_reader = PdfReader(pdf)
#         for page in pdf_reader.pages:
#             text += page.extract_text()
#     return text

# def get_text_chunks(text):
#     text_splitter = RecursiveCharacterTextSplitter(
#         separators=["\n\n", "\n", " ", ""],
#         chunk_size=1000,
#         chunk_overlap=200,
#         length_function=len
#     )
#     chunks = text_splitter.split_text(text)
#     return chunks

# def extract_pdf_chunks(file_path: str):
#     """
#     Extracts text chunks from a PDF file using the unstructured library.
#     It uses a high-resolution strategy to capture detailed content, including images and tables, and applies a chunking strategy based on titles to create manageable text segments for further processing.
#     """
    
#     elements = partition_pdf(
#         filename=file_path,
#         infer_table_structure=True,
#         strategy="hi_res",
#         extract_image_block_types=["Image", "Table"],
#         extract_image_block_to_payload=True,
#         chunking_strategy=None,
#         max_characters = 10000,
#         combine_text_under_n_characters = 2000,
#         new_after_n_chars = 6000,
#     )

#     return elements

# def process_elements_for_vectorstore(elements):
#     """
#     Processes the extracted elements from the PDF to prepare them for vector store ingestion.
#     """
#     documents = []
#     for el in elements:
#         # 1. 提取基础信息
#         metadata = {
#             "source": el.metadata.filename,
#             "page": el.metadata.page_number,
#             "type": el.category
#         }
        
#         # 2. 针对性处理（这里是精华）
#         if el.category == "Table":
#             table_html = el.metadata.text_as_html
#             # 表格：存 HTML 结构 + 页面信息
#             content = f"CONTEXT: This is a table from page {metadata['page']}\nDATA: {table_html if table_html else el.text}"
#         elif el.category == "Title":
#             # 标题：加个前缀，增加检索权重
#             content = f"SECTION TITLE: {el.text}"
#         elif el.category == "Image":
#             content = f"CONTENT FROM IMAGE/CHART on page {metadata['page']}: {el.text}"
#         else:
#             # 普通文本
#             content = el.text

#         # 3. 包装成 LangChain 的 Document 对象
#         from langchain_core.documents import Document
#         documents.append(Document(page_content=content, metadata=metadata))
    
#     return documents

def extract_pdf_with_doclings(tmp_path, original_filename, chunk_size, chunk_overlap):
    pdf_options = PdfPipelineOptions(
        do_ocr=True,
        do_table_structure=True
    )

    converter = DocumentConverter(
        format_options={
            InputFormat.PDF: PdfFormatOption(pipeline_options=pdf_options)
        }
    )
    
    # 2. 转换
    result = converter.convert(Path(tmp_path))
    markdown_content = result.document.export_to_markdown()
    print(f"DEBUG: Markdown content: '{markdown_content[:100]}...' Length: {len(markdown_content)}")

        # ⚠️ 防止空文档
    markdown_content = markdown_content.strip()
    if not markdown_content:
        print(f"WARNING: No text extracted from {original_filename}")
        return []
    
    # 3. 智能切片 (Chunking)
    # 因为表格很珍贵，我们把 chunk_size 设大，尽量不切断表格
    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=chunk_size, 
        chunk_overlap=chunk_overlap,
        separators=["\n\n", "\n", " ", ""]
    )
    
    texts = text_splitter.split_text(markdown_content)
    
    print(f"DEBUG: markdown_content length is {len(markdown_content)}")

    # 4. 返回 LangChain 需要的格式
    documents = []
    for t in texts:
        # 加上清晰的标识符，让 AI 无法忽视
        content_with_source = f"DOCUMENT_SOURCE: {original_filename}\n\n{t}"
        
        doc = Document(
            page_content=content_with_source, 
            metadata={"source": original_filename}
        )
        documents.append(doc)
    
    return documents