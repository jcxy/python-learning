"""
示例01：机器学习入门 - 传统编程 vs 机器学习
=================================================

本示例帮助Java开发者理解机器学习的核心概念：
1. 什么是机器学习
2. 传统编程 vs 机器学习的区别
3. ML的三大类型（监督学习、无监督学习、强化学习）
4. 一个简单的ML示例：垃圾邮件分类

核心思想：用通俗易懂的方式，让你理解ML是什么，解决什么问题

运行方式：
    python 01-ml-introduction.py
"""

# ============================================================================
# 第一部分：传统编程 vs 机器学习
# ============================================================================

def traditional_programming_example():
    """
    【传统编程】类比：教孩子识别动物（告诉规则）

    传统编程的流程：
    1. 人总结规则（if-else）
    2. 把规则写成代码
    3. 计算机按规则执行

    优点：规则明确，容易理解
    缺点：规则复杂时难以编写，无法适应新情况
    """

    print("=" * 60)
    print("【传统编程示例】垃圾邮件分类")
    print("=" * 60)

    def classify_email_traditional(email: str) -> str:
        """
        传统方式：人工编写规则

        类比：告诉孩子"有斑点、长脖子的是斑马"
        """
        # 规则1：包含"中奖"关键词
        if "中奖" in email or "中奖通知" in email:
            return "垃圾邮件"

        # 规则2：包含"免费"关键词
        if "免费" in email or "限时免费" in email:
            return "垃圾邮件"

        # 规则3：全是大写字母
        if email.isupper():
            return "垃圾邮件"

        # 默认：正常邮件
        return "正常邮件"

    # 测试传统方法
    test_emails = [
        "恭喜！您已中奖100万！",
        "免费领取iPhone，限时优惠",
        "明天开会讨论项目进度",
        "请查收附件中的报告",
    ]

    print("\n【传统方法结果】")
    for email in test_emails:
        result = classify_email_traditional(email)
        print(f"邮件: {email[:30]:<30} → {result}")

    print("\n【问题】")
    print("1. 规则越来越多，难以维护")
    print("2. 垃圾邮件变种（如'中獎'用繁体）无法识别")
    print("3. 需要人工不断更新规则")


def machine_learning_example():
    """
    【机器学习】类比：教孩子识别动物（看图片学习）

    机器学习的流程：
    1. 收集数据（训练集）
    2. 提取特征（数据预处理）
    3. 训练模型（让算法自动学习规律）
    4. 预测新数据

    优点：自动发现规律，适应新情况
    缺点：需要大量数据，模型可能不可解释
    """

    print("\n" + "=" * 60)
    print("【机器学习示例】垃圾邮件分类")
    print("=" * 60)

    from sklearn.feature_extraction.text import CountVectorizer
    from sklearn.naive_bayes import MultinomialNB

    # 步骤1：准备训练数据
    # 类比：给孩子看100张斑马和马的图片
    training_emails = [
        "中奖通知：您已获得100万大奖",
        "免费领取iPhone，限时优惠",
        "恭喜中奖，点击领取",
        "限时免费，不容错过",
        "明天开会讨论项目进度",
        "请查收附件中的报告",
        "会议纪要已发送",
        "项目进度更新",
    ]

    # 标签：0=正常邮件，1=垃圾邮件
    labels = [1, 1, 1, 1, 0, 0, 0, 0]

    print("\n【步骤1】准备训练数据")
    print(f"训练邮件数量: {len(training_emails)}")
    print(f"垃圾邮件: 4封，正常邮件: 4封")

    # 步骤2：特征提取（将文本转为数字）
    # 类比：把图片的像素值提取出来
    vectorizer = CountVectorizer()
    X = vectorizer.fit_transform(training_emails)

    print("\n【步骤2】特征提取（文本→数字）")
    print("词汇表:", vectorizer.get_feature_names_out())
    print("\n文本数字化（前4封邮件）:")
    print(X.toarray()[:4])

    # 步骤3：训练模型
    # 类比：孩子通过看图片，自己总结出斑马和马的区别
    model = MultinomialNB()
    model.fit(X, labels)

    print("\n【步骤3】训练模型")
    print("模型已自动学习规律，无需人工编写规则！")

    # 步骤4：预测新邮件
    new_emails = [
        "恭喜您中奖了！",
        "请查看会议纪要",
        "免费领取礼品",
    ]
    new_X = vectorizer.transform(new_emails)
    predictions = model.predict(new_X)

    print("\n【步骤4】预测新邮件")
    for email, pred in zip(new_emails, predictions):
        result = "垃圾邮件" if pred == 1 else "正常邮件"
        print(f"邮件: {email:<30} → {result}")

    print("\n【优势】")
    print("1. 自动学习特征，无需人工编写规则")
    print("2. 可以识别变种（如'中奖'的多种表达）")
    print("3. 数据越多，效果越好")


