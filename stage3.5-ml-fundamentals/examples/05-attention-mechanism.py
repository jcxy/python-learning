"""
示例05：注意力机制 - Transformer的核心
========================================

【重要】这是连接到LLM（阶段4）的核心概念！
理解注意力机制，就能理解GPT为什么能理解上下文

核心概念：
1. 什么是注意力机制
2. 自注意力（Self-Attention）
3. 多头注意力
4. 为什么Transformer需要注意力

运行方式：
    python 05-attention-mechanism.py
"""

import numpy as np


def attention_introduction():
    """注意力机制简介"""
    print("=" * 60)
    print("【注意力机制】关注重要的部分")
    print("=" * 60)

    print("""
    【注意力机制是什么】

    让模型关注输入数据的重要部分，忽略不重要的部分

    【类比】阅读理解
    - 文本："小明把球踢给小红，她很开心"
    - 问题："她"指代谁？
    - 注意力机制：关注"她"前面的词
    - 发现"小红"最相关（距离近、语义相关）
    - 结论："她"指代小红

    【传统RNN的问题】
    - 只能看前面几个词（短期记忆）
    - 长句子会忘记开头
    - 无法理解复杂的指代关系

    【注意力机制的解决】
    - 同时看到所有词
    - 计算词与词之间的关系
    - 理解长距离依赖
    """)


def self_attention_concept():
    """自注意力概念"""
    print("\n" + "=" * 60)
    print("【自注意力】理解词之间的关系")
    print("=" * 60)

    print("""
    【自注意力是什么】

    让每个词都关注其他所有词，理解它们之间的关系

    【类比】理解句子："The cat sat on the mat"

    词与词的关系：
    - "cat" 关注 "sat"（动作关系强）
    - "cat" 关注 "mat"（位置关系中等）
    - "cat" 关注 "The"（关系弱）

    【自注意力计算流程】（简化版）

    1. 为每个词生成三个向量：
       - Q (Query): 查询向量（我想找什么）
       - K (Key): 键向量（我的标签）
       - V (Value): 值向量（我的内容）

    2. 计算注意力分数：
       - 分数 = Q × K（相似度）
       - "cat"的Q × "sat"的K = 高分数（关系强）

    3. 转为概率（Softmax）：
       - 分数转为0-1的概率，和为1

    4. 加权求和：
       - 输出 = Σ(概率 × Value)
    """)


def self_attention_demo():
    """自注意力简化演示"""
    print("\n" + "=" * 60)
    print("【自注意力计算演示】")
    print("=" * 60)

    # 简化的词向量表示
    words = ["The", "cat", "sat"]
    word_vectors = np.array([
        [0.1, 0.2],  # The（冠词，不重要）
        [0.8, 0.1],  # cat（名词，重要）
        [0.2, 0.7],  # sat（动词，重要）
    ])

    # 在简化示例中，Q=K=V（实际会有不同的权重矩阵）
    Q = K = V = word_vectors

    print("\n【输入】句子：'The cat sat'")
    print("词向量表示：")
    for i, word in enumerate(words):
        print(f"  {word}: {word_vectors[i]}")

    # 计算注意力分数（点积）
    print("\n【步骤1】计算注意力分数（Q × K）")
    attention_scores = np.dot(Q, K.T)
    print("注意力分数矩阵：")
    print(attention_scores)

    print("\n解释：")
    print("  - The对cat的分数: 0.10（关系弱）")
    print("  - cat对sat的分数: 0.23（关系强）")

    # Softmax转为概率
    def softmax(x):
        e_x = np.exp(x - np.max(x))
        return e_x / e_x.sum()

    print("\n【步骤2】Softmax转为概率")
    attention_weights = softmax(attention_scores)
    print("注意力权重：")
    print(attention_weights)

    print("\n【步骤3】加权求和（简化示例）")
    # 以"cat"为例，展示它如何关注其他词
    cat_idx = 1
    print(f"\n'cat'的注意力分布：")
    for i, word in enumerate(words):
        print(f"  关注 {word}: {attention_weights[cat_idx][i]:.2%}")

    print("\n【关键洞察】")
    print("- cat最关注自己（100%）")
    print("- 在实际模型中，会关注其他相关词")
    print("- 这就是"自注意力"：每个词理解与其他词的关系")


