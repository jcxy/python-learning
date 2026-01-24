"""
示例03：神经网络基础 - 从感知机到深度网络
================================================

核心概念：
1. 什么是神经网络
2. 神经元的工作原理
3. 前向传播与反向传播
4. 激活函数的作用
5. 损失函数与梯度下降

运行方式：
    python 03-neural-network-basics.py
"""

import numpy as np
import matplotlib.pyplot as plt

plt.rcParams['font.sans-serif'] = ['SimHei', 'Arial Unicode MS']
plt.rcParams['axes.unicode_minus'] = False


def neural_network_introduction():
    """神经网络简介"""
    print("=" * 60)
    print("【神经网络】类比：专家团队")
    print("=" * 60)

    print("""
    【神经网络结构】类比：专家团队决策

    输入层（收集信息）：
    - 类比：信息收集员，收集原始数据
    - 示例：图像像素、文本词汇

    隐藏层（分析处理）：
    - 类比：专家团队，每个神经元专注一个特征
    - 示例：第一层识别边缘，第二层识别形状

    输出层（最终决策）：
    - 类比：决策者，综合所有专家意见
    - 示例：识别结果（猫/狗）
    """)


def single_neuron():
    """单个神经元的工作原理"""
    print("\n" + "=" * 60)
    print("【单个神经元】感知机模型")
    print("=" * 60)

    print("""
    【神经元的计算】
    y = f(w₁x₁ + w₂x₂ + ... + wₙxₙ + b)

    类比：做决策
    - x (输入)：各种因素（如：天气、温度）
    - w (权重)：每个因素的重要性
    - b (偏置)：基础倾向
    - f (激活函数)：决定是否"兴奋"

    示例：判断是否出门散步
    - 输入：天气好坏(x₁)、温度适宜(x₂)
    - 权重：天气更重要(w₁=0.7)、温度次要(w₂=0.3)
    - 计算：score = 0.7*天气 + 0.3*温度 + 偏置
    - 激活：如果score>0，则出门（输出1）
    """)

    # 简化的神经元计算
    def neuron(inputs, weights, bias):
        """单个神经元的计算"""
        total = np.dot(inputs, weights) + bias
        output = 1 / (1 + np.exp(-total))  # Sigmoid激活函数
        return output

    # 示例：判断图像是否是"猫"
    inputs = np.array([1, 1, 1])  # [有耳朵, 有胡须, 有尾巴]
    weights = np.array([0.3, 0.2, 0.5])  # 尾巴最重要
    bias = -0.5

    output = neuron(inputs, weights, bias)
    print(f"\n【示例】判断是否是猫")
    print(f"输入特征: 有耳朵={inputs[0]}, 有胡须={inputs[1]}, 有尾巴={inputs[2]}")
    print(f"权重: 耳朵={weights[0]}, 胡须={weights[1]}, 尾巴={weights[2]}")
    print(f"输出概率: {output:.2%}")
    print(f"结论: {'是猫' if output > 0.5 else '不是猫'}")


def forward_propagation():
    """前向传播"""
    print("\n" + "=" * 60)
    print("【前向传播】类比：做数学题")
    print("=" * 60)

    print("""
    【前向传播流程】
    1. 输入数据
    2. 逐层计算（输入层→隐藏层→输出层）
    3. 得到预测结果

    类比：做数学题
    - 题目：输入数据
    - 按公式计算：逐层计算
    - 得到答案：预测结果

    【多层网络示例】
    输入层(3个神经元)
        ↓
    隐藏层1(4个神经元)
        ↓
    隐藏层2(4个神经元)
        ↓
    输出层(1个神经元)
    """)


def backpropagation():
    """反向传播"""
    print("\n" + "=" * 60)
    print("【反向传播】类比：对答案找错误")
    print("=" * 60)

    print("""
    【反向传播流程】
    1. 前向传播：得到预测值
    2. 计算损失：对比预测值和真实值
    3. 反向传播：从输出层往回，计算每个权重的梯度
    4. 更新权重：根据梯度调整权重

    类比：对答案找错误
    1. 做题：前向传播，得到答案（可能错）
    2. 对答案：计算损失，看差多少
    3. 找错误：从最后一步往前找，哪里算错了
    4. 改进：调整计算方法（修改权重）
    5. 重做：下次做得更好

    【梯度下降】类比：下山找最低点
    - 你在山上，想下山谷（误差最小点）
    - 看周围哪个方向最陡（梯度）
    - 往那个方向走一步（更新权重）
    - 重复多次，直到到达谷底
    """)

    # 简化的梯度下降示例
    def loss_function(x):
        """损失函数：f(x) = x²"""
        return x ** 2

    def gradient(x):
        """梯度（导数）：f'(x) = 2x"""
        return 2 * x

    # 梯度下降
    x = 4.0  # 初始位置
    learning_rate = 0.1  # 学习率（步长）

    print("\n【示例】梯度下降最小化损失函数")
    print(f"初始位置: x={x}, 损失={loss_function(x):.2f}")

    for i in range(10):
        grad = gradient(x)
        x = x - learning_rate * grad  # 更新位置
        print(f"第{i+1}轮: x={x:.3f}, 梯度={grad:.3f}, 损失={loss_function(x):.4f}")


