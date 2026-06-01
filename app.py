import streamlit as st
import os
import tempfile
import time
import shutil
from rag_core import RAGSystem
from langchain_core.documents import Document

st.set_page_config(page_title="RAG智能问答系统", page_icon="📚", layout="wide")

if "rag_system" not in st.session_state:
    use_ollama = st.sidebar.toggle("使用本地Ollama模型", value=False)
    if use_ollama:
        st.session_state.rag_system = RAGSystem(use_ollama=True)
    else:
        st.session_state.rag_system = RAGSystem(use_ollama=False)

if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

if "uploaded_files" not in st.session_state:
    st.session_state.uploaded_files = []

def safe_remove_directory(dir_path):
    """安全删除目录，处理文件锁定问题"""
    if not os.path.exists(dir_path):
        return

    for attempt in range(5):
        try:
            shutil.rmtree(dir_path, ignore_errors=True)
            return
        except Exception:
            time.sleep(0.5)

def save_uploaded_files(uploaded_files):
    temp_dir = tempfile.mkdtemp()
    saved_files = []

    for uploaded_file in uploaded_files:
        file_path = os.path.join(temp_dir, uploaded_file.name)
        with open(file_path, "wb") as f:
            f.write(uploaded_file.getbuffer())
        saved_files.append(file_path)

    return temp_dir

def load_documents_from_temp(temp_dir):
    documents = []

    for filename in os.listdir(temp_dir):
        file_path = os.path.join(temp_dir, filename)
        if not os.path.isfile(file_path):
            continue

        try:
            if filename.lower().endswith(".pdf"):
                from langchain_community.document_loaders import PyPDFLoader
                loader = PyPDFLoader(file_path)
                docs = loader.load()
                documents.extend(docs)
            elif filename.lower().endswith(".docx"):
                from langchain_community.document_loaders import Docx2txtLoader
                loader = Docx2txtLoader(file_path)
                docs = loader.load()
                documents.extend(docs)
        except Exception as e:
            st.error(f"加载文件 {filename} 时出错: {e}")

    return documents

st.title("📚 RAG智能问答系统")

col1, col2 = st.columns([1, 2])

with col1:
    st.subheader("文档上传")
    uploaded_files = st.file_uploader(
        "上传PDF或DOCX文件",
        type=["pdf", "docx"],
        accept_multiple_files=True,
        key="file_uploader"
    )

    if uploaded_files:
        st.session_state.uploaded_files = uploaded_files
        st.success(f"已上传 {len(uploaded_files)} 个文件")

        for file in uploaded_files:
            st.write(f"- {file.name}")

    if st.button("📥 构建知识库", disabled=not uploaded_files):
        with st.spinner("正在处理文档..."):
            temp_dir = save_uploaded_files(uploaded_files)
            documents = load_documents_from_temp(temp_dir)

            if documents:
                st.session_state.rag_system.create_vector_db(documents, reset=True)
                st.success(f"知识库构建完成！共处理 {len(documents)} 个文档")
            else:
                st.warning("未成功加载任何文档")

    st.subheader("知识库状态")
    chunk_count = st.session_state.rag_system.get_document_count()
    st.info(f"当前知识库文本块数量: **{chunk_count}**")

    if st.button("🔄 清空知识库"):
        st.session_state.rag_system.retriever = None
        st.session_state.rag_system.qa_chain = None
        safe_remove_directory(st.session_state.rag_system.persist_directory)
        st.session_state.chat_history = []
        st.success("知识库已清空")

with col2:
    st.subheader("问答交互")

    for i, (question, answer) in enumerate(st.session_state.chat_history):
        with st.chat_message("user"):
            st.write(question)
        with st.chat_message("assistant"):
            st.write(answer)

    user_input = st.text_input("请输入您的问题：", key="user_input")

    if st.button("💬 提问", disabled=not user_input):
        if st.session_state.rag_system.get_retriever() is None:
            st.warning("请先上传文档并构建知识库")
        else:
            with st.spinner("正在思考..."):
                answer = st.session_state.rag_system.query(
                    user_input,
                    st.session_state.chat_history
                )
                st.session_state.chat_history.append((user_input, answer))
                st.rerun()

st.sidebar.title("使用说明")
st.sidebar.markdown("""
1. **选择模型**: 使用右上角开关选择Ollama或在线模型
2. **上传文档**: 在左侧区域上传PDF或DOCX格式的文档
3. **构建知识库**: 点击"构建知识库"按钮处理上传的文档
4. **提问**: 在右侧输入框中输入问题，点击"提问"按钮
5. **查看历史**: 对话历史会显示在输入框上方
6. **清空知识库**: 点击"清空知识库"按钮可以重置

**Ollama模式**: 需要本地安装Ollama并下载qwen2:0.5b和nomic-embed-text模型

**在线模式**: 需要设置OPENAI_API_KEY环境变量
""")
