"""
示例04：深度学习架构 - CNN、RNN、Transformer
==============================================

核心概念：
1. CNN（卷积神经网络）：图像识别
2. RNN（循环神经网络）：序列数据
3. Transformer：并行+注意力机制

运行方式：
    python 04-deep-learning-architectures.py
"""

def cnn_introduction():
    """CNN简介"""
    print("=" * 60)
    print("【CNN】卷积神经网络 - 图像识别专家")
    print("=" * 60)

    print("""
    【CNN是什么】
    专门处理图像数据的神经网络

    【类比】人眼看图
    - 浅层网络：识别简单特征（边缘、颜色）
    - 深层网络：识别复杂特征（眼睛、耳朵）
    - 输出层：识别完整对象（人脸、猫）

    【CNN核心组件】

    1. 卷积层（Convolutional Layer）
       - 作用：提取局部特征
       - 类比：滑动窗口，从图像中提取特征
       - 示例：3x3卷积核在图像上滑动

    2. 池化层（Pooling Layer）
       - 作用：降维，保留重要信息
       - 类比：图像缩放，保留主要特征
       - 示例：最大池化（取2x2区域的最大值）

    3. 全连接层（Fully Connected Layer）
       - 作用：综合决策
       - 类比：综合所有特征，做最终判断

    【CNN架构示例】
    输入(图像28x28)
      ↓
    卷积层(提取特征)
      ↓
    池化层(降维)
      ↓
    卷积层(提取更复杂特征)
      ↓
    池化层(降维)
      ↓
    全连接层(分类)
      ↓
    输出(10个类别)

    【应用场景】
    - 图像分类：猫vs狗
    - 目标检测：YOLO（检测物体位置）
    - 人脸识别：身份验证
    - 医疗影像：肿瘤检测
    """)


def rnn_introduction():
    """RNN简介"""
    print("\n" + "=" * 60)
    print("【RNN】循环神经网络 - 序列数据专家")
    print("=" * 60)

    print("""
    【RNN是什么】
    专门处理序列数据的神经网络

    【类比】读书理解
    - 逐字阅读，记住前面的内容
    - 理解后续内容时，结合前面的记忆

    【RNN核心特点】
    - 隐藏状态（Hidden State）：记忆前文信息
    - 序列处理：逐个处理输入

    【RNN工作流程】
    输入x₁ ──→ [RNN单元] ──→ 输出h₁
                              ↓
    输入x₂ ──→ [RNN单元] ──→ 输出h₂（结合h₁）
                              ↓
    输入x₃ ──→ [RNN单元] ──→ 输出h₃（结合h₂）

    【问题】梯度消失
    - 长序列时，前面的信息逐渐丢失
    - 类比：读长句子，忘了开头

    【LSTM/GRU解决方案】
    - 增加长期记忆能力
    - 类比：记笔记，随时查看
    """)


def transformer_introduction():
    """Transformer简介"""
    print("\n" + "=" * 60)
    print("【Transformer】革命性架构 - 并行+注意力")
    print("=" * 60)

    print("""
    【Transformer是什么】
    基于注意力机制的深度学习架构

    【类比】一眼看完整句话
    - RNN：逐字读（串行，慢）
    - Transformer：同时看到所有字（并行，快）

    【Transformer优势】

    1. 并行计算
       - RNN：必须等前一个词处理完
       - Transformer：所有词同时处理

    2. 长距离依赖
       - RNN：长句子会忘记开头
       - Transformer：记住所有词的关系

    3. 注意力机制
       - 关注重要部分
       - 理解词与词之间的关系

    【Transformer架构】

    Encoder（编码器）:
    输入 → 多头注意力 → 前馈网络 → 输出
              ↑
         (理解输入)

    Decoder（解码器）:
    输出 → 多头注意力 → 前馈网络 → 输出
              ↑         ↑
         (关注编码器)(生成输出)

    【应用】
    - BERT：理解（文本分类、问答）
    - GPT：生成（文本生成、对话）
    """)


def architecture_comparison():
    """架构对比"""
    print("\n" + "=" * 60)
    print("【架构对比】如何选择？")
    print("=" * 60)

    comparison = """
    ┌─────────────┬──────────┬────────────┬─────────────┐
    │   架构      │ 适用数据 │ 优势       │ 劣势        │
    ├─────────────┼──────────┼────────────┼─────────────┤
    │ CNN         │ 图像     │ 局部特征   │ 不适合序列  │
    │ RNN/LSTM    │ 序列     │ 变长输入   │ 训练慢      │
    │ Transformer │ 文本/图像 │ 并行、长距离│ 计算资源大 │
    └─────────────┴──────────┴────────────┴─────────────┘

    【选择建议】

    图像相关 → CNN
    - 图像分类、目标检测、人脸识别

    短序列 → RNN/LSTM
    - 时间序列预测（少量数据）

    长文本/复杂任务 → Transformer
    - 机器翻译、文本生成、问答系统
    """

    print(comparison)


def main():
    print("\n" + "🏗️" * 30)
    print("深度学习架构示例")
    print("🏗️" * 30)

    cnn_introduction()
    rnn_introduction()
    transformer_introduction()
    architecture_comparison()

    print("\n" + "=" * 60)
    print("✅ 示例运行完成！")
    print("=" * 60)
    print("\n【下一步学习】")
    print("1. 阅读 05-attention-mechanism.py 深入理解注意力机制")
    print("2. 思考：为什么Transformer能并行计算？")


if __name__ == "__main__":
    main()
