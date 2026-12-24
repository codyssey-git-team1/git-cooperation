def subtract(a: int, b: int) -> int:
    """두 정수의 뺄셈 결과를 반환합니다.

    Args:
        a (int): 피감수 (빼지는 수).
        b (int): 감수 (빼는 수).

    Returns:
        int: a에서 b를 뺀 결과값.
    """
    return a - b


if __name__ == "__main__":
    print(subtract(10, 3))   # 7
    print(subtract(5, 10))   # -5