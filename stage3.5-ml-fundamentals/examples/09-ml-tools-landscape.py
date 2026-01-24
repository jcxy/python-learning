"""
示例09：ML工具生态 - scikit-learn、PyTorch、Hugging Face
===========================================================

核心概念：
1. scikit-learn：传统ML
2. PyTorch vs TensorFlow：深度学习框架
3. Hugging Face：预训练模型
4. 工具选择建议

运行方式：
    python 09-ml-tools-landscape.py
"""

def sklearn_intro():
    """scikit-learn介绍"""
    print("=" * 60)
    print("【scikit-learn】传统ML首选工具")
    print("=" * 60)

    print("""
    【是什么】
    Python的机器学习库，提供简单高效的数据挖掘和数据分析工具

    【适用场景】
    - 传统ML算法（分类、回归、聚类）
    - 小规模数据（<10GB）
    - 快速原型开发

    【主要功能】
    - 分类：SVM、随机森林、逻辑回归
    - 回归：线性回归、岭回归
    - 聚类：K-means、DBSCAN
    - 降维：PCA、t-SNE
    - 模型选择：交叉验证、网格搜索

    【代码示例】
    from sklearn.ensemble import RandomForestClassifier
    model = RandomForestClassifier()
    model.fit(X_train, y_train)
    predictions = model.predict(X_test)

    【优点】
    - API简单统一
    - 文档完善
    - 性能优秀

    【难度】⭐⭐
    """)


def pytorch_vs_tensorflow():
    """PyTorch vs TensorFlow"""
    print("\n" + "=" * 60)
    print("【PyTorch vs TensorFlow】深度学习框架双雄")
    print("=" * 60)

    comparison = """
    ┌─────────────┬──────────────────┬──────────────────┐
    │     特性     │    PyTorch       │   TensorFlow     │
    ├─────────────┼──────────────────┼──────────────────┤
    │ 开发者       │ Facebook         │ Google           │
    │ 发布时间     │ 2016             │ 2015             │
    │ 计算图       │ 动态图           │ 静态图（2.x后动态）│
    │ 调试         │ 容易（Pythonic）  │ 较难            │
    │ 学术研究     │ 首选             │ 较少            │
    │ 工业部署     │ 成熟中           │ 更成熟          │
    │ 学习曲线     │ 平缓             │ 陡峭            │
    │ 生态系统     │ Hugging Face     │ TFX、TF Serving  │
    │ 难度         │ ⭐⭐⭐           │ ⭐⭐⭐⭐         │
    └─────────────┴──────────────────┴──────────────────┘

    【选择建议】

    选择PyTorch如果：
    - 学术研究
    - 快速原型开发
    - 喜欢Pythonic的代码

    选择TensorFlow如果：
    - 生产部署
    - 移动端/嵌入式
    - 使用TPU

    【Java对比】
    - DJL（Deep Java Library）：支持PyTorch模型
    - ONNX：跨框架模型交换
    """


def hugging_face():
    """Hugging Face介绍"""
    print("\n" + "=" * 60)
    print("【Hugging Face】预训练模型库")
    print("=" * 60)

    print("""
    【是什么】
    提供海量预训练模型的平台和库

    【核心库】
    - Transformers：NLP、计算机视觉、音频
    - Datasets：数据集
    - Evaluate：评估指标
    - Accelerate：分布式训练

    【使用示例】
    from transformers import pipeline

    # 情感分析
    classifier = pipeline("sentiment-analysis")
    result = classifier("I love Python!")
    # 输出： [{'label': 'POSITIVE', 'score': 0.9998}]

    # 文本生成
    generator = pipeline("text-generation")
    result = generator("The future of AI is")

    # 问答
    qa = pipeline("question-answering")
    result = qa(context="Python is a programming language",
                question="What is Python?")

    【优势】
    - 无需从零训练
    - 一行代码使用强大模型
    - 持续更新最新模型

    【难度】⭐⭐（使用预训练模型）
    """)


def tool_selection_guide():
    """工具选择指南"""
    print("\n" + "=" * 60)
    print("【工具选择指南】")
    print("=" * 60)

    guide = """
    【按学习阶段】

    阶段3.5（当前）：
    - scikit-learn：理解ML概念
    - Hugging Face：体验预训练模型

    阶段4（LLM）：
    - OpenAI API：直接调用
    - LangChain：应用开发

    阶段5（Agent）：
    - LangChain/LangGraph：Agent框架
    - 向量数据库：Chroma、Pinecone

    进阶学习（可选）：
    - PyTorch：深入深度学习
    - Hugging Face Trainer：微调模型

    【按任务类型】

    传统ML任务 → scikit-learn
    - 分类、回归、聚类
    - 小规模数据

    深度学习研究 → PyTorch
    - 自定义模型
    - 学术研究

    工业部署 → TensorFlow
    - 大规模生产
    - 移动端部署

    快速应用 → Hugging Face
    - 使用预训练模型
    - NLP、CV、音频
    """)


def ml_workflow():
    """ML工作流工具"""
    print("\n" + "=" * 60)
    print("【ML工作流工具】")
    print("=" * 60)

    print("""
    【Jupyter Notebook】
    - 交互式开发
    - 逐单元格运行
    - 可视化友好
    - 适合：实验、学习
    - 不适合：生产代码

    【MLflow】
    - 实验跟踪
    - 模型管理
    - 部署工具
    - 适合：团队协作

    【Weights & Biases】
    - 实验监控
    - 超参数优化
    - 可视化
    - 适合：深度学习项目

    【部署工具】
    - FastAPI：模型API化
    - Docker：容器化
    - TensorFlow Serving：TF模型部署
    - TorchServe：PyTorch模型部署
    """)


def main():
    print("\n" + "🛠️" * 30)
    print("ML工具生态示例")
    print("🛠️" * 30)

    sklearn_intro()
    pytorch_vs_tensorflow()
    hugging_face()
    tool_selection_guide()
    ml_workflow()

    print("\n" + "=" * 60)
    print("✅ 阶段3.5所有示例完成！")
    print("=" * 60)
    print("\n【恭喜你完成AI/ML基础学习！】")
    print("\n【下一步】")
    print("1. 复习核心概念（ML、神经网络、注意力机制、NLP）")
    print("2. 完成练习题（exercises/exercises.md）")
    print("3. 准备进入阶段4：LLM应用")
    print("4. 你已经为理解LLM打下了坚实基础！")


if __name__ == "__main__":
    main()
