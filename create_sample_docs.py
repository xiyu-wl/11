from docx import Document
import os

docs_content = {
    "nlp_introduction.docx": """
自然语言处理技术介绍

第一章：自然语言处理概述

自然语言处理（Natural Language Processing，NLP）是人工智能领域的一个重要分支，它致力于使计算机能够理解、解释和生成人类语言。NLP结合了计算机科学、语言学和机器学习等多个领域的知识。

1.1 NLP的发展历程

自然语言处理的发展可以分为几个阶段：

1. 规则驱动阶段（1950-1990）：基于手工编写的语法规则和词典进行语言处理。

2. 统计方法阶段（1990-2010）：利用大规模语料库和统计模型进行训练。

3. 深度学习阶段（2010-至今）：基于神经网络的方法，特别是Transformer架构的出现，极大推动了NLP的发展。

1.2 NLP的应用领域

- 机器翻译
- 情感分析
- 问答系统
- 文本分类
- 命名实体识别
- 语音识别与合成

第二章：核心技术

2.1 词嵌入

词嵌入是将词语转换为低维向量表示的技术，使得语义相似的词语在向量空间中距离较近。

常用的词嵌入方法包括：
- Word2Vec
- GloVe
- FastText

2.2 语言模型

语言模型用于预测文本序列的概率分布。预训练语言模型是当前NLP的核心技术。

2.3 序列建模

处理文本序列的模型包括：
- RNN（循环神经网络）
- LSTM（长短期记忆网络）
- Transformer

第三章：挑战与展望

NLP仍然面临许多挑战，包括歧义消解、语境理解、多语言处理等。未来的研究方向包括更强大的预训练模型、少样本学习和可解释性研究。
""",
    
    "transformer_model.docx": """
Transformer模型详解

第一章：Transformer架构

Transformer是Google在2017年提出的一种新型神经网络架构，基于自注意力机制，彻底改变了NLP领域。

1.1 核心创新

Transformer的核心创新是自注意力机制（Self-Attention），它允许模型在处理每个位置时，能够关注输入序列中的所有位置。

1.2 模型结构

Transformer由编码器（Encoder）和解码器（Decoder）两部分组成：

编码器：
- 多层堆叠的编码器层
- 每层包含多头注意力和前馈神经网络

解码器：
- 多层堆叠的解码器层
- 每层包含掩码多头注意力、编码器-解码器注意力和前馈神经网络

第二章：多头注意力机制

2.1 注意力计算

注意力机制的核心公式：
Attention(Q, K, V) = softmax(QK^T / sqrt(d_k))V

其中Q是查询矩阵，K是键矩阵，V是值矩阵。

2.2 多头注意力

多头注意力通过多个并行的注意力头来捕捉不同类型的关系：
MultiHead(Q, K, V) = Concat(head_1, ..., head_h)W^O

第三章：Transformer的应用

Transformer架构已成为多种NLP任务的基础：

- BERT：基于Transformer编码器的预训练模型
- GPT：基于Transformer解码器的预训练模型
- T5：统一框架，将所有NLP任务转换为文本生成任务

第四章：优势与局限

优势：
- 并行计算效率高
- 长距离依赖建模能力强
- 易于扩展

局限：
- 计算复杂度较高
- 对长文本处理能力有限
""",
    
    "bert_model.docx": """
BERT模型详解

第一章：BERT简介

BERT（Bidirectional Encoder Representations from Transformers）是Google在2018年提出的预训练语言模型。

1.1 BERT的特点

- 基于Transformer编码器
- 双向上下文理解
- 掩码语言模型预训练

1.2 预训练任务

BERT使用两种预训练任务：

1. 掩码语言模型（Masked Language Model, MLM）：随机掩盖部分token，预测被掩盖的token。

2. 下一句预测（Next Sentence Prediction, NSP）：判断两个句子是否连续。

第二章：BERT架构

2.1 模型结构

BERT-base:
- 12层Transformer编码器
- 768维隐藏层
- 12个注意力头
- 约1.1亿参数

BERT-large:
- 24层Transformer编码器
- 1024维隐藏层
- 16个注意力头
- 约3.4亿参数

2.2 输入表示

BERT的输入包含三个部分：
- Token Embeddings：词嵌入
- Segment Embeddings：句子区分嵌入
- Position Embeddings：位置嵌入

第三章：BERT的应用

BERT在多种NLP任务上取得了突破：

- 问答任务（SQuAD）
- 自然语言推理（MNLI）
- 文本分类（MRPC）
- 命名实体识别（NER）

第四章：BERT的变体

- ALBERT：参数高效的BERT变体
- RoBERTa：优化训练的BERT
- ELECTRA：替换检测预训练任务
- DistilBERT：蒸馏版BERT，更小更快
""",
    
    "text_classification.docx": """
文本分类技术

第一章：文本分类概述

文本分类是将文本分配到预定义类别的任务，是NLP中最基础和应用最广泛的任务之一。

1.1 应用场景

- 垃圾邮件检测
- 情感分析
- 主题分类
- 意图识别
- 内容过滤

1.2 分类方法演进

1. 传统机器学习方法：
   - 朴素贝叶斯
   - 支持向量机
   - 逻辑回归

2. 深度学习方法：
   - CNN文本分类
   - RNN/LSTM分类
   - Transformer分类

第二章：特征提取

2.1 传统特征

- 词袋模型（Bag of Words）
- TF-IDF
- n-gram特征

2.2 深度学习特征

- 词嵌入特征
- 句子嵌入特征
- 预训练模型特征

第三章：深度学习分类模型

3.1 CNN模型

利用卷积神经网络提取局部特征，适合处理文本中的短语和模式。

3.2 RNN/LSTM模型

适合处理序列信息，能够捕捉上下文依赖关系。

3.3 Transformer模型

基于自注意力机制，能够建模长距离依赖。

第四章：评估指标

4.1 常用指标

- 准确率（Accuracy）
- 精确率（Precision）
- 召回率（Recall）
- F1分数

4.2 混淆矩阵

用于分析分类结果的详细情况，包括真正例、假正例、真负例、假负例。
""",
    
    "word_embedding.docx": """
词嵌入技术详解

第一章：词嵌入概述

词嵌入是将离散的词语转换为连续向量空间中的向量表示的技术。

1.1 为什么需要词嵌入

传统的独热编码存在以下问题：
- 维度灾难
- 无法表达词语之间的语义关系
- 稀疏性问题

词嵌入的优势：
- 低维稠密表示
- 语义相似的词距离相近
- 支持数学运算

1.2 词嵌入的性质

- 类比推理：vec("国王") - vec("男人") + vec("女人") ≈ vec("女王")
- 语义聚类：相似语义的词聚集在一起

第二章：经典词嵌入方法

2.1 Word2Vec

Word2Vec是Google在2013年提出的词嵌入方法，包含两种训练方式：

1. CBOW（Continuous Bag of Words）：用上下文预测中心词
2. Skip-gram：用中心词预测上下文

2.2 GloVe

GloVe（Global Vectors for Word Representation）是基于全局词频统计的词嵌入方法。

GloVe的目标是学习词向量，使得向量点积近似于词对的对数概率比。

2.3 FastText

FastText是Facebook提出的词嵌入方法，将词表示为字符n-gram的组合。

优势：
- 支持OOV（未登录词）
- 训练速度快

第三章：预训练词嵌入

3.1 常用预训练词嵌入

- Google News Word2Vec（300维）
- GloVe（多种维度可选）
- FastText（多语言支持）

3.2 使用预训练词嵌入

在下游任务中，可以直接使用预训练词嵌入作为初始化，或者进行微调。

第四章：上下文相关的词嵌入

传统词嵌入是静态的，同一个词在不同语境中具有相同的表示。

上下文相关的词嵌入：
- ELMo：基于双向LSTM的动态词嵌入
- BERT：基于Transformer的上下文词嵌入
- GPT：生成式预训练词嵌入

这类模型能够根据上下文动态调整词的表示，更好地处理一词多义问题。
"""
}

def create_documents(output_dir="docs"):
    os.makedirs(output_dir, exist_ok=True)
    
    for filename, content in docs_content.items():
        doc = Document()
        doc.add_paragraph(content.strip())
        doc.save(os.path.join(output_dir, filename))
        print(f"Created: {filename}")

if __name__ == "__main__":
    create_documents()