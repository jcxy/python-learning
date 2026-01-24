"""
Pandas数据处理示例
面向有Java经验的开发者，展示Pandas在数据处理中的强大功能

需要安装pandas和numpy：
pip install pandas numpy
"""

import pandas as pd
import numpy as np
from typing import List, Dict, Any


# ============================================================
# 1. 创建DataFrame
# ============================================================

def demo_create_dataframe():
    """演示创建DataFrame的多种方式"""
    print("=" * 50)
    print("创建DataFrame")
    print("=" * 50)

    # 从字典创建
    data = {
        'name': ['Alice', 'Bob', 'Charlie', 'David'],
        'age': [25, 30, 35, 28],
        'city': ['Beijing', 'Shanghai', 'Guangzhou', 'Shenzhen'],
        'salary': [8000, 12000, 15000, 10000]
    }
    df = pd.DataFrame(data)
    print("从字典创建:")
    print(df)

    # 从列表创建
    data_list = [
        ['Alice', 25, 'Beijing', 8000],
        ['Bob', 30, 'Shanghai', 12000],
        ['Charlie', 35, 'Guangzhou', 15000]
    ]
    df2 = pd.DataFrame(data_list, columns=['name', 'age', 'city', 'salary'])
    print("\n从列表创建:")
    print(df2)

    # 从numpy数组创建
    arr = np.random.rand(3, 4)
    df3 = pd.DataFrame(arr, columns=['A', 'B', 'C', 'D'])
    print("\n从numpy数组创建:")
    print(df3)

    return df


# ============================================================
# 2. 数据查看和基本操作
# ============================================================

def demo_basic_operations(df: pd.DataFrame):
    """演示基本操作"""
    print("\n" + "=" * 50)
    print("基本操作")
    print("=" * 50)

    # 查看数据
    print("\n前3行:")
    print(df.head(3))

    print("\n后2行:")
    print(df.tail(2))

    print("\n数据形状:")
    print(f"行数: {len(df)}, 列数: {len(df.columns)}")

    print("\n列名:")
    print(df.columns.tolist())

    print("\n数据类型:")
    print(df.dtypes)

    print("\n数据描述:")
    print(df.describe())

    print("\n数据信息:")
    print(df.info())


# ============================================================
# 3. 数据选择和过滤
# ============================================================

def demo_data_selection(df: pd.DataFrame):
    """演示数据选择"""
    print("\n" + "=" * 50)
    print("数据选择")
    print("=" * 50)

    # 选择单列
    print("\n选择name列:")
    print(df['name'])

    # 选择多列
    print("\n选择name和age列:")
    print(df[['name', 'age']])

    # 使用loc按标签选择
    print("\n使用loc选择前2行:")
    print(df.loc[0:1, ['name', 'age']])

    # 使用iloc按位置选择
    print("\n使用iloc选择前2行:")
    print(df.iloc[0:2, 0:2])

    # 条件过滤
    print("\n年龄>30的行:")
    print(df[df['age'] > 30])

    print("\n工资>=10000的姓名:")
    print(df.loc[df['salary'] >= 10000, 'name'])

    # 多条件过滤
    print("\n年龄>25且工资>9000:")
    print(df[(df['age'] > 25) & (df['salary'] > 9000)])


# ============================================================
# 4. 数据排序和分组
# ============================================================

def demo_sort_and_group(df: pd.DataFrame):
    """演示排序和分组"""
    print("\n" + "=" * 50)
    print("排序和分组")
    print("=" * 50)

    # 排序
    print("\n按年龄降序排序:")
    print(df.sort_values('age', ascending=False))

    print("\n按工资升序排序:")
    print(df.sort_values('salary'))

    # 分组
    # 先创建一些分组数据
    df_group = df.copy()
    df_group['department'] = ['IT', 'HR', 'IT', 'Finance']

    print("\n按部门分组统计:")
    grouped = df_group.groupby('department')
    print(grouped['salary'].mean())

    print("\n按部门分组，计算每个组的统计信息:")
    print(grouped.agg({
        'age': 'mean',
        'salary': ['mean', 'max', 'min']
    }))


# ============================================================
# 5. 数据清洗
# ============================================================

def demo_data_cleaning():
    """演示数据清洗"""
    print("\n" + "=" * 50)
    print("数据清洗")
    print("=" * 50)

    # 创建包含缺失值的数据
    data = {
        'name': ['Alice', 'Bob', None, 'David', 'Eve'],
        'age': [25, 30, None, 28, 35],
        'salary': [8000, None, 15000, 10000, None],
        'city': ['Beijing', 'Shanghai', 'Guangzhou', None, 'Shenzhen']
    }
    df = pd.DataFrame(data)

    print("原始数据（包含缺失值）:")
    print(df)

    # 检测缺失值
    print("\n缺失值统计:")
    print(df.isnull().sum())

    # 删除包含缺失值的行
    print("\n删除包含缺失值的行:")
    print(df.dropna())

    # 填充缺失值
    print("\n用均值填充age缺失值:")
    df_filled = df.copy()
    df_filled['age'].fillna(df_filled['age'].mean(), inplace=True)
    print(df_filled)

    # 去重
    df_dup = pd.DataFrame({
        'name': ['Alice', 'Bob', 'Alice', 'David'],
        'age': [25, 30, 25, 28]
    })
    print("\n原始数据（包含重复）:")
    print(df_dup)
    print("\n去重后:")
    print(df_dup.drop_duplicates())


# ============================================================
# 6. 数据转换
# ============================================================

