"""
示例06：NLP基础 - 自然语言处理
=================================

核心概念：
1. 什么是NLP
2. 文本预处理
3. 语言模型
4. NLP发展史

运行方式：
    python 06-nlp-basics.py
"""

def nlp_introduction():
    """NLP简介"""
    print("=" * 60)
    print("【NLP】让计算机理解人类语言")
    print("=" * 60)

    print("""
    【NLP是什么】
    Natural Language Processing（自然语言处理）
    目标：让计算机理解、生成人类语言

    【应用场景】
    - 机器翻译：Google翻译
    - 文本分类：垃圾邮件分类
    - 情感分析：评论是好评还是差评
    - 问答系统：ChatGPT
    - 语音识别：Siri
    """)


def text_preprocessing():
    """文本预处理"""
    print("\n" + "=" * 60)
    print("【文本预处理】类比：做饭前的准备")
    print("=" * 60)

    print("""
    【为什么需要预处理？】
    计算机无法直接处理文本，需要转为数字

    【预处理步骤】

    1. 分词（Tokenization）
       输入： "我爱AI"
       输出： ["我", "爱", "AI"]

    2. 去除停用词
       输入： ["我", "爱", "的", "AI"]
       输出： ["爱", "AI"]
       （去掉"的"、"了"等无意义词）

    3. 词干化
       输入： ["running", "ran", "runs"]
       输出： ["run", "run", "run"]
       （统一词的不同形式）
    """)


def language_model():
    """语言模型"""
    print("\n" + "=" * 60)
    print("【语言模型】预测下一个词")
    print("=" * 60)

    print("""
    【语言模型是什么】
    计算词序列出现概率的模型

    【应用】预测下一个字
    输入： "今天天气真"
    输出： "好"（概率最高）

    【GPT就是语言模型】
    GPT = Generative Pre-trained Transformer
    - Generative（生成）：生成文本
    - Pre-trained（预训练）：在海量文本上训练
    - Transformer：使用Transformer架构

    【训练方式】
    给模型海量文本，让它预测下一个词
    - "今天天气真___" → "好"
    - 模型学会："天气"后面常跟"好"、"坏"
    """)


def nlp_history():
    """NLP发展史"""
    print("\n" + "=" * 60)
    print("【NLP发展史】")
    print("=" * 60)

    print("""
    第1代：规则系统（1950s-1980s）
    - 手写语法规则
    - 缺点：无法覆盖所有情况
    - 类比：教机器人语法书

    第2代：统计方法（1990s-2010s）
    - 从大量文本统计词频
    - 优点：更灵活
    - 缺点：需要大量数据
    - 类比：统计词语出现频率

    第3代：词向量（2013+）
    - Word2Vec、GloVe
    - 词语的数字化表示
    - 优点：保留语义信息
    - 类比：给词语打标签

    第4代：Transformer时代（2017+）
    - BERT、GPT
    - 上下文理解
    - 优点：真正的语义理解
    - 类比：像人一样理解语言
    """)


def main():
    print("\n" + "💬" * 30)
    print("NLP基础示例")
    print("💬" * 30)

    nlp_introduction()
    text_preprocessing()
    language_model()
    nlp_history()

    print("\n✅ 示例运行完成！")
    print("\n【下一步】阅读 07-embeddings-demo.py 了解词嵌入")


if __name__ == "__main__":
    main()