def activation_functions():
    """激活函数"""
    print("\n" + "=" * 60)
    print("【激活函数】类比：神经元的兴奋度")
    print("=" * 60)

    print("""
    【为什么需要激活函数？】
    - 没有激活函数：网络只是线性变换，等价于单层
    - 有激活函数：引入非线性，可以学习复杂模式

    类比：神经元的"兴奋度"
    - 没有激活函数：所有神经元都会"兴奋"（线性关系）
    - 有激活函数：只有信号够强才"兴奋"（非线性，更像真实大脑）

    【常见激活函数】

    1. Sigmoid：将值映射到0-1之间
       - 用途：二分类输出层
       - 优点：输出概率
       - 缺点：梯度消失

    2. ReLU (Rectified Linear Unit)：f(x) = max(0, x)
       - 用途：隐藏层（最常用）
       - 优点：解决梯度消失，计算快
       - 缺点：神经元死亡

    3. Softmax：将值转换为概率分布
       - 用途：多分类输出层
       - 优点：输出和为1的概率
    """)


def loss_functions():
    """损失函数"""
    print("\n" + "=" * 60)
    print("【损失函数】类比：考试打分")
    print("=" * 60)

    print("""
    【损失函数的作用】
    - 衡量预测值和真实值的差距
    - 指导模型如何改进

    类比：考试打分
    - 预测对了：损失小（得分高）
    - 预测错了：损失大（得分低）
    - 目标：让损失尽可能小（考试得高分）

    【常见损失函数】

    1. 均方误差（MSE）：回归任务
       MSE = (预测值 - 真实值)² / n
       - 用途：房价预测、销量预测

    2. 交叉熵（Cross-Entropy）：分类任务
       CE = -Σ(y*log(ŷ))
       - 用途：图像分类、垃圾邮件分类

    3. 优化器（Optimizer）：如何最小化损失
       - SGD：随机梯度下降
       - Adam：自适应学习率（最常用）
    """)


def simple_network_demo():
    """简单网络演示"""
    print("\n" + "=" * 60)
    print("【简单网络演示】3层网络")
    print("=" * 60)

    # 简化的3层网络（输入层4个神经元，隐藏层5个，输出层2个）
    print("""
    网络结构：
    输入层(4) ──→ 隐藏层(5) ──→ 输出层(2)
                 [ReLU]          [Softmax]

    参数数量：
    - 输入→隐藏：4×5 + 5(bias) = 25个参数
    - 隐藏→输出：5×2 + 2(bias) = 12个参数
    - 总计：37个参数

    前向传播：
    1. 输入x (维度4)
    2. h = ReLU(W₁x + b₁)  (隐藏层输出)
    3. y = Softmax(W₂h + b₂)  (输出层预测)
    """)

    # 模拟前向传播
    np.random.seed(42)
    x = np.random.rand(4)  # 输入
    W1 = np.random.rand(5, 4)  # 输入→隐藏权重
    b1 = np.random.rand(5)  # 隐藏层偏置
    W2 = np.random.rand(2, 5)  # 隐藏→输出权重
    b2 = np.random.rand(2)  # 输出层偏置

    # 前向传播
    h = np.maximum(0, np.dot(W1, x) + b1)  # ReLU激活
    y = np.dot(W2, h) + b2  # 输出层（未激活）

    print(f"\n【模拟前向传播】")
    print(f"输入: {x}")
    print(f"隐藏层输出: {h}")
    print(f"输出层logits: {y}")


def main():
    print("\n" + "🧠" * 30)
    print("神经网络基础示例")
    print("🧠" * 30)

    neural_network_introduction()
    single_neuron()
    forward_propagation()
    backpropagation()
    activation_functions()
    loss_functions()
    simple_network_demo()

    print("\n" + "=" * 60)
    print("✅ 示例运行完成！")
    print("=" * 60)
    print("\n【下一步学习】")
    print("1. 阅读 04-deep-learning-architectures.py 了解CNN、RNN、Transformer")
    print("2. 思考：神经网络为什么能学习复杂模式？")


if __name__ == "__main__":
    main()
