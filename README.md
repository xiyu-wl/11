# RAG智能问答系统

基于本地知识库的智能问答系统，使用Ollama本地大模型和LangChain框架构建。

## 功能特性

- 📚 支持PDF和DOCX文档上传
- 🤖 支持本地Ollama模型（qwen2:0.5b）
- 🔍 智能检索相关文档内容
- 💬 交互式问答界面
- 📝 对话历史记录

## 环境要求

- Python 3.8+
- Ollama（本地模型运行）
- Windows操作系统

## 安装步骤

### 1. 安装Ollama

下载并安装Ollama：https://ollama.com/download

### 2. 下载模型

```bash
ollama pull qwen2:0.5b
ollama pull nomic-embed-text
```

### 3. 安装Python依赖

```bash
# 创建虚拟环境
python -m venv venv

# 激活虚拟环境
venv\Scripts\activate

# 安装依赖
pip install -r requirements.txt
```

## 使用说明

### 启动应用

```bash
streamlit run app.py
```

### 使用流程

1. 在浏览器打开 http://localhost:8501
2. 开启"使用本地Ollama模型"开关
3. 上传PDF或DOCX文档
4. 点击"构建知识库"
5. 输入问题并提问

## 项目结构

```
.
├── app.py              # Streamlit Web应用
├── rag_core.py         # RAG核心模块
├── test_ollama.py      # Ollama测试脚本
├── test_rag.py         # RAG测试脚本
├── test_rag_build.py   # 完整测试脚本
├── docs/               # 示例文档
├── venv/               # 虚拟环境（不提交）
└── requirements.txt    # 依赖列表
```

## 技术栈

- **Web框架**: Streamlit
- **LLM框架**: LangChain
- **向量数据库**: Chroma
- **本地模型**: Ollama (qwen2:0.5b)
- **文档加载**: PyPDFLoader, Docx2txtLoader

## 推送到GitHub

### 前置条件

1. 安装Git：https://git-scm.com/download/win
2. 确保已创建GitHub仓库：https://github.com/xiyu-wl/11

### 推送步骤

在项目目录下打开PowerShell或CMD，依次执行：

```bash
# 1. 初始化Git仓库
git init

# 2. 配置用户信息（替换为你的信息）
git config user.name "xiyu-wl"
git config user.email "your-email@example.com"

# 3. 添加所有文件
git add .

# 4. 提交
git commit -m "Initial commit: RAG智能问答系统"

# 5. 添加远程仓库
git remote add origin https://github.com/xiyu-wl/11.git

# 6. 推送到GitHub（使用你的token）
git branch -M main
git push -u origin main
```

### 使用Token认证

如果需要使用token认证，在推送时使用：

```bash
# 使用token格式：https://<token>@github.com/xiyu-wl/11.git
git remote set-url origin https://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@github.com/xiyu-wl/11.git
git push -u origin main
```

## 已知问题

- Windows文件锁定：已通过时间戳目录解决
- 大模型内存占用：建议使用小模型（qwen2:0.5b）

## 许可证

MIT License
