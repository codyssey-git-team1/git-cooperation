"""정수 수식 파서의 반환 규약과 잘못된 입력 처리를 검증합니다."""

import unittest

from src.validator import parse_expression


class TestParseExpression(unittest.TestCase):
    """연산자와 음수 부호를 구별하고 수식 전체를 검사합니다."""

    def test_valid_expressions(self) -> None:
        """피연산자 순서와 연산자 인덱스, 세 값의 자료형을 확인합니다."""
        cases = {
            "10+20": (10, 20, 0),
            "100-30": (100, 30, 1),
            "7*8": (7, 8, 2),
            "20/4": (20, 4, 3),
            " 10 + 20 ": (10, 20, 0),
            "-10+3": (-10, 3, 0),
            "10--3": (10, -3, 1),
            "-5*-2": (-5, -2, 2),
            "10/0": (10, 0, 3),
            "001+002": (1, 2, 0),
            "\t-12 / -4\t": (-12, -4, 3),
            "0 - -7": (0, -7, 1),
            "2+-3": (2, -3, 0),
        }
        for expression, expected in cases.items():
            with self.subTest(expression=expression):
                result = parse_expression(expression)
                self.assertEqual(result, expected)
                for value in result:
                    self.assertIs(type(value), int)

    def test_invalid_expressions(self) -> None:
        """누락, 잘못된 숫자, 중복 연산자와 수식 밖의 문자를 거부합니다."""
        cases = (
            "",
            "   ",
            "10+",
            "*20",
            "10",
            "abc+20",
            "2.5+3",
            "10+20+30",
            "10%3",
            "10**2",
            "10//2",
            "10++2",
            "10---2",
            "1 0+2",
            "1+- 2",
            "3*4x",
            "1+2\n3+4",
        )
        for expression in cases:
            with self.subTest(expression=expression):
                with self.assertRaises(ValueError):
                    parse_expression(expression)

    def test_non_string_inputs(self) -> None:
        """문자열 이외의 값은 변환을 시도하기 전에 거부합니다."""
        for value in (None, 123, True):
            with self.subTest(value=value):
                self.assertRaises(TypeError, parse_expression, value)
