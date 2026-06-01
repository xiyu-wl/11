from langchain_ollama import ChatOllama

def test_ollama_connection():
    try:
        llm = ChatOllama(model="qwen2:0.5b", temperature=0)
        response = llm.invoke("Hello, how are you?")
        print("✅ Ollama连接成功！")
        print(f"模型响应: {response.content}")
        return True
    except Exception as e:
        print(f"❌ Ollama连接失败: {e}")
        print("请确保已安装Ollama并下载qwen2:0.5b模型")
        print("安装命令: ollama run qwen2:0.5b")
        return False

if __name__ == "__main__":
    test_ollama_connection()
