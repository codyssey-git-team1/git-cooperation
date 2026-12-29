"""터미널에서 한 줄씩 정수 사칙연산 수식을 계산합니다."""

from typing import Final

from src.add import add
from src.divide import divide
from src.multiply import multiply
from src.subtract import subtract
from src.validator import parse_expression

# 파서가 반환하는 번호는 src.validator.OPERATORS의 인덱스입니다.
_OPERATIONS: Final = (add, subtract, multiply, divide)


def calculate(expression: str) -> int | float:
    """정수 두 개로 이루어진 수식을 계산합니다.

    Args:
        expression: 연산자 양쪽을 공백이나 탭으로 구분한 한 줄의 수식.

    Returns:
        나눗셈은 실수, 나머지 연산은 정수로 계산한 결과.

    Raises:
        TypeError: 입력이 문자열이 아닌 경우.
        ValueError: 수식이 잘못됐거나 정수 변환 자릿수 한도를 넘은 경우.
        ZeroDivisionError: 0으로 나누는 경우.
        OverflowError: 나눗셈 결과가 실수 범위를 넘은 경우.
    """
    left, right, operator_index = parse_expression(expression)
    return _OPERATIONS[operator_index](left, right)


def _result_message(expression: str) -> str:
    """계산 결과나 오류를 터미널에 표시할 한 줄로 만듭니다."""
    try:
        result = calculate(expression)
    except ValueError as error:
        return f"[오류] {error}"
    except ZeroDivisionError:
        return "[오류] 0으로 나눌 수 없습니다."
    except OverflowError:
        return "[오류] 나눗셈 결과가 실수 범위를 넘었습니다."

    # 두 정수를 각각 읽을 수 있어도 연산 결과는 더 길 수 있습니다.
    try:
        return f"= {result}"
    except ValueError:
        return "[오류] 정수 출력 자릿수 한도를 넘었습니다."


def main() -> None:
    """수식을 반복해서 읽고 quit, 입력 종료 또는 Ctrl+C로 종료합니다."""
    try:
        print("10 + 20처럼 정수와 연산자를 공백이나 탭으로 구분하세요.")
        print("+, -, *, /를 사용할 수 있습니다. quit으로 종료합니다.")
        while True:
            expression = input("수식> ")
            if expression.strip(" \t") == "quit":
                return
            print(_result_message(expression))
    except (EOFError, KeyboardInterrupt):
        print()


if __name__ == "__main__":
    main()
