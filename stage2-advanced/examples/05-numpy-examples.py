"""
NumPy数值计算示例
面向有Java经验的开发者，展示NumPy在数值计算中的强大功能

需要安装numpy：
pip install numpy
"""

import numpy as np
from typing import List, Tuple


# ============================================================
# 1. 数组创建与属性
# ============================================================

def demo_array_creation():
    """演示创建NumPy数组的多种方式"""
    print("=" * 50)
    print("1. 数组创建与属性")
    print("=" * 50)

    # 从列表创建一维数组
    arr1d = np.array([1, 2, 3, 4, 5])
    print("一维数组:")
    print(arr1d)
    
    # 从列表创建二维数组
    arr2d = np.array([[1, 2, 3], [4, 5, 6]])
    print("\n二维数组:")
    print(arr2d)
    
    # 从列表创建三维数组
    arr3d = np.array([[[1, 2], [3, 4]], [[5, 6], [7, 8]]])
    print("\n三维数组:")
    print(arr3d)
    
    # 使用内置函数创建数组
    print("\n使用内置函数创建数组:")
    
    # 全0数组
    zeros = np.zeros((2, 3))
    print("\n全0数组:")
    print(zeros)
    
    # 全1数组
    ones = np.ones((3, 2))
    print("\n全1数组:")
    print(ones)
    
    # 单位矩阵
    eye = np.eye(3)
    print("\n3x3单位矩阵:")
    print(eye)
    
    # 等差数列
    arange = np.arange(0, 10, 2)
    print("\n等差数列(0-10，步长2):")
    print(arange)
    
    # 等间隔数组
    linspace = np.linspace(0, 1, 5)
    print("\n等间隔数组(0-1，5个元素):")
    print(linspace)
    
    # 随机数组
    random = np.random.rand(2, 3)
    print("\n随机数组(0-1之间):")
    print(random)
    
    # 数组属性
    print("\n数组属性:")
    print(f"形状(shape): {arr2d.shape}")
    print(f"维度(ndim): {arr2d.ndim}")
    print(f"大小(size): {arr2d.size}")
    print(f"数据类型(dtype): {arr2d.dtype}")
    print(f"字节大小(itemsize): {arr2d.itemsize} bytes")
    print(f"总字节大小(nbytes): {arr2d.nbytes} bytes")
    
    return arr1d, arr2d, arr3d


# ============================================================
# 2. 数组索引与切片
# ============================================================

def demo_indexing_slicing(arr1d: np.ndarray, arr2d: np.ndarray):
    """演示数组索引与切片"""
    print("\n" + "=" * 50)
    print("2. 数组索引与切片")
    print("=" * 50)
    
    # 一维数组索引与切片
    print("\n一维数组操作:")
    print(f"原始数组: {arr1d}")
    print(f"索引第0个元素: {arr1d[0]}")
    print(f"索引最后一个元素: {arr1d[-1]}")
    print(f"切片1-3（不包含3）: {arr1d[1:3]}")
    print(f"切片前3个元素: {arr1d[:3]}")
    print(f"切片后2个元素: {arr1d[-2:]}")
    print(f"步长为2的切片: {arr1d[::2]}")
    
    # 二维数组索引与切片
    print("\n二维数组操作:")
    print(f"原始数组:\n{arr2d}")
    print(f"索引第一行: {arr2d[0]}")
    print(f"索引第一行第二列: {arr2d[0, 1]}")
    print(f"索引第一列: {arr2d[:, 0]}")
    print(f"切片前两行前两列:\n{arr2d[:2, :2]}")
    print(f"切片所有行，步长为2的列:\n{arr2d[:, ::2]}")
    
    # 高级索引
    print("\n高级索引:")
    print(f"条件索引（大于3的元素）: {arr2d[arr2d > 3]}")
    
    # 整数数组索引
    row_indices = np.array([0, 1])
    col_indices = np.array([1, 2])
    print(f"整数数组索引: {arr2d[row_indices, col_indices]}")


# ============================================================
# 3. 数组运算
# ============================================================

