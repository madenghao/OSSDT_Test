from collections import Counter

def jaccard_similarity(str1: str, str2: str) -> float:
    """
    计算两个字符串的 Jaccard 相似度（基于字符的多重集）。
    与标准集合 Jaccard 不同，这里使用字符计数（多重集）的 min/max 和，
    以保留重复字符的统计信息。

    参数：
        str1 (str): 第一个字符串
        str2 (str): 第二个字符串

    返回：
        float: 0.0 到 1.0 之间的相似度值。若两个字符串均为空，返回 1.0。
    """
    # 处理空字符串的边界情况
    if not str1 and not str2:
        return 1.0
    if not str1 or not str2:
        return 0.0

    # 统计每个字符串的字符频率
    counter1 = Counter(str1)
    counter2 = Counter(str2)

    # 计算交集的字符总数（每个字符取较小计数）
    intersection = sum((counter1 & counter2).values())

    # 计算并集的字符总数（每个字符取较大计数）
    union = sum((counter1 | counter2).values())

    # 避免除零（已由上方边界条件保护）
    return intersection / union
