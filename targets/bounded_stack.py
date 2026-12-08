"""A stack with a fixed capacity (stateful class)."""


class StackError(Exception):
    """Raised on overflow or underflow."""


class BoundedStack:
    """Last-in, first-out stack holding at most `capacity` items.

    - capacity must be >= 1, otherwise ValueError.
    - push(item) raises StackError when the stack is full.
    - pop() and peek() raise StackError when the stack is empty.
    - size(), is_empty(), is_full() report the current state.
    - push_many(items) pushes items in order and returns how many were pushed;
      it stops (without raising) as soon as the stack is full.
    """

    def __init__(self, capacity: int):
        if capacity < 1:
            raise ValueError("capacity must be >= 1")
        self.capacity = capacity
        self._items = []

    def push(self, item) -> None:
        if len(self._items) >= self.capacity:
            raise StackError("overflow")
        self._items.append(item)

    def pop(self):
        if not self._items:
            raise StackError("underflow")
        return self._items.pop()

    def peek(self):
        if not self._items:
            raise StackError("underflow")
        return self._items[-1]

    def size(self) -> int:
        return len(self._items)

    def is_empty(self) -> bool:
        return len(self._items) == 0

    def is_full(self) -> bool:
        return len(self._items) == self.capacity

    def push_many(self, items) -> int:
        pushed = 0
        for item in items:
            if self.is_full():
                break
            self._items.append(item)
            pushed += 1
        return pushed
