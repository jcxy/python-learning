# 文本分析工具项目

## 项目目标

开发一个文本分析工具，练习Python的字符串操作、字典、集合等核心数据结构的使用。

## 学习要点

- **字符串方法**: split, strip, replace, find, count等
- **字典操作**: 键值对处理、字典推导式
- **集合操作**: 去重、交集、并集
- **正则表达式**: re模块的基础使用
- **collections模块**: Counter, defaultdict等工具

## 练习任务

### 任务1: 基础文本统计

实现文本统计功能：

```python
text = """
Python is a powerful programming language. It is widely used in web development,
data science, and artificial intelligence. Python's simplicity makes it popular.
"""

# 要求：
# 1. 统计字符总数（含空格，不含换行）
# 2. 统计单词总数
# 3. 统计句子总数（按. ! ?分割）
# 4. 统计段落数（非空行）
# 5. 计算平均单词长度
```

### 任务2: 词频分析

实现词频统计功能：

```python
# 要求：
# 1. 统计每个单词出现的频率（不区分大小写）
# 2. 输出词频最高的前10个单词
# 3. 过滤停用词（the, is, a, an, in, on等）
# 4. 使用collections.Counter简化实现

# 预期输出格式：
# Word Frequency Analysis:
# =====================
# python: 3
# programming: 1
# language: 1
# ...
```

### 任务3: 文本相似度

实现简单的文本相似度分析：

```python
text1 = "Python is a great programming language"
text2 = "Python is an excellent programming language"

# 要求：
# 1. 使用Jaccard相似度：|A ∩ B| / |A ∪ B|
#    A和B分别是两段文本的单词集合
# 2. 计算共同单词数
# 3. 计算不同单词数
```

### 任务4: 关键词提取

实现简单的关键词提取：

```python
text = """
Machine learning is a subset of artificial intelligence. Deep learning is a
type of machine learning that uses neural networks. Neural networks are
inspired by the human brain.
"""

# 要求：
# 1. 提取所有长度>=4的单词
# 2. 过滤停用词
# 3. 计算TF (Term Frequency)
# 4. 提取top 5关键词

# TF计算公式：TF(word) = 该词出现次数 / 文档总词数
```

### 任务5: 文本清理

实现文本清理功能：

```python
dirty_text = """
  Hello!!!   World...  This is a TEST text???
  Python@2024# is$% amazing!!!
"""

# 要求：
# 1. 移除多余空格
# 2. 移除特殊标点符号（保留.,!?）
# 3. 统一大小写
# 4. 移除空行
```

### 任务6: 回文检测

实现文本回文检测：

```python
# 要求：
# 1. 检测单词是否为回文（正读反读相同）
#    例如: madam, racecar, level
# 2. 检测句子是否为回文（忽略空格和标点）
#    例如: "A man, a plan, a canal: Panama"
# 3. 使用字符串切片和str.maketrans实现

def is_palindrome_word(word: str) -> bool:
    """检测单词是否为回文"""
    pass

def is_palindrome_sentence(sentence: str) -> bool:
    """检测句子是否为回文（忽略空格和标点）"""
    pass
```

### 任务7: 文件批量处理

实现文本文件的批量分析：

```python
# 要求：
# 1. 遍历指定目录下的所有.txt文件
# 2. 对每个文件进行词频统计
# 3. 合并所有文件的词频结果
# 4. 找出所有文件中出现频率最高的50个词
```

## 实现提示

### 字符串方法
```python
# 分割
words = text.split()              # 按空白字符分割
sentences = text.split('.')       # 按句号分割

# 清理
text.strip()                     # 移除首尾空白
text.replace('old', 'new')       # 替换
text.lower() / text.upper()      # 大小写转换

# 查找
text.find('keyword')             # 返回位置或-1
text.count('word')               # 统计出现次数
'word' in text                   # 检查是否存在
```

### 字典操作
```python
# 获取字典值（带默认值）
value = dict.get(key, default_value)

# 字典推导式
{word: count for word, count in word_counts.items() if count > 1}

# defaultdict避免KeyError
from collections import defaultdict
word_counts = defaultdict(int)
word_counts[word] += 1
```

### Counter工具
```python
from collections import Counter

# 统计频率
word_counts = Counter(words)

# 获取最常见元素
top_5 = word_counts.most_common(5)

# 词频作为字典
for word, count in word_counts.items():
    print(f"{word}: {count}")
```

### 集合操作
```python
# 创建集合
set1 = set(words1)
set2 = set(words2)

# 交集
common = set1 & set2  # 或 set1.intersection(set2)

# 并集
all_words = set1 | set2  # 或 set1.union(set2)

# 差集
only_in_set1 = set1 - set2  # 或 set1.difference(set2)

# Jaccard相似度
jaccard = len(set1 & set2) / len(set1 | set2)
```

### 正则表达式
```python
import re

# 查找所有单词
words = re.findall(r'\b\w+\b', text)

# 替换
cleaned = re.sub(r'[^\w\s]', '', text)  # 移除标点

# 分割
sentences = re.split(r'[.!?]+', text)
```

## 项目结构

```
text-analyzer/
├── README.md
├── solution.py           # 参考实现
├── text_analyzer.py      # 你要实现的类
├── requirements.txt      # 无需额外依赖
└── test_texts/           # 测试文本目录
    ├── sample1.txt
    └── sample2.txt
```

## 类设计建议

```python
class TextAnalyzer:
    """文本分析器类"""

    def __init__(self, text: str):
        self.text = text
        self.words = None  # 缓存单词列表
        self._preprocess()

    def _preprocess(self):
        """预处理文本：分词、小写化"""
        pass

    def word_count(self) -> int:
        """统计单词数"""
        pass

    def char_count(self) -> int:
        """统计字符数"""
        pass

    def sentence_count(self) -> int:
        """统计句子数"""
        pass

    def word_frequency(self, top_n: int = 10) -> List[Tuple[str, int]]:
        """词频统计，返回前N个"""
        pass

    def average_word_length(self) -> float:
        """平均单词长度"""
        pass

    def most_common_words(self, n: int = 5, min_length: int = 3) -> List[str]:
        """获取最常见单词（可过滤短词）"""
        pass

    def readability_score(self) -> float:
        """可读性评分（可选）"""
        pass
```

## Java vs Python 对比

| Java | Python |
|------|--------|
| `text.split("\\s+")` | `text.split()` |
| `text.toLowerCase()` | `text.lower()` |
| `Map<String, Integer> map = new HashMap<>()` | `map = {}` 或 `defaultdict(int)` |
| `map.containsKey(key)` | `key in map` |
| `map.getOrDefault(key, 0)` | `map.get(key, 0)` |
| `new HashSet<>(list)` | `set(list)` |
| `set1.retainAll(set2)` | `set1 & set2` |

## 验收标准

- [ ] 实现TextAnalyzer类
- [ ] 所有基础功能正常工作
- [ ] 正确使用Counter, defaultdict等工具
- [ ] 代码有适当的类型注解
- [ ] 处理边界情况（空文本、单个字符等）

## 扩展练习

1. 实现TF-IDF关键词提取
2. 添加中文分词支持（使用jieba库）
3. 实现文本摘要生成
4. 添加情感分析功能
5. 实现多线程批量文件处理