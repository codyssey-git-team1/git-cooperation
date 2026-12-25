"""계산기에 입력한 한 줄의 정수 수식을 분석합니다."""

import re
from typing import Final

# 호출부가 이 순서로 연산 함수를 선택하므로 인덱스를 고정합니다.
OPERATORS: Final = ("+", "-", "*", "/")
_INTEGER = re.compile(r"-?[0-9]+")


def _parse_integer(token: str) -> int:
    """부호와 ASCII 숫자를 검증하고 정수로 변환합니다."""
    if not _INTEGER.fullmatch(token):
        raise ValueError("정수는 0~9로 쓰고 음수는 앞에 -를 붙이세요.")

    try:
        return int(token)
    except ValueError as error:
        raise ValueError("정수 변환 자릿수 한도를 넘었습니다.") from error


def parse_expression(expression: str) -> tuple[int, int, int]:
    """정수 두 개와 이항 연산자 하나로 구성된 수식을 분석합니다.

    실제 계산은 호출부가 담당하므로 0으로 나누는 수식도 허용합니다.

    Args:
        expression: 정수, 연산자, 정수를 차례로 쓴 한 줄.
            연산자 양쪽에 ASCII 공백이나 탭을 하나 이상 넣습니다.
            수식 양끝에도 공백과 탭을 넣을 수 있습니다.
            정수는 ASCII 숫자로 쓰며 앞자리 0을 허용합니다.
            음수 부호는 숫자에 붙여 씁니다.

    Returns:
        왼쪽 정수, 오른쪽 정수, 연산자 인덱스 순서의 튜플.
        +, -, *, /의 인덱스는 각각 0, 1, 2, 3입니다.

    Raises:
        TypeError: 입력이 문자열이 아닌 경우.
        ValueError: 문법이 잘못됐거나 정수 변환 자릿수 한도를 넘은 경우.

    Examples:
        >>> parse_expression("10 - -3")
        (10, -3, 1)
        >>> parse_expression(" 10 / 0 ")
        (10, 0, 3)
    """
    if not isinstance(expression, str):
        raise TypeError("수식을 문자열로 입력하세요.")

    # split()은 줄바꿈이나 유니코드 공백도 구분자로 처리합니다.
    if any(ch.isspace() and ch not in " \t" for ch in expression):
        raise ValueError("구분자로는 ASCII 공백과 탭만 사용할 수 있습니다.")

    tokens = expression.split()
    if len(tokens) != 3:
        raise ValueError("정수, 연산자, 정수를 공백이나 탭으로 구분하세요.")

    left, operator, right = tokens
    try:
        operator_index = OPERATORS.index(operator)
    except ValueError as error:
        symbols = ", ".join(OPERATORS)
        raise ValueError(f"연산자는 {symbols} 중 하나입니다.") from error

    return _parse_integer(left), _parse_integer(right), operator_index
