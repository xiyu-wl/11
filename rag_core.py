import os
import time
from typing import List, Tuple
from langchain_community.document_loaders import PyPDFLoader, Docx2txtLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_chroma import Chroma
from langchain_core.documents import Document
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

class RAGSystem:
    def __init__(self, persist_directory: str = "./chroma_db", use_ollama: bool = True):
        self.persist_directory = persist_directory
        self.use_ollama = use_ollama
        self.embedding_model = None
        self.llm = None
        self.text_splitter = RecursiveCharacterTextSplitter(
            chunk_size=1000,
            chunk_overlap=200,
            length_function=len,
            is_separator_regex=False,
        )
        self.retriever = None
        self.qa_chain = None
        self._init_models()

    def _init_models(self):
        if self.use_ollama:
            try:
                from langchain_ollama import OllamaEmbeddings, ChatOllama
                self.embedding_model = OllamaEmbeddings(model="nomic-embed-text")
                self.llm = ChatOllama(model="qwen2:0.5b", temperature=0)
                print("Using Ollama models")
            except Exception as e:
                print(f"Ollama not available: {e}")
                print("Please install Ollama or set use_ollama=False")
                raise e
        else:
            try:
                from langchain_openai import ChatOpenAI, OpenAIEmbeddings
                self.embedding_model = OpenAIEmbeddings()
                self.llm = ChatOpenAI(model="gpt-3.5-turbo", temperature=0)
                print("Using OpenAI models")
            except ImportError:
                try:
                    import subprocess
                    subprocess.check_call(["pip", "install", "langchain-openai", "openai"], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
                    from langchain_openai import ChatOpenAI, OpenAIEmbeddings
                    self.embedding_model = OpenAIEmbeddings()
                    self.llm = ChatOpenAI(model="gpt-3.5-turbo", temperature=0)
                except Exception as e:
                    print(f"Could not setup online models: {e}")
                    raise e

    def _safe_remove_directory(self, dir_path):
        """安全删除目录，处理文件锁定问题"""
        if not os.path.exists(dir_path):
            return

        import shutil
        for attempt in range(5):
            try:
                shutil.rmtree(dir_path, ignore_errors=True)
                return
            except Exception:
                time.sleep(0.5)

    def load_documents(self, folder_path: str) -> List[Document]:
        documents = []
        for filename in os.listdir(folder_path):
            file_path = os.path.join(folder_path, filename)
            if not os.path.isfile(file_path):
                continue
            if filename.lower().endswith(".pdf"):
                try:
                    loader = PyPDFLoader(file_path)
                    docs = loader.load()
                    documents.extend(docs)
                except Exception as e:
                    print(f"Error loading PDF {filename}: {e}")
            elif filename.lower().endswith(".docx"):
                try:
                    loader = Docx2txtLoader(file_path)
                    docs = loader.load()
                    documents.extend(docs)
                except Exception as e:
                    print(f"Error loading DOCX {filename}: {e}")
        return documents

    def split_documents(self, documents: List[Document]) -> List[Document]:
        return self.text_splitter.split_documents(documents)

    def create_vector_db(self, documents: List[Document], reset: bool = False):
        # 使用新的数据库目录，避免文件锁定问题
        if reset:
            self.retriever = None
            self._safe_remove_directory(self.persist_directory)
            # 使用带时间戳的新目录
            import datetime
            timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
            self.persist_directory = f"./chroma_db_{timestamp}"

        self.retriever = Chroma.from_documents(
            documents=documents,
            embedding=self.embedding_model,
            persist_directory=self.persist_directory
        ).as_retriever(search_kwargs={"k": 3})

    def get_retriever(self):
        if self.retriever is None:
            if os.path.exists(self.persist_directory):
                try:
                    self.retriever = Chroma(
                        persist_directory=self.persist_directory,
                        embedding_function=self.embedding_model
                    ).as_retriever(search_kwargs={"k": 3})
                except Exception:
                    self.retriever = None
        return self.retriever

    def query(self, question: str, chat_history: List[Tuple[str, str]] = None) -> str:
        retriever = self.get_retriever()
        if retriever is None:
            return "错误：知识库未初始化，请先构建知识库"

        docs = retriever.invoke(question)
        if not docs:
            return "文档中未找到相关答案"

        context = "\n\n".join([doc.page_content for doc in docs])

        qa_prompt = ChatPromptTemplate.from_messages([
            ("system", """你是一个基于参考文档的问答助手。请严格基于提供的参考文档内容回答问题。

规则：
1. 只使用文档中提供的信息进行回答
2. 如果文档中没有相关信息，明确说"文档中未找到相关答案"
3. 不要编造信息，不要使用外部知识
4. 回答要简洁明了，直接针对问题

参考文档：
{context}"""),
            ("human", "{question}")
        ])

        chain = qa_prompt | self.llm | StrOutputParser()

        result = chain.invoke({
            "context": context,
            "question": question
        })

        return result

    def get_document_count(self) -> int:
        retriever = self.get_retriever()
        if retriever is None:
            return 0
        try:
            return len(retriever.vectorstore.get()["documents"])
        except Exception:
            return 0
