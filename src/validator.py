"""계산기에 입력한 한 줄의 정수 수식을 분석합니다."""

import re
from typing import Final

# 호출부가 이 순서로 연산 함수를 선택하므로 인덱스를 고정합니다.
OPERATORS: Final = ("+", "-", "*", "/")
_OPERATOR_CHARS = re.escape("".join(OPERATORS))
_INTEGER = r"-?[0-9]+"
_EXPRESSION = re.compile(
    rf"[ \t]*({_INTEGER})[ \t]*"
    rf"([{_OPERATOR_CHARS}])"
    rf"[ \t]*({_INTEGER})[ \t]*"
)


def parse_expression(expression: str) -> tuple[int, int, int]:
    """정수 두 개와 이항 연산자 하나로 구성된 수식을 분석합니다.

    실제 계산은 호출부가 담당하므로 0으로 나누는 수식도 허용합니다.

    Args:
        expression: ASCII 숫자로 쓴 두 정수 사이에 연산자를 넣은 한 줄.
            앞자리 0을 허용하고 음수 부호는 숫자에 붙여 씁니다.
            수식 양끝과 연산자 양옆에는 공백과 탭만 허용합니다.

    Returns:
        왼쪽 정수, 오른쪽 정수, 연산자 인덱스 순서의 튜플.
        +, -, *, /의 인덱스는 각각 0, 1, 2, 3입니다.

    Raises:
        TypeError: 입력이 문자열이 아닌 경우.
        ValueError: 문법이 잘못됐거나 정수 변환 자릿수 한도를 넘은 경우.

    Examples:
        >>> parse_expression("10--3")
        (10, -3, 1)
        >>> parse_expression(" 10 / 0 ")
        (10, 0, 3)
    """
    if not isinstance(expression, str):
        raise TypeError("수식을 문자열로 입력하세요.")

    match = _EXPRESSION.fullmatch(expression)
    if match is None:
        symbols = ", ".join(OPERATORS)
        raise ValueError(f"두 정수 사이에 {symbols} 중 하나를 넣으세요.")

    left_text, operator, right_text = match.groups()
    try:
        left = int(left_text)
        right = int(right_text)
    except ValueError as error:
        raise ValueError("정수 변환 자릿수 한도를 넘었습니다.") from error

    return left, right, OPERATORS.index(operator)