def demo_array_operations(arr1d: np.ndarray, arr2d: np.ndarray):
    """演示数组运算"""
    print("\n" + "=" * 50)
    print("3. 数组运算")
    print("=" * 50)
    
    # 元素级运算
    print("\n元素级运算:")
    a = np.array([1, 2, 3])
    b = np.array([4, 5, 6])
    print(f"a = {a}")
    print(f"b = {b}")
    print(f"a + b = {a + b}")
    print(f"a - b = {a - b}")
    print(f"a * b = {a * b}")
    print(f"a / b = {a / b}")
    print(f"a ** 2 = {a ** 2}")
    
    # 与标量的运算
    print("\n与标量的运算:")
    print(f"a + 10 = {a + 10}")
    print(f"b * 2 = {b * 2}")
    print(f"a / 2 = {a / 2}")
    
    # 比较运算
    print("\n比较运算:")
    print(f"a > 2 = {a > 2}")
    print(f"a == b = {a == b}")
    
    # 数学函数
    print("\n数学函数:")
    print(f"sin(a) = {np.sin(a)}")
    print(f"cos(a) = {np.cos(a)}")
    print(f"exp(a) = {np.exp(a)}")
    print(f"log(b) = {np.log(b)}")
    print(f"sqrt(a) = {np.sqrt(a)}")
    
    # 统计函数
    print("\n统计函数:")
    print(f"数组: {arr2d}")
    print(f"求和: {np.sum(arr2d)}")
    print(f"按行求和: {np.sum(arr2d, axis=0)}")
    print(f"按列求和: {np.sum(arr2d, axis=1)}")
    print(f"平均值: {np.mean(arr2d)}")
    print(f"最大值: {np.max(arr2d)}")
    print(f"最小值: {np.min(arr2d)}")
    print(f"标准差: {np.std(arr2d)}")
    print(f"方差: {np.var(arr2d)}")
    print(f"最大值索引: {np.argmax(arr2d)}")
    print(f"最小值索引: {np.argmin(arr2d)}")


# ============================================================
# 4. 广播机制
# ============================================================

def demo_broadcasting():
    """演示NumPy的广播机制"""
    print("\n" + "=" * 50)
    print("4. 广播机制")
    print("=" * 50)
    
    print("广播是NumPy中用于不同形状数组之间运算的机制")
    
    # 示例1: 标量与数组的广播
    a = np.array([1, 2, 3])
    b = 2
    print(f"\n示例1: 标量与数组\n{a} + {b} = {a + b}")
    
    # 示例2: 一维数组与二维数组的广播
    a = np.array([[1, 2, 3], [4, 5, 6]])
    b = np.array([10, 20, 30])
    print(f"\n示例2: 一维数组与二维数组")
    print(f"a:\n{a}")
    print(f"b: {b}")
    print(f"a + b:\n{a + b}")
    
    # 示例3: 不同形状数组的广播
    a = np.array([[1], [2], [3]])
    b = np.array([4, 5, 6])
    print(f"\n示例3: 不同形状数组")
    print(f"a:\n{a}")
    print(f"b: {b}")
    print(f"a + b:\n{a + b}")
    
    # 示例4: 无法广播的情况
    try:
        a = np.array([1, 2, 3])
        b = np.array([1, 2])
        print(f"\n示例4: 无法广播的情况")
        print(f"a: {a}")
        print(f"b: {b}")
        print(f"a + b: {a + b}")
    except ValueError as e:
        print(f"错误: {e}")


# ============================================================
# 5. 线性代数
# ============================================================

def demo_linear_algebra():
    """演示线性代数操作"""
    print("\n" + "=" * 50)
    print("5. 线性代数")
    print("=" * 50)
    
    # 创建矩阵
    A = np.array([[1, 2], [3, 4]])
    B = np.array([[5, 6], [7, 8]])
    print(f"矩阵A:\n{A}")
    print(f"矩阵B:\n{B}")
    
    # 矩阵乘法
    print(f"\n矩阵乘法 (A @ B):\n{A @ B}")
    print(f"矩阵乘法 (np.dot(A, B)):\n{np.dot(A, B)}")
    
    # 矩阵转置
    print(f"\n矩阵A的转置:\n{A.T}")
    
    # 矩阵求逆
    try:
        A_inv = np.linalg.inv(A)
        print(f"\n矩阵A的逆:\n{A_inv}")
        print(f"A @ A_inv (单位矩阵):\n{A @ A_inv}")
    except np.linalg.LinAlgError as e:
        print(f"\n错误: {e}")
    
    # 行列式
    det_A = np.linalg.det(A)
    print(f"\n矩阵A的行列式: {det_A}")
    
    # 特征值与特征向量
    eigenvalues, eigenvectors = np.linalg.eig(A)
    print(f"\n矩阵A的特征值: {eigenvalues}")
    print(f"矩阵A的特征向量:\n{eigenvectors}")
    
    # 解线性方程组 Ax = b
    A = np.array([[2, 3], [1, -2]])
    b = np.array([8, -1])
    x = np.linalg.solve(A, b)
    print(f"\n解线性方程组 Ax = b")
    print(f"A:\n{A}")
    print(f"b: {b}")
    print(f"x: {x}")
    print(f"验证 A @ x = {A @ x}")


# ============================================================
# 6. 随机数生成
# ============================================================