# ============================================================================
# 第二部分：对比总结
# ============================================================================

def compare_traditional_vs_ml():
    """
    【对比总结】传统编程 vs 机器学习
    """

    print("\n" + "=" * 60)
    print("【对比总结】传统编程 vs 机器学习")
    print("=" * 60)

    comparison = """
    ┌─────────────────┬──────────────────┬──────────────────┐
    │     方面        │    传统编程       │    机器学习       │
    ├─────────────────┼──────────────────┼──────────────────┤
    │ 规则来源        │ 人工编写         │ 从数据自动学习   │
    │ 适用场景        │ 规则明确         │ 规则复杂/模糊    │
    │ 数据需求        │ 少量数据         │ 大量数据         │
    │ 可解释性        │ 高（容易理解）   │ 低（黑盒）       │
    │ 维护成本        │ 高（需不断更新） │ 低（自动适应）   │
    │ Java类比        │ if-else规则      │ Apache MLlib     │
    │ Python实现      │ if-else规则      │ scikit-learn     │
    └─────────────────┴──────────────────┴──────────────────┘
    """
    print(comparison)

    print("\n【通俗类比】")
    print("""
    传统编程：
    - 教孩子认动物：告诉规则"有斑点、长脖子的是斑马"
    - 孩子按规则判断

    机器学习：
    - 教孩子认动物：给孩子看100张斑马和马的图片
    - 孩子自己找规律（"哦，斑马有黑白条纹"）
    - 遇到新动物，孩子根据规律判断
    """)


# ============================================================================
# 第三部分：机器学习的三大类型
# ============================================================================

def ml_three_types():
    """
    【ML三大类型】监督学习、无监督学习、强化学习

    用通俗例子解释每种类型
    """

    print("\n" + "=" * 60)
    print("【机器学习的三大类型】")
    print("=" * 60)

    # 1. 监督学习
    print("\n1️⃣ 监督学习（Supervised Learning）")
    print("-" * 40)
    print("""
    【定义】用有标签的数据训练模型

    【类比】老师教学生
    - 老师给题目 + 标准答案
    - 学生做题后对照答案学习
    - 学会后，能做新题

    【应用场景】
    - 分类：垃圾邮件分类（邮件 → 垃圾/正常）
    - 回归：房价预测（房屋特征 → 价格）
    - 图像识别：猫狗分类（图像 → 猫/狗）

    【代码示例】
    from sklearn.linear_model import LinearRegression
    model = LinearRegression()
    model.fit(X_train, y_train)  # X_train=题目, y_train=答案
    prediction = model.predict(X_new)  # 做新题
    """)

    # 2. 无监督学习
    print("\n2️⃣ 无监督学习（Unsupervised Learning）")
    print("-" * 40)
    print("""
    【定义】用无标签的数据发现隐藏结构

    【类比】孩子自由玩积木
    - 没有说明书
    - 孩子自己发现：红色的放一起，方形的放一起
    - 自动分类

    【应用场景】
    - 聚类：客户分群（根据购买行为分组）
    - 降维：数据压缩（保留主要信息）
    - 异常检测：信用卡欺诈（发现异常模式）

    【代码示例】
    from sklearn.cluster import KMeans
    model = KMeans(n_clusters=3)
    model.fit(X)  # 没有标签，自动发现3个组
    prediction = model.predict(X_new)
    """)

    # 3. 强化学习
    print("\n3️⃣ 强化学习（Reinforcement Learning）")
    print("-" * 40)
    print("""
    【定义】通过奖励和惩罚学习最优策略

    【类比】训练宠物
    - 做对了：给奖励（零食）
    - 做错了：给惩罚（不奖励）
    - 宠物学会：做某事能得到奖励

    【应用场景】
    - 游戏AI：AlphaGo（通过自我对弈学习）
    - 机器人：走路、抓取（通过试错学习）
    - 自动驾驶：开车（通过经验学习）

    【代码示例】（简化版）
    for episode in range(1000):
        action = agent.choose_action(state)
        next_state, reward, done = env.step(action)
        agent.learn(state, action, reward, next_state)  # 从奖励中学习
    """)


# ============================================================================
# 第四部分：ML解决什么问题？
# ============================================================================

