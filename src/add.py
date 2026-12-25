"""정수 및 실수 덧셈 기능을 제공하는 모듈입니다."""


def add(a: int | float, b: int | float) -> int | float:
    """두 숫자의 합을 반환합니다.

    Args:
        a: 첫 번째 정수 또는 실수
        b: 두 번째 정수 또는 실수

    Returns:
        두 숫자의 합

    Examples:
        >>> add(3, 5)
        8
        >>> add(-3, 5)
        2
        >>> add(0, 0)
        0
        >>> add(-2, -4)
        -6
        >>> add(1.5, 2.5)
        4.0
        >>> add(-2.5, -1.5)
        -4.0
        >>> add(3, 2.5)
        5.5
    """
    return a + b