def demo_random_numbers():
    """演示随机数生成"""
    print("\n" + "=" * 50)
    print("6. 随机数生成")
    print("=" * 50)
    
    # 设置随机种子（确保结果可复现）
    np.random.seed(42)
    
    # 生成0-1之间的随机数
    print(f"\n0-1之间的随机数 (2x3):\n{np.random.rand(2, 3)}")
    
    # 生成正态分布的随机数
    print(f"\n正态分布随机数 (均值0，标准差1):\n{np.random.randn(2, 3)}")
    
    # 生成指定范围内的随机整数
    print(f"\n1-10之间的随机整数 (3x2):\n{np.random.randint(1, 10, size=(3, 2))}")
    
    # 从数组中随机选择元素
    arr = np.array([1, 2, 3, 4, 5])
    print(f"\n从{arr}中随机选择3个元素: {np.random.choice(arr, size=3)}")
    
    # 随机打乱数组
    arr = np.array([1, 2, 3, 4, 5])
    np.random.shuffle(arr)
    print(f"\n随机打乱后的数组: {arr}")
    
    # 生成二项分布随机数
    print(f"\n二项分布随机数 (n=10, p=0.5, size=5):\n{np.random.binomial(n=10, p=0.5, size=5)}")
    
    # 生成均匀分布随机数
    print(f"\n均匀分布随机数 (low=0, high=10, size=5):\n{np.random.uniform(low=0, high=10, size=5)}")


# ============================================================
# 7. 文件I/O操作
# ============================================================

def demo_file_io():
    """演示NumPy文件I/O操作"""
    print("\n" + "=" * 50)
    print("7. 文件I/O操作")
    print("=" * 50)
    
    # 创建测试数据
    data = np.array([[1, 2, 3], [4, 5, 6], [7, 8, 9]])
    
    # 保存为.npy文件（NumPy二进制格式）
    npy_file = 'temp_numpy_data.npy'
    np.save(npy_file, data)
    print(f"\n数据已保存到{npy_file}")
    
    # 从.npy文件加载数据
    loaded_data = np.load(npy_file)
    print(f"从{npy_file}加载的数据:\n{loaded_data}")
    
    # 保存为文本文件
    txt_file = 'temp_numpy_text.txt'
    np.savetxt(txt_file, data, fmt='%d', delimiter=',', header='A,B,C')
    print(f"\n数据已保存到{txt_file}")
    
    # 从文本文件加载数据
    loaded_txt_data = np.loadtxt(txt_file, delimiter=',', skiprows=1)
    print(f"从{txt_file}加载的数据:\n{loaded_txt_data}")
    
    # 清理临时文件
    import os
    os.remove(npy_file)
    os.remove(txt_file)
    print(f"\n临时文件已清理")


# ============================================================
# 8. 高级功能
# ============================================================

def demo_advanced_features():
    """演示NumPy的高级功能"""
    print("\n" + "=" * 50)
    print("8. 高级功能")
    print("=" * 50)
    
    # 重塑数组
    arr = np.array([1, 2, 3, 4, 5, 6])
    reshaped = arr.reshape(2, 3)
    print(f"\n数组重塑:")
    print(f"原始数组: {arr}")
    print(f"重塑为2x3:\n{reshaped}")
    
    # 扁平化数组
    flattened = reshaped.flatten()
    print(f"\n数组扁平化: {flattened}")
    
    # 堆叠数组
    a = np.array([[1, 2], [3, 4]])
    b = np.array([[5, 6], [7, 8]])
    print(f"\n数组堆叠:")
    print(f"垂直堆叠:\n{np.vstack((a, b))}")
    print(f"水平堆叠:\n{np.hstack((a, b))}")
    
    # 分割数组
    arr = np.array([[1, 2, 3, 4], [5, 6, 7, 8], [9, 10, 11, 12]])
    print(f"\n数组分割:")
    print(f"原始数组:\n{arr}")
    print(f"垂直分割为3份:\n{np.vsplit(arr, 3)}")
    print(f"水平分割为2份:\n{np.hsplit(arr, 2)}")
    
    # 排序
    arr = np.array([3, 1, 4, 1, 5, 9, 2, 6])
    sorted_arr = np.sort(arr)
    print(f"\n数组排序:")
    print(f"原始数组: {arr}")
    print(f"排序后: {sorted_arr}")
    
    # 搜索
    arr = np.array([1, 2, 3, 4, 5])
    index = np.where(arr > 3)
    print(f"\n数组搜索:")
    print(f"原始数组: {arr}")
    print(f"大于3的元素索引: {index}")
    print(f"大于3的元素: {arr[index]}")


# ============================================================
# 主函数
# ============================================================

def main():
    """运行所有示例"""
    print("NumPy数值计算示例")
    print("面向Java开发者的Python数据科学学习")
    print()
    
    # 运行所有示例
    arr1d, arr2d, arr3d = demo_array_creation()
    demo_indexing_slicing(arr1d, arr2d)
    demo_array_operations(arr1d, arr2d)
    demo_broadcasting()
    demo_linear_algebra()
    demo_random_numbers()
    demo_file_io()
    demo_advanced_features()
    
    print("\n" + "=" * 50)
    print("所有示例运行完成！")
    print("=" * 50)
    
    # 总结
    print("\nNumPy vs Java数组操作对比:")
    print("1. NumPy提供更简洁的语法和更强大的功能")
    print("2. NumPy的向量化操作比Java循环更高效")
    print("3. NumPy内置了丰富的数学和统计函数")
    print("4. NumPy的广播机制简化了不同形状数组的运算")
    print("5. NumPy适合大规模数值计算和数据分析任务")


if __name__ == '__main__':
    main()