"""
主程序入口：允许用户多次输入两个字符串，
调用 similarity_model.jaccard_similarity 计算 Jaccard 相似度，
输入 "-1" 时退出程序。
"""
from similarity_model import jaccard_similarity


def main() -> None:
    print("Jaccard 相似度计算器")
    print("输入 -1 可随时退出程序。")

    while True:
        # 获取第一个字符串
        str1 = input("请输入第一个字符串（或 -1 退出）: ").strip()
        if str1 == "-1":
            print("程序结束。")
            break

        # 获取第二个字符串
        str2 = input("请输入第二个字符串: ").strip()
        if str2 == "-1":
            print("程序结束。")
            break

        # 空输入检查（可选，避免无意义的计算）
        if not str1 and not str2:
            print("两个字符串均为空，相似度无意义，请重新输入。\n")
            continue

        try:
            similarity = jaccard_similarity(str1, str2)
            print(f"Jaccard 相似度: {similarity:.4f}\n")
        except Exception as e:
            print(f"计算时发生错误: {e}\n")


if __name__ == "__main__":
    main()
