"""나눗셈 유틸 함수."""


def divide(a: int, b: int) -> float:
    """두 정수를 나눈 몫을 반환합니다.

    입력 형식 검증은 src/validator.py에서 끝낸 뒤 호출하므로
    이 함수는 연산과 0으로 나누는 경우만 책임집니다. 파서는
    0을 그대로 넘기므로 여기서 검사합니다.

    Args:
        a: 나누어지는 수.
        b: 나누는 수. 0은 허용하지 않습니다.

    Returns:
        a를 b로 나눈 몫.

    Raises:
        ZeroDivisionError: b가 0인 경우.

    Examples:
        >>> divide(10, 4)
        2.5
        >>> divide(-9, 3)
        -3.0
        >>> divide(10, 0)
        Traceback (most recent call last):
            ...
        ZeroDivisionError: 0으로 나눌 수 없습니다.
    """
    if b == 0:
        raise ZeroDivisionError("0으로 나눌 수 없습니다.")

    return a / b
