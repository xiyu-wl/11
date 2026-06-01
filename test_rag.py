from rag_core import RAGSystem

def test_rag_system():
    rag = RAGSystem()
    
    test_questions = [
        "什么是自然语言处理？",
        "Transformer模型的主要特点是什么？",
        "BERT模型是如何预训练的？",
        "什么是词嵌入？",
        "NLP中有哪些常见的任务？",
        "人工智能的未来发展方向是什么？",
        "如何制作蛋糕？"
    ]
    
    print("正在测试RAG系统...")
    print("=" * 50)
    
    for question in test_questions:
        print(f"\n问题: {question}")
        try:
            answer = rag.query(question)
            print(f"回答: {answer}")
        except Exception as e:
            print(f"错误: {e}")
        print("-" * 50)

if __name__ == "__main__":
    test_rag_system()