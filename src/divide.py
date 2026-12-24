"""나눗셈 유틸 함수."""


def divide(a: int, b: int) -> float:
    """두 정수를 나눈 몫을 반환합니다.

    입력값 검증은 src/validator.py에서 끝낸 뒤 호출하므로
    이 함수는 연산만 수행합니다.

    Args:
        a: 나누어지는 수.
        b: 나누는 수.

    Returns:
        a를 b로 나눈 몫.

    Examples:
        >>> divide(10, 4)
        2.5
        >>> divide(-9, 3)
        -3.0
    """
    return a / b
