"""
示例02：监督学习 - 分类与回归
=====================================

核心概念：
1. 分类 vs 回归
2. 训练集、验证集、测试集
3. 过拟合 vs 欠拟合
4. 特征工程

运行方式：
    python 02-supervised-learning.py
"""

import numpy as np
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression, LogisticRegression
from sklearn.metrics import accuracy_score, mean_squared_error
from sklearn.preprocessing import PolynomialFeatures

# 设置中文字体（避免乱码）
plt.rcParams['font.sans-serif'] = ['SimHei', 'Arial Unicode MS']
plt.rcParams['axes.unicode_minus'] = False


# ============================================================================
# 第一部分：分类 vs 回归
# ============================================================================

def classification_vs_regression():
    """
    【分类 vs 回归】通俗解释
    """
    print("=" * 60)
    print("【分类 vs 回归】监督学习的两大任务")
    print("=" * 60)

    comparison = """
    ┌─────────────┬──────────────────────┬──────────────────────┐
    │   特征      │       分类           │       回归           │
    ├─────────────┼──────────────────────┼──────────────────────┤
    │ 输出类型    │ 离散类别（标签）     │ 连续数值             │
    │ 问题类型    │ 判断题               │ 填空题               │
    │ 示例        │ 垃圾邮件分类         │ 房价预测             │
    │ 输入→输出   │ 邮件→垃圾/正常       │ 面积→价格            │
    │ 评估指标    │ 准确率               │ 均方误差             │
    │ Java类比    │ if-else判断          │ 数学公式计算         │
    └─────────────┴──────────────────────┴──────────────────────┘
    """
    print(comparison)

    print("\n【通俗类比】")
    print("""
    分类：判断题
    - 输入：邮件内容
    - 输出：垃圾邮件 OR 正常邮件（二选一）
    - 类比：考试判断题，答案只有对或错

    回归：填空题
    - 输入：房屋面积、位置、房间数
    - 输出：房价（如350万）
    - 类比：考试填空题，答案是具体数值
    """)


# ============================================================================
# 第二部分：分类示例 - 垃圾邮件分类
# ============================================================================

def classification_example():
    """
    【分类示例】垃圾邮件分类（二分类）
    """
    print("\n" + "=" * 60)
    print("【分类示例】垃圾邮件分类")
    print("=" * 60)

    from sklearn.feature_extraction.text import CountVectorizer
    from sklearn.naive_bayes import MultinomialNB

    # 1. 准备数据
    emails = [
        "中奖通知 免费领取",
        "恭喜中奖 限时优惠",
        "明天开会 项目讨论",
        "会议纪要 已发送",
        "免费 iPhone 中奖",
        "项目进度 更新",
    ]
    labels = [1, 1, 0, 0, 1, 0]  # 1=垃圾邮件, 0=正常邮件

    print("\n【步骤1】准备数据")
    print(f"邮件数量: {len(emails)}")
    print(f"垃圾邮件: {sum(labels)}封, 正常邮件: {len(labels)-sum(labels)}封")

    # 2. 特征提取
    vectorizer = CountVectorizer()
    X = vectorizer.fit_transform(emails)

    print("\n【步骤2】特征提取")
    print(f"词汇表: {list(vectorizer.vocabulary_.keys())}")

    # 3. 划分训练集和测试集
    X_train, X_test, y_train, y_test = train_test_split(
        X, labels, test_size=0.33, random_state=42
    )

    print("\n【步骤3】划分数据集")
    print(f"训练集: {len(X_train)}封")
    print(f"测试集: {len(X_test)}封")

    # 4. 训练模型
    model = MultinomialNB()
    model.fit(X_train, y_train)

    # 5. 预测
    y_pred = model.predict(X_test)
    accuracy = accuracy_score(y_test, y_pred)

    print("\n【步骤4】训练模型并预测")
    print(f"测试集准确率: {accuracy:.2%}")

    # 6. 预测新邮件
    new_emails = ["免费领取 中奖", "会议 时间"]
    new_X = vectorizer.transform(new_emails)
    predictions = model.predict(new_X)

    print("\n【步骤5】预测新邮件")
    for email, pred in zip(new_emails, predictions):
        result = "垃圾邮件" if pred == 1 else "正常邮件"
        print(f"  {email} → {result}")


