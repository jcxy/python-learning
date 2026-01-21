"""
文本分析工具项目 - 参考解答
涵盖字符串操作、字典、集合等Python核心数据结构
from typing import List, Tuple
from collections import Counter, defaultdict
import re


class TextAnalyzer:
    """文本分析器类"""

    # 常用英文停用词
    STOP_WORDS = {
        'the', 'is', 'a', 'an', 'in', 'on', 'at', 'to', 'for',
        'of', 'and', 'or', 'but', 'with', 'by', 'from', 'as',
        'it', 'its', 'this', 'that', 'these', 'those', 'be',
        'are', 'was', 'were', 'been', 'being', 'have', 'has',
        'had', 'do', 'does', 'did', 'will', 'would', 'could',
        'should', 'may', 'might', 'must', 'can', 'i', 'you',
        'he', 'she', 'we', 'they', 'me', 'him', 'her', 'us'
    }

    def __init__(self, text: str):
        """初始化文本分析器"""
        self.raw_text = text
        self.words = None
        self.sentences = None
        self._preprocess()

    def _preprocess(self):
        """预处理文本：分词、小写化"""
        # 移除多余空白，保留单词
        self.words = re.findall(r'\b[a-zA-Z]+\b', self.raw_text.lower())
        # 按句子分割
        self.sentences = re.split(r'[.!?]+', self.raw_text)
        self.sentences = [s.strip() for s in self.sentences if s.strip()]

    def word_count(self) -> int:
        """统计单词数"""
        return len(self.words)

    def char_count(self, include_spaces: bool = False) -> int:
        """统计字符数"""
        if include_spaces:
            return len(self.raw_text)
        # 不计算空格和换行
        return len(self.raw_text.replace(' ', '').replace('\n', ''))

    def sentence_count(self) -> int:
        """统计句子数"""
        return len(self.sentences)

    def paragraph_count(self) -> int:
        """统计段落数（非空行）"""
        paragraphs = [p.strip() for p in self.raw_text.split('\n')]
        return len([p for p in paragraphs if p])

    def average_word_length(self) -> float:
        """平均单词长度"""
        if not self.words:
            return 0.0
        total_length = sum(len(word) for word in self.words)
        return total_length / len(self.words)

    def word_frequency(self, top_n: int = 10, filter_stopwords: bool = False) -> List[Tuple[str, int]]:
        """词频统计，返回前N个"""
        words_to_count = self.words
        if filter_stopwords:
            words_to_count = [w for w in self.words if w not in self.STOP_WORDS]

        counter = Counter(words_to_count)
        return counter.most_common(top_n)

    def most_common_words(self, n: int = 5, min_length: int = 3) -> List[str]:
        """获取最常见单词（可过滤短词）"""
        filtered_words = [w for w in self.words if len(w) >= min_length]
        counter = Counter(filtered_words)
        return [word for word, _ in counter.most_common(n)]

    def get_unique_words(self) -> set:
        """获取唯一单词集合"""
        return set(self.words)

    def vocabulary_size(self) -> int:
        """词汇量大小（唯一单词数）"""
        return len(set(self.words))


def jaccard_similarity(text1: str, text2: str) -> float:
    """计算两个文本的Jaccard相似度"""
    # 提取单词集合
    words1 = set(re.findall(r'\b\w+\b', text1.lower()))
    words2 = set(re.findall(r'\b\w+\b', text2.lower()))

    if not words1 or not words2:
        return 0.0

    # Jaccard相似度 = |A ∩ B| / |A ∪ B|
    intersection = words1 & words2
    union = words1 | words2

    return len(intersection) / len(union)


def clean_text(text: str) -> str:
    """清理文本：移除多余空格、统一大小写"""
    # 移除多余空格
    text = re.sub(r'\s+', ' ', text)
    # 移除特殊标点（保留.,!?）
    text = re.sub(r'[^a-zA-Z0-9.,!?\s]', '', text)
    # 转小写
    text = text.strip().lower()
    return text


def is_palindrome_word(word: str) -> bool:
    """检测单词是否为回文"""
    cleaned = word.lower().replace(' ', '')
    return cleaned == cleaned[::-1]


def is_palindrome_sentence(sentence: str) -> bool:
    """检测句子是否为回文（忽略空格和标点）"""
    # 移除非字母字符
    cleaned = re.sub(r'[^a-zA-Z]', '', sentence).lower()
    return cleaned == cleaned[::-1]


def extract_keywords(text: str, top_n: int = 5, min_length: int = 4) -> List[Tuple[str, float]]:
    """提取关键词（基于TF）"""
    # 预处理
    words = re.findall(r'\b\w+\b', text.lower())
    words = [w for w in words if len(w) >= min_length and w not in TextAnalyzer.STOP_WORDS]

    if not words:
        return []

    # 计算TF
    counter = Counter(words)
    total_words = len(words)

    tf_scores = {word: count / total_words for word, count in counter.items()}

    # 返回top N
    return sorted(tf_scores.items(), key=lambda x: x[1], reverse=True)[:top_n]


def task1_basic_statistics():
    """任务1: 基础文本统计"""
    print("=" * 60)
    print("任务1: 基础文本统计")
    print("=" * 60)

    text = """
    Python is a powerful programming language. It is widely used in web development,
    data science, and artificial intelligence. Python's simplicity makes it popular.
    """

    analyzer = TextAnalyzer(text)

    print(f"字符总数（不含空格）: {analyzer.char_count()}")
    print(f"字符总数（含空格）: {analyzer.char_count(include_spaces=True)}")
    print(f"单词总数: {analyzer.word_count()}")
    print(f"句子总数: {analyzer.sentence_count()}")
    print(f"段落数: {analyzer.paragraph_count()}")
    print(f"平均单词长度: {analyzer.average_word_length():.2f}")
    print(f"词汇量: {analyzer.vocabulary_size()}")


def task2_word_frequency():
    """任务2: 词频分析"""
    print("\n" + "=" * 60)
    print("任务2: 词频分析")
    print("=" * 60)

    text = """
    Python is a powerful programming language. Python is widely used in web
    development, data science, and artificial intelligence. Python programming
    is fun. The language is great.
    """

    analyzer = TextAnalyzer(text)

    print("所有词频（不过滤停用词）:")
    for word, count in analyzer.word_frequency(top_n=10):
        print(f"  {word}: {count}")

    print("\n过滤停用词后的词频:")
    for word, count in analyzer.word_frequency(top_n=10, filter_stopwords=True):
        print(f"  {word}: {count}")


def task3_text_similarity():
    """任务3: 文本相似度"""
    print("\n" + "=" * 60)
    print("任务3: 文本相似度")
    print("=" * 60)

    text1 = "Python is a great programming language"
    text2 = "Python is an excellent programming language"

    similarity = jaccard_similarity(text1, text2)
    print(f"文本1: {text1}")
    print(f"文本2: {text2}")
    print(f"Jaccard相似度: {similarity:.3f}")

    # 分析共同词和不同词
    words1 = set(re.findall(r'\b\w+\b', text1.lower()))
    words2 = set(re.findall(r'\b\w+\b', text2.lower()))

    common = words1 & words2
    only_in_1 = words1 - words2
    only_in_2 = words2 - words1

    print(f"共同单词: {common}")
    print(f"仅文本1: {only_in_1}")
    print(f"仅文本2: {only_in_2}")


def task4_keywords_extraction():
    """任务4: 关键词提取"""
    print("\n" + "=" * 60)
    print("任务4: 关键词提取")
    print("=" * 60)

    text = """
    Machine learning is a subset of artificial intelligence. Deep learning is a
    type of machine learning that uses neural networks. Neural networks are
    inspired by the human brain. Artificial intelligence and machine learning
    are transforming technology.
    """

    keywords = extract_keywords(text, top_n=5, min_length=4)

    print("Top 5 关键词 (TF分数):")
    for word, score in keywords:
        print(f"  {word}: {score:.4f}")


def task5_text_cleaning():
    """任务5: 文本清理"""
    print("\n" + "=" * 60)
    print("任务5: 文本清理")
    print("=" * 60)

    dirty_text = """
      Hello!!!   World...  This is a TEST text???
      Python@2024# is$% amazing!!!
    """

    print(f"原始文本:\n{dirty_text}")
    print(f"\n清理后:")
    cleaned = clean_text(dirty_text)
    print(cleaned)


def task6_palindrome_detection():
    """任务6: 回文检测"""
    print("\n" + "=" * 60)
    print("任务6: 回文检测")
    print("=" * 60)

    words = ["madam", "racecar", "level", "python", "hello"]
    print("单词回文检测:")
    for word in words:
        result = is_palindrome_word(word)
        print(f"  {word}: {'是回文' if result else '不是回文'}")

    sentences = [
        "A man, a plan, a canal: Panama",
        "Was it a car or a cat I saw?",
        "Hello, world!",
        "Never odd or even"
    ]
    print("\n句子回文检测:")
    for sentence in sentences:
        result = is_palindrome_sentence(sentence)
        print(f"  \"{sentence}\": {'是回文' if result else '不是回文'}")


def task7_batch_file_processing():
    """任务7: 批量文件处理示例"""
    print("\n" + "=" * 60)
    print("任务7: 批量文件处理（模拟）")
    print("=" * 60)

    # 创建测试文本
    texts = [
        "Python is great for data science",
        "Java is widely used in enterprise development",
        "Python and Java are both popular programming languages",
        "Data science requires Python and machine learning"
    ]

    # 合并所有文本的词频
    combined_counter = Counter()

    for i, text in enumerate(texts, 1):
        analyzer = TextAnalyzer(text)
        words = [w for w in analyzer.words if w not in TextAnalyzer.STOP_WORDS]
        combined_counter.update(words)
        print(f"文件{i}: {text}")

    print("\n所有文件中出现频率最高的词:")
    for word, count in combined_counter.most_common(5):
        print(f"  {word}: {count}")


def main():
    """运行所有任务示例"""
    task1_basic_statistics()
    task2_word_frequency()
    task3_text_similarity()
    task4_keywords_extraction()
    task5_text_cleaning()
    task6_palindrome_detection()
    task7_batch_file_processing()


if __name__ == '__main__':
    main()