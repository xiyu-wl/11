import os
from rag_core import RAGSystem

def main():
    print("正在初始化RAG系统...")
    rag = RAGSystem(use_ollama=True)

    docs_path = "docs"
    print(f"\n正在从 {docs_path} 加载文档...")

    documents = rag.load_documents(docs_path)
    print(f"成功加载 {len(documents)} 个文档")

    print("\n正在分割文档...")
    chunks = rag.split_documents(documents)
    print(f"分割成 {len(chunks)} 个文本块")

    print("\n正在构建向量数据库...")
    rag.create_vector_db(chunks, reset=True)
    print("向量数据库构建完成！")

    print("\n" + "="*50)
    print("RAG系统测试")
    print("="*50)

    test_questions = [
        "什么是自然语言处理？",
        "Transformer模型的主要特点是什么？",
        "BERT模型是如何预训练的？",
        "什么是词嵌入？",
        "NLP中有哪些常见的任务？",
        "人工智能的未来发展方向是什么？",
        "如何制作蛋糕？"
    ]

    for i, question in enumerate(test_questions, 1):
        print(f"\n问题 {i}: {question}")
        try:
            answer = rag.query(question)
            print(f"回答: {answer}")
        except Exception as e:
            print(f"错误: {e}")
        print("-" * 50)

if __name__ == "__main__":
    main()