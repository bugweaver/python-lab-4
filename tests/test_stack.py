import pytest

from algoritms.stack import Stack


@pytest.fixture
def stack() -> Stack:
    return Stack()


def test_empty(stack: Stack) -> None:
    assert len(stack) == 0
    assert not stack


def test_push(stack: Stack) -> None:
    stack.push(10)

    assert len(stack) == 1
    assert bool(stack)
    assert stack.peek() == 10


def test_pop(stack: Stack) -> None:
    stack.push(10)
    stack.push(20)

    assert stack.pop() == 20
    assert stack.pop() == 10
    assert not stack


def test_peek(stack: Stack) -> None:
    stack.push(10)
    stack.push(20)

    assert stack.peek() == 20
    assert len(stack) == 2


def test_empty_pop(stack: Stack) -> None:
    with pytest.raises(IndexError):
        stack.pop()


def test_empty_peek(stack: Stack) -> None:
    with pytest.raises(IndexError):
        stack.peek()


def test_independent_instances() -> None:
    first = Stack()
    second = Stack()

    first.push(10)

    assert len(first) == 1
    assert len(second) == 0


def test_zero_element(stack: Stack) -> None:
    stack.push(0)

    assert bool(stack)
    assert stack.peek() == 0
