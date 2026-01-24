"""
示例07：词嵌入 - 从独热编码到词向量
========================================

【重要】这是理解LLM如何表示文本的关键概念！

核心概念：
1. 独热编码的局限
2. 词嵌入的解决方案
3. 词向量运算
4. Word2Vec、GloVe

运行方式：
    python 07-embeddings-demo.py
"""

import numpy as np


def one_hot_encoding_problem():
    """独热编码的问题"""
    print("=" * 60)
    print("【独热编码】问题：看不出相似性")
    print("=" * 60)

    print("""
    【独热编码示例】

    词      独热编码
    ─────────────────────
    苹果    [1, 0, 0]
    香蕉    [0, 1, 0]
    橘子    [0, 0, 1]

    【问题】
    - 苹果和橘子都是水果，但向量完全不相关
    - 无法计算词语相似度
    - 无法体现语义关系
    """)


def word_embeddings_solution():
    """词嵌入解决方案"""
    print("\n" + "=" * 60)
    print("【词嵌入】保留语义信息")
    print("=" * 60)

    print("""
    【词嵌入示例】（简化3维）

    词      词向量（水果性, 甜度, 颜色）
    ───────────────────────────────────
    苹果    [0.9, 0.8, 0.1]  (红)
    香蕉    [0.9, 0.9, 0.3]  (黄)
    橘子    [0.9, 0.7, 0.2]  (橙)
    汽车    [0.1, 0.2, 0.8]

    【优势】
    - 苹果和橘子的向量接近（都是水果）
    - 可以计算相似度
    - 保留语义关系

    【词向量运算】（经典例子）
    国王 - 男人 + 女人 = 王后
    中国 - 北京 + 巴黎 = 法国
    """)


def word_similarity_demo():
    """词相似度演示"""
    print("\n" + "=" * 60)
    print("【词相似度计算】")
    print("=" * 60)

    # 简化的词向量
    word_vectors = {
        '国王': np.array([0.9, 0.8, 0.1, 0.95]),
        '王后': np.array([0.1, 0.8, 0.1, 0.95]),
        '男人': np.array([0.9, 0.2, 0.3, 0.0]),
        '女人': np.array([0.1, 0.2, 0.3, 0.0]),
    }

    def cosine_similarity(a, b):
        """余弦相似度"""
        return np.dot(a, b) / (np.linalg.norm(a) * np.linalg.norm(b))

    print("\n词语相似度（余弦相似度）：")
    sim1 = cosine_similarity(word_vectors['国王'], word_vectors['王后'])
    sim2 = cosine_similarity(word_vectors['国王'], word_vectors['男人'])
    sim3 = cosine_similarity(word_vectors['男人'], word_vectors['女人'])

    print(f"国王 - 王后: {sim1:.2f}")
    print(f"国王 - 男人: {sim2:.2f}")
    print(f"男人 - 女人: {sim3:.2f}")

    print("\n【观察】")
    print("- 国王和王后最相似（都是皇室）")
    print("- 国王和男人也有相似性（都是男性）")


def word2vec_concept():
    """Word2Vec概念"""
    print("\n" + "=" * 60)
    print("【Word2Vec】如何学习词向量？")
    print("=" * 60)

    print("""
    【训练思想】
    "一个词的上下文定义了这个词"

    【两种训练方式】

    1. CBOW（Continuous Bag-of-Words）
       输入：上下文词
       输出：预测目标词
       示例："___很甜" → 预测"苹果"

    2. Skip-gram
       输入：目标词
       输出：预测上下文词
       示例："苹果" → 预测"很甜"、"好吃"

    【训练结果】
    - 语义相似的词向量接近
    - 语法关系也被捕捉
    """)


def embeddings_in_llm():
    """词嵌入在LLM中的应用"""
    print("\n" + "=" * 60)
    print("【词嵌入在LLM中】")
    print("=" * 60)

    print("""
    【GPT如何处理文本？】

    1. 文本 → 分词
       "Hello world" → ["Hello", "world"]

    2. 词 → 词嵌入
       "Hello" → [0.2, 0.5, ...] (维度：12288 for GPT-3)

    3. 词嵌入 → Transformer
       理解上下文和关系

    4. Transformer → 预测下一个词

    【为什么词嵌入重要？】
    - 计算机只能处理数字
    - 词嵌入将文本转为数字
    - 同时保留语义信息
    - 是LLM理解语言的起点

    【连接到Agent（阶段5）】
    - RAG中用词嵌入计算相似度
    - 向量数据库存储词嵌入
    - 语义搜索基于词嵌入
    """)


def main():
    print("\n" + "🔤" * 30)
    print("词嵌入示例 - 从文本到向量")
    print("🔤" * 30)

    one_hot_encoding_problem()
    word_embeddings_solution()
    word_similarity_demo()
    word2vec_concept()
    embeddings_in_llm()

    print("\n✅ 示例运行完成！")
    print("\n【下一步】阅读 08-ai-applications-overview.py 了解AI应用全景")


if __name__ == "__main__":
    main()