def demo_data_transformation(df: pd.DataFrame):
    """演示数据转换"""
    print("\n" + "=" * 50)
    print("数据转换")
    print("=" * 50)

    # 添加新列
    df['annual_salary'] = df['salary'] * 12
    df['age_group'] = pd.cut(df['age'], bins=[0, 30, 40, 100],
                              labels=['Young', 'Middle', 'Senior'])
    print("添加新列后:")
    print(df)

    # 应用函数
    print("\n姓名首字母大写:")
    df['name_upper'] = df['name'].str.upper()
    print(df[['name', 'name_upper']])

    # 数值运算
    print("\n工资标准化（z-score）:")
    df['salary_zscore'] = (df['salary'] - df['salary'].mean()) / df['salary'].std()
    print(df[['name', 'salary', 'salary_zscore']])


# ============================================================
# 7. 数据合并
# ============================================================

def demo_data_merge():
    """演示数据合并"""
    print("\n" + "=" * 50)
    print("数据合并")
    print("=" * 50)

    # 创建两个DataFrame
    df1 = pd.DataFrame({
        'id': [1, 2, 3],
        'name': ['Alice', 'Bob', 'Charlie']
    })

    df2 = pd.DataFrame({
        'id': [1, 2, 4],
        'salary': [8000, 12000, 15000]
    })

    print("DataFrame 1:")
    print(df1)

    print("\nDataFrame 2:")
    print(df2)

    # 内连接
    print("\n内连接 (inner join):")
    print(pd.merge(df1, df2, on='id', how='inner'))

    # 左连接
    print("\n左连接 (left join):")
    print(pd.merge(df1, df2, on='id', how='left'))

    # 外连接
    print("\n外连接 (outer join):")
    print(pd.merge(df1, df2, on='id', how='outer'))

    # 拼接
    print("\n垂直拼接 (concat):")
    df3 = pd.DataFrame({
        'id': [4, 5],
        'name': ['David', 'Eve']
    })
    print(pd.concat([df1, df3], ignore_index=True))


# ============================================================
# 8. 时间序列处理
# ============================================================

def demo_time_series():
    """演示时间序列处理"""
    print("\n" + "=" * 50)
    print("时间序列处理")
    print("=" * 50)

    # 创建时间序列
    dates = pd.date_range('2024-01-01', periods=6, freq='D')
    df_ts = pd.DataFrame({
        'date': dates,
        'sales': [100, 120, 110, 130, 125, 140]
    })

    print("时间序列数据:")
    print(df_ts)

    # 设置日期为索引
    df_ts.set_index('date', inplace=True)
    print("\n设置日期索引后:")
    print(df_ts)

    # 重采样
    print("\n按2天重采样求和:")
    print(df_ts.resample('2D').sum())

    # 滚动窗口
    print("\n3天滚动平均:")
    print(df_ts.rolling(window=3).mean())


# ============================================================
# 9. 数据读写
# ============================================================

def demo_io_operations(df: pd.DataFrame):
    """演示数据读写"""
    print("\n" + "=" * 50)
    print("数据读写")
    print("=" * 50)

    # 写入CSV
    csv_file = 'temp_data.csv'
    df.to_csv(csv_file, index=False, encoding='utf-8')
    print(f"数据已写入{csv_file}")

    # 读取CSV
    df_read = pd.read_csv(csv_file)
    print("\n从CSV读取的数据:")
    print(df_read)

    # 写入JSON
    json_file = 'temp_data.json'
    df.to_json(json_file, orient='records', force_ascii=False)
    print(f"\n数据已写入{json_file}")

    # 读取JSON
    df_json = pd.read_json(json_file)
    print("\n从JSON读取的数据:")
    print(df_json)

    # 清理
    import os
    os.remove(csv_file)
    os.remove(json_file)
    print("\n临时文件已清理")


# ============================================================
# 10. 数据透视表
# ============================================================

def demo_pivot_table():
    """演示数据透视表"""
    print("\n" + "=" * 50)
    print("数据透视表")
    print("=" * 50)

    # 创建示例数据
    data = {
        'date': ['2024-01-01', '2024-01-01', '2024-01-02', '2024-01-02',
                 '2024-01-03', '2024-01-03'],
        'product': ['A', 'B', 'A', 'B', 'A', 'B'],
        'region': ['North', 'North', 'South', 'South', 'North', 'South'],
        'sales': [100, 150, 120, 130, 110, 140]
    }
    df = pd.DataFrame(data)

    print("原始数据:")
    print(df)

    # 创建透视表
    pivot1 = pd.pivot_table(df, values='sales',
                            index='product',
                            columns='region',
                            aggfunc='sum')
    print("\n透视表（产品x地区）:")
    print(pivot1)

    # 多维度透视表
    pivot2 = pd.pivot_table(df, values='sales',
                            index=['product', 'region'],
                            columns='date',
                            aggfunc='sum',
                            fill_value=0)
    print("\n多维度透视表:")
    print(pivot2)


# ============================================================
# 主函数
# ============================================================

def main():
    """运行所有示例"""
    df = demo_create_dataframe()
    demo_basic_operations(df)
    demo_data_selection(df)
    demo_sort_and_group(df)
    demo_data_cleaning()
    demo_data_transformation(df)
    demo_data_merge()
    demo_time_series()
    demo_io_operations(df)
    demo_pivot_table()

    print("\n" + "=" * 50)
    print("所有示例运行完成！")
    print("=" * 50)


if __name__ == '__main__':
    main()