def multi_head_attention():
    """多头注意力"""
    print("\n" + "=" * 60)
    print("【多头注意力】从多个角度理解")
    print("=" * 60)

    print("""
    【多头注意力是什么】

    用多个"头"同时关注不同的关系

    【类比】从多角度分析

    理解句子："苹果公司发布了新产品"

    头1（关注语法关系）：
    - "苹果" ──主语──→ "发布"
    - "新产品" ──宾语──→ "发布"

    头2（关注语义关系）：
    - "苹果" ──公司──→ "产品"
    - "发布" ──动作──→ "产品"

    头3（关注指代关系）：
    - 如果前面提到"水果"，"苹果"可能指水果
    - 如果前面提到"科技公司"，"苹果"指公司

    【多头注意力的优势】
    - 同时理解多种关系
    - 更丰富的语义表示
    - 这是Transformer强大的关键

    【GPT中的注意力】
    - GPT-3有96个注意力头
    - 每个头学习不同的关系模式
    - 组合起来，理解复杂的语言结构
    """)


def transformer_attention():
    """Transformer中的注意力"""
    print("\n" + "=" * 60)
    print("【Transformer中的注意力】")
    print("=" * 60)

    print("""
    【Encoder-Decoder注意力】

    Encoder（编码器）：
    - 理解输入句子
    - 使用自注意力理解词之间的关系

    Decoder（解码器）：
    - 生成输出句子
    - 使用两种注意力：
    1. 自注意力：关注已生成的词
    2. Encoder-Decoder注意力：关注输入的关键部分

    【GPT（Decoder-only）】
    - 只使用Decoder
    - 自注意力：关注上文
    - 生成：逐词预测下一个词

    【BERT（Encoder-only）】
    - 只使用Encoder
    - 自注意力：理解整个句子
    - 应用：文本分类、问答

    【T5（Encoder-Decoder）】
    - 完整的Transformer
    - 应用：机器翻译
    """)


def why_attention_matters():
    """为什么注意力重要"""
    print("\n" + "=" * 60)
    print("【为什么注意力机制如此重要？】")
    print("=" * 60)

    print("""
    【1. 解决长距离依赖】

    传统RNN：
    文本："The man who wore a black hat and carried a red umbrella is my teacher."
    问题：读到"is"时，RNN可能忘了"man"

    Transformer：
    - 注意力机制：直接关注"man"
    - 距离不是问题
    - 理解："is"的主语是"man"

    【2. 并行计算】

    RNN：
    - 必须等前一个词处理完
    - 串行，慢

    Transformer：
    - 所有词同时处理
    - 并行，快
    - 可以在GPU上高效运行

    【3. 可解释性】

    注意力权重可视化：
    - 可以看到模型关注哪些词
    - 理解模型的决策过程
    - 调试和改进模型

    【4. 通用性强】

    不仅仅用于NLP：
    - 图像：Vision Transformer (ViT)
    - 语音：WaveTransformer
    - 甚至推荐系统

    【连接到LLM】

    理解注意力机制后，你就理解了：
    1. GPT如何理解上下文
    2. 为什么GPT能记住长对话
    3. GPT的"智能"来自哪里
    """)


def main():
    print("\n" + "👀" * 30)
    print("注意力机制示例 - Transformer的核心")
    print("👀" * 30)

    attention_introduction()
    self_attention_concept()
    self_attention_demo()
    multi_head_attention()
    transformer_attention()
    why_attention_matters()

    print("\n" + "=" * 60)
    print("✅ 示例运行完成！")
    print("=" * 60)
    print("\n【下一步学习】")
    print("1. 阅读 06-nlp-basics.py 了解NLP基础")
    print("2. 阶段4（LLM）会用到注意力机制！")
    print("3. 思考：注意力机制如何帮助模型理解上下文？")


if __name__ == "__main__":
    main()
