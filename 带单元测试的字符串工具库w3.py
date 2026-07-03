#重写week3 项目 3：带单元测试的字符串工具库，要求如下：
#写一个 string_utils.py，包含 3 个函数：
#reverse_words(s)：反转单词顺序（"hello world" → "world hello"）
#count_vowels(s)：统计元音字母数量
#is_palindrome(s)：判断是否回文
#写一个 test_string_utils.py，用 pytest 测试上面 3 个函数
#每个函数至少 3 个测试用例（含正常情况、边界情况、异常情况）
#在终端运行 pytest 确认所有测试通过
#第一次写「真正专业的 Python 代码」 —— 函数 + 测试 + 文档完整闭环。


"""
string_utils.py

一个简单的字符串工具库，包含三个函数：
- reverse_words(s): 反转单词顺序
- count_vowels(s): 统计元音字母数量
- is_palindrome(s): 判断字符串是否为回文
"""

from typing import Optional


def reverse_words(s: Optional[str]) -> str:
    """
    反转字符串中的单词顺序。

    示例:
    "hello world" -> "world hello"

    参数:
    - s: 输入字符串，可以为 None

    返回:
    - 反转单词顺序后的字符串。如果 s 为 None 或空字符串，返回空字符串 ""。
    """
    if s is None:
        return ""

    # 使用 str.split() 按空白字符拆分为单词列表
    words = s.split()

    # 反转列表顺序
    reversed_words = list(reversed(words))

    # 使用空格将单词重新拼接成字符串
    return " ".join(reversed_words)


def count_vowels(s: Optional[str]) -> int:
    """
    统计字符串中元音字母的数量。

    元音字母包括: a, e, i, o, u（不区分大小写）

    参数:
    - s: 输入字符串，可以为 None

    返回:
    - 元音字母的数量。如果 s 为 None，返回 0。
    """
    if s is None:
        return 0

    vowels = set("aeiouAEIOU")
    count = 0

    for ch in s:
        if ch in vowels:
            count += 1

    return count


def is_palindrome(s: Optional[str]) -> bool:
    """
    判断字符串是否为回文。

    回文定义：去掉空白并统一为小写后，正序和反序相同。

    示例:
    "level" -> True
    "A man a plan a canal Panama" -> True

    参数:
    - s: 输入字符串，可以为 None

    返回:
    - 如果是回文返回 True，否则返回 False。
      如果 s 为 None，返回 False。
    """
    if s is None:
        return False

    # 去掉所有空白字符，并转为小写
    normalized = "".join(s.split()).lower()

    # 空字符串不算回文，这里可以根据需求调整
    if not normalized:
        return False

    # 比较正序和反序是否相同
    return normalized == normalized[::-1]