# ============================================================================
# 第三部分：回归示例 - 房价预测
# ============================================================================

def regression_example():
    """
    【回归示例】房价预测
    """
    print("\n" + "=" * 60)
    print("【回归示例】房价预测")
    print("=" * 60)

    # 1. 生成模拟数据
    np.random.seed(42)
    n_samples = 100

    # 房屋面积（平方米）
    X = np.random.uniform(50, 150, n_samples).reshape(-1, 1)

    # 房价（万元）= 面积 * 3 + 随机噪声
    y = X.flatten() * 3 + np.random.normal(0, 20, n_samples)

    print("\n【步骤1】生成模拟数据")
    print(f"样本数量: {n_samples}")
    print(f"面积范围: {X.min():.0f}-{X.max():.0f}平方米")
    print(f"价格范围: {y.min():.0f}-{y.max():.0f}万元")

    # 2. 划分数据集
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42
    )

    # 3. 训练模型
    model = LinearRegression()
    model.fit(X_train, y_train)

    print("\n【步骤2】训练模型")
    print(f"学习到的规律: 房价 = 面积 × {model.coef_[0]:.2f} + {model.intercept_:.2f}")

    # 4. 预测并评估
    y_pred = model.predict(X_test)
    mse = mean_squared_error(y_test, y_pred)

    print("\n【步骤3】预测并评估")
    print(f"均方误差: {mse:.2f}万元²")

    # 5. 预测新房价
    new_areas = np.array([[80], [100], [120]])
    new_prices = model.predict(new_areas)

    print("\n【步骤4】预测新房价")
    for area, price in zip(new_areas, new_prices):
        print(f"  {area[0]}平方米的房子 → 预测价格: {price:.0f}万元")

    # 可视化（注释掉，避免在某些环境出错）
    # try:
    #     plt.figure(figsize=(10, 6))
    #     plt.scatter(X, y, alpha=0.5, label='真实数据')
    #     plt.plot(X, model.predict(X), 'r-', label='预测线', linewidth=2)
    #     plt.scatter(new_areas, new_prices, c='green', s=100, label='新预测', zorder=5)
    #     plt.xlabel('房屋面积（平方米）')
    #     plt.ylabel('房价（万元）')
    #     plt.title('线性回归：房价预测')
    #     plt.legend()
    #     plt.grid(True, alpha=0.3)
    #     plt.savefig('regression_example.png', dpi=100, bbox_inches='tight')
    #     print("\n【可视化】图表已保存为 regression_example.png")
    # except Exception as e:
    #     print(f"\n【可视化】跳过（{e}）")


# ============================================================================
# 第四部分：过拟合 vs 欠拟合
# ============================================================================

