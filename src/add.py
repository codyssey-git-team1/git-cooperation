"""정수 덧셈 기능을 제공하는 모듈입니다."""


def add(a: int, b: int) -> int:
    """두 정수의 합을 반환합니다.

    Args:
        a: 첫 번째 정수.
        b: 두 번째 정수.

    Returns:
        두 정수의 합.

    Examples:
        >>> add(3, 5)
        8
        >>> add(-3, 5)
        2
        >>> add(0, 0)
        0
        >>> add(-2, -4)
        -6
    """
    return a + b