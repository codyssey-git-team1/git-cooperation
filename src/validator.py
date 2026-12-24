"""계산기에 입력한 한 줄의 정수 수식을 분석합니다."""

import re

# 인덱스는 계산기의 add, subtract, multiply, divide 순서와 일치해야 합니다.
OPERATORS = ["+", "-", "*", "/"]
_OPERATOR_CHARS = re.escape("".join(OPERATORS))
_EXPRESSION = re.compile(
    r"[ \t]*(-?[0-9]+)[ \t]*"
    rf"([{_OPERATOR_CHARS}])"
    r"[ \t]*(-?[0-9]+)[ \t]*"
)


def parse_expression(expression: str) -> tuple[int, int, int]:
    """정수 두 개와 이항 연산자 하나로 구성된 수식을 분석합니다.

    Args:
        expression: 숫자와 음수 부호는 붙여 쓰고, 항 사이와 수식 양끝에
            공백이나 탭을 넣을 수 있습니다.

    Returns:
        왼쪽 정수, 오른쪽 정수, OPERATORS에서의 연산자 인덱스.
        0으로 나누는 경우도 반환하며 실제 연산은 호출부에 맡깁니다.

    Raises:
        TypeError: 입력이 문자열이 아닌 경우.
        ValueError: 수식의 형식이 잘못됐거나 정수로 변환할 수 없는 경우.
    """
    if not isinstance(expression, str):
        raise TypeError("수식을 문자열로 입력하세요.")

    match = _EXPRESSION.fullmatch(expression)
    if match is None:
        raise ValueError("두 정수 사이에 +, -, *, / 중 하나를 넣으세요.")

    left, operator, right = match.groups()
    return int(left), int(right), OPERATORS.index(operator)