def overfitting_underfitting():
    """
    【过拟合 vs 欠拟合】理解模型复杂度的影响
    """
    print("\n" + "=" * 60)
    print("【过拟合 vs 欠拟合】")
    print("=" * 60)

    explanation = """
    【欠拟合】类比：题目太难
    - 给小学生做微积分题
    - 无论怎么教都学不会
    - 原因：模型太简单，无法学习数据规律
    - 解决：用更复杂的模型、增加特征

    【过拟合】类比：考前背答案
    - 学生背下了所有练习题的答案
    - 但考试时题目稍微变一下就不会了
    - 原因：模型记住了训练数据，但不会泛化
    - 解决：增加数据、正则化、早停

    【正好】类比：难度适中
    - 题目难度合适，学生能学会
    - 考试时遇到新题也能做对
    - 目标：找到模型复杂度的平衡点
    """
    print(explanation)

    # 生成示例数据
    np.random.seed(42)
    X = np.random.uniform(-3, 3, 20).reshape(-1, 1)
    y = 0.5 * X.ravel() ** 2 + X.ravel() + 2 + np.random.normal(0, 1, 20)

    print("\n【示例】用不同复杂度的模型拟合数据")

    # 欠拟合：线性模型（太简单）
    model_underfit = LinearRegression()
    model_underfit.fit(X, y)
    train_score_under = model_underfit.score(X, y)
    print(f"\n1. 欠拟合（线性模型）")
    print(f"   训练集R²得分: {train_score_under:.3f}（较低，学不会）")

    # 正好：二次模型
    X_poly = PolynomialFeatures(degree=2).fit_transform(X)
    model_good = LinearRegression()
    model_good.fit(X_poly, y)
    train_score_good = model_good.score(X_poly, y)
    print(f"\n2. 正好（二次模型）")
    print(f"   训练集R²得分: {train_score_good:.3f}（适中，效果好）")

    # 过拟合：高次多项式
    X_poly15 = PolynomialFeatures(degree=15).fit_transform(X)
    model_overfit = LinearRegression()
    model_overfit.fit(X_poly15, y)
    train_score_over = model_overfit.score(X_poly15, y)
    print(f"\n3. 过拟合（15次多项式）")
    print(f"   训练集R²得分: {train_score_over:.3f}（很高，但过拟合）")


# ============================================================================
# 第五部分：数据集划分
# ============================================================================

def train_validation_test_split():
    """
    【数据集划分】训练集、验证集、测试集的作用
    """
    print("\n" + "=" * 60)
    print("【数据集划分】训练集、验证集、测试集")
    print("=" * 60)

    explanation = """
    【训练集】类比：平时作业
    - 用途：训练模型，学习规律
    - 比例：通常占60-80%

    【验证集】类比：模拟考试
    - 用途：调整模型参数，选择最佳模型
    - 比例：通常占10-20%
    - 作用：防止过拟合，提前发现问题

    【测试集】类比：期末考试
    - 用途：最终评估模型性能
    - 比例：通常占10-20%
    - 重要：测试集绝不能用于训练！

    【Java类比】
    - 训练集 = 开发环境（写代码、测试）
    - 验证集 = 集成测试环境（联调）
    - 测试集 = 生产环境（真实用户数据）
    """
    print(explanation)

    # 代码示例
    from sklearn.model_selection import train_test_split

    # 生成模拟数据
    X = np.random.rand(100, 5)  # 100个样本，5个特征
    y = np.random.randint(0, 2, 100)  # 二分类标签

    print("\n【代码示例】")
    print(f"原始数据: {len(X)}个样本")

    # 第一次划分：训练集 + (验证集+测试集)
    X_train, X_val_test, y_train, y_val_test = train_test_split(
        X, y, test_size=0.3, random_state=42
    )

    # 第二次划分：验证集 + 测试集
    X_val, X_test, y_val, y_test = train_test_split(
        X_val_test, y_val_test, test_size=0.5, random_state=42
    )

    print(f"训练集: {len(X_train)}个样本 (70%)")
    print(f"验证集: {len(X_val)}个样本 (15%)")
    print(f"测试集: {len(X_test)}个样本 (15%)")


# ============================================================================
# 主函数
# ============================================================================

def main():
    print("\n" + "📊" * 30)
    print("监督学习示例 - 分类与回归")
    print("📊" * 30)

    classification_vs_regression()
    classification_example()
    regression_example()
    overfitting_underfitting()
    train_validation_test_split()

    print("\n" + "=" * 60)
    print("✅ 示例运行完成！")
    print("=" * 60)
    print("\n【下一步学习】")
    print("1. 阅读 03-neural-network-basics.py 了解神经网络基础")
    print("2. 思考：你工作中哪些问题是分类？哪些是回归？")


if __name__ == "__main__":
    main()