def when_to_use_ml():
    """
    【ML适用场景】什么时候应该用机器学习？

    帮助判断：传统编程够用 vs 需要机器学习
    """

    print("\n" + "=" * 60)
    print("【ML适用场景】什么时候用机器学习？")
    print("=" * 60)

    scenarios = """
    ✅ 适合用ML的场景：

    1. 规则复杂/难以明确
       例：人脸识别（很难用if-else描述"人脸"的特征）
       用ML：给模型看1000张人脸，自己学习

    2. 数据量大
       例：推荐系统（淘宝有亿级用户数据）
       用ML：自动发现用户喜好模式

    3. 需要适应变化
       例：垃圾邮件（垃圾邮件不断变种）
       用ML：定期用新数据重训模型

    4. 需要处理非结构化数据
       例：图像、语音、文本
       用ML：CNN处理图像，Transformer处理文本


    ❌ 不适合用ML的场景（用传统编程更好）：

    1. 规则明确
       例：计算器、排序算法
       用传统编程：if-else、for循环

    2. 数据量小
       例：只有10条数据，无法训练模型
       用传统编程：人工编写规则

    3. 需要完全可解释
       例：金融风控（需要解释为什么拒绝贷款）
       用传统编程：规则明确，可解释

    4. 实时性要求极高
       例：高频交易（微秒级）
       用传统编程：更快速
    """
    print(scenarios)

    print("\n【决策树】")
    print("""
    开始
      │
      ├─ 规则明确吗？
      │   ├─ 是 → 传统编程
      │   └─ 否 → 继续
      │
      ├─ 有大量数据吗？
      │   ├─ 是 → 继续判断
      │   └─ 否 → 传统编程
      │
      ├─ 需要适应变化吗？
      │   ├─ 是 → 机器学习
      │   └─ 否 → 传统编程
    """)


# ============================================================================
# 第五部分：Java vs Python ML代码对比
# ============================================================================

def java_vs_python_ml():
    """
    【Java vs Python】ML开发对比

    帮助Java开发者理解两种语言的ML代码差异
    """

    print("\n" + "=" * 60)
    print("【Java vs Python】ML代码对比")
    print("=" * 60)

    print("\n📌 同样的任务：训练一个分类器")
    print("\n🔵 Java代码（使用Apache MLlib）：")
    print("""
    import org.apache.spark.ml.classification.LogisticRegression;
    import org.apache.spark.ml.feature.VectorAssembler;
    import org.apache.spark.sql.Dataset;
    import org.apache.spark.sql.Row;

    // 1. 创建特征组装器
    VectorAssembler assembler = new VectorAssembler()
        .setInputCols(new String[]{"feature1", "feature2"})
        .setOutputCol("features");

    // 2. 创建逻辑回归模型
    LogisticRegression lr = new LogisticRegression()
        .setMaxIter(10)
        .setRegParam(0.01);

    // 3. 训练模型
    LogisticRegressionModel model = lr.fit(trainingData);

    // 4. 预测
    Dataset<Row> predictions = model.transform(testData);
    predictions.select("features", "label", "prediction").show();
    """)

    print("\n🟢 Python代码（使用scikit-learn）：")
    print("""
    from sklearn.linear_model import LogisticRegression
    from sklearn.preprocessing import StandardScaler

    # 1. 数据预处理（如果需要）
    scaler = StandardScaler()
    X_train_scaled = scaler.fit_transform(X_train)

    # 2. 创建并训练模型（一行代码）
    model = LogisticRegression(max_iter=10, C=0.01)
    model.fit(X_train_scaled, y_train)

    # 3. 预测
    predictions = model.predict(X_test)
    print(predictions)
    """)

    print("\n【对比总结】")
    print("""
    代码行数：    Java（15行） vs Python（5行）
    类型系统：    Java（静态）  vs Python（动态）
    语法简洁性：  Java（冗长） vs Python（简洁）
    学习曲线：    Java（陡峭） vs Python（平缓）
    生态丰富度：  Java（较少） vs Python（丰富）

    结论：
    - 学习ML概念：用Python（更简单）
    - 生产部署：看具体场景（Java/Python都可以）
    """)


# ============================================================================
# 主函数：运行所有示例
# ============================================================================

def main():
    """
    主函数：依次运行所有示例
    """
    print("\n" + "🚀" * 30)
    print("机器学习入门示例 - 为Java开发者设计")
    print("🚀" * 30)

    # 示例1：传统编程
    traditional_programming_example()

    # 示例2：机器学习
    machine_learning_example()

    # 示例3：对比总结
    compare_traditional_vs_ml()

    # 示例4：ML三大类型
    ml_three_types()

    # 示例5：ML适用场景
    when_to_use_ml()

    # 示例6：Java vs Python对比
    java_vs_python_ml()

    print("\n" + "=" * 60)
    print("✅ 示例运行完成！")
    print("=" * 60)
    print("\n【下一步学习】")
    print("1. 运行此代码，观察输出")
    print("2. 修改测试邮件，看预测结果")
    print("3. 阅读 02-supervised-learning.py 了解监督学习")
    print("4. 思考：你工作中哪些场景可以用ML？")


if __name__ == "__main__":
    main()
