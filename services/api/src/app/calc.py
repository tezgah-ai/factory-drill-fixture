"""Basit tam sayı aritmetik ifadelerini hesaplayan ayrıştırıcı.

Desteklenen işleçler: +, -, * ve parantez. Bölme ve ondalıklı sayılar
kapsam dışıdır.
"""
from __future__ import annotations

MAX_EXPRESSION_LENGTH = 100
_ALLOWED_CHARS = set("0123456789+-*() \t")


class InvalidExpression(Exception):
    """İfade ayrıştırılamadığında ya da kapsam dışı olduğunda fırlatılır."""


class _Tokenizer:
    def __init__(self, expression: str):
        self.tokens = self._tokenize(expression)
        self.pos = 0

    @staticmethod
    def _tokenize(expression: str) -> list[str]:
        tokens: list[str] = []
        i = 0
        n = len(expression)
        while i < n:
            ch = expression[i]
            if ch in " \t":
                i += 1
                continue
            if ch in "+-*()":
                tokens.append(ch)
                i += 1
                continue
            if ch.isdigit():
                j = i
                while j < n and expression[j].isdigit():
                    j += 1
                tokens.append(expression[i:j])
                i = j
                continue
            raise InvalidExpression(f"İzinli olmayan karakter: {ch!r}")
        return tokens

    def peek(self) -> str | None:
        if self.pos < len(self.tokens):
            return self.tokens[self.pos]
        return None

    def advance(self) -> str:
        token = self.peek()
        if token is None:
            raise InvalidExpression("İfade eksik")
        self.pos += 1
        return token


def _parse_expression(tok: _Tokenizer) -> int:
    value = _parse_term(tok)
    while tok.peek() in ("+", "-"):
        op = tok.advance()
        rhs = _parse_term(tok)
        value = value + rhs if op == "+" else value - rhs
    return value


def _parse_term(tok: _Tokenizer) -> int:
    value = _parse_factor(tok)
    while tok.peek() == "*":
        tok.advance()
        rhs = _parse_factor(tok)
        value = value * rhs
    return value


def _parse_factor(tok: _Tokenizer) -> int:
    token = tok.peek()
    if token == "(":
        tok.advance()
        value = _parse_expression(tok)
        if tok.peek() != ")":
            raise InvalidExpression("Eşleşmeyen parantez")
        tok.advance()
        return value
    if token is not None and token.isdigit():
        tok.advance()
        return int(token)
    raise InvalidExpression("Ayrıştırılamayan ifade")


def evaluate(expression: str) -> int:
    """`expression`'ı hesaplar; geçersizse InvalidExpression fırlatır."""
    if not isinstance(expression, str):
        raise InvalidExpression("expression bir metin olmalı")
    if len(expression) > MAX_EXPRESSION_LENGTH:
        raise InvalidExpression("expression çok uzun")
    if not expression.strip():
        raise InvalidExpression("expression boş olamaz")
    if not set(expression) <= _ALLOWED_CHARS:
        raise InvalidExpression("İzinli olmayan karakter")

    tok = _Tokenizer(expression)
    value = _parse_expression(tok)
    if tok.peek() is not None:
        raise InvalidExpression("Ayrıştırılamayan ifade")
    return value
