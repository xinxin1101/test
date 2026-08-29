def recursive_sum(n):
    """
    递归计算从0到n的累加和
    """
    if n == 0:
        return 0
    else:
        return n + recursive_sum(n - 1)

def main():
    """
    主函数：计算0到100的累加和并输出结果
    """
    result = recursive_sum(100)
    print(result)

if __name__ == "__main__":
    main()