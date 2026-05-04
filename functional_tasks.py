"""
Functional programming tasks (1-15).

This file contains concise reference solutions for:
- pure/impure function classification
- immutable updates
- functional pipelines
- functional core / imperative shell
- memoization and immutable state history
"""

from datetime import datetime
from typing import Any, Callable, Dict, List


# Task 1: Pure / impure examples
balance = 1000


def withdraw(amount: float) -> float:
    """Impure: reads/writes global state."""
    global balance
    balance -= amount
    return balance


def add(a: float, b: float) -> float:
    """Pure: depends only on input arguments."""
    return a + b


def log_message(message: str) -> None:
    """Impure: has I/O side effect."""
    print(message)


def get_hour() -> int:
    """Impure: depends on external state (current time)."""
    return datetime.now().hour


# Task 2: Refactoring to pure function
def calculate_price(price: float, tax_rate: float) -> float:
    return price * (1 + tax_rate)


# Task 3: Functional Core / Imperative Shell
def calculate_total(items: List[float], tax_multiplier: float) -> float:
    return sum(items) * tax_multiplier


def process_order(order: Dict[str, Any]) -> float:
    print("Processing order...")
    return calculate_total(order["items"], 1.2)


# Task 4: Add item without mutation
def add_item(items: List[Any], item: Any) -> List[Any]:
    return items + [item]


# Task 5: Immutable update
def update_age(user: Dict[str, Any], new_age: int) -> Dict[str, Any]:
    return {**user, "age": new_age}


# Task 6: Sorting without mutation
def sort_numbers(nums: List[float]) -> List[float]:
    return sorted(nums)


# Task 7: Pipeline (even -> square)
def pipeline(data: List[int]) -> List[int]:
    return list(map(lambda x: x * x, filter(lambda x: x % 2 == 0, data)))


# Task 8: Referential transparency examples
def square(x: int) -> int:
    return x * x


# Not referentially transparent by design.
import random


def random_value() -> float:
    return random.random()


counter = 0


def increment() -> int:
    global counter
    counter += 1
    return counter


# Task 9: Refactoring
def is_morning(hour: int) -> bool:
    return hour < 12


# Task 10: Substitution example:
# double(5) + double(5) -> 10 + 10 -> 20
def double(x: int) -> int:
    return x * 2


# Task 11: Transaction pipeline
def filter_usd(transactions: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
    return list(filter(lambda t: t["currency"] == "USD", transactions))


def convert_to_uah(transactions: List[Dict[str, Any]], rate: float) -> List[float]:
    return list(map(lambda t: t["amount"] * rate, transactions))


def total_amount(amounts: List[float]) -> float:
    return sum(amounts)


def process(transactions: List[Dict[str, Any]], rate: float) -> float:
    return total_amount(convert_to_uah(filter_usd(transactions), rate))


# Task 12: Generic pipeline engine
def pipeline_engine(data: Any, steps: List[Callable[[Any], Any]]) -> Any:
    if not steps:
        return data
    return pipeline_engine(steps[0](data), steps[1:])


# Task 13: Order processing by pure transformations
def calc_sum(items: List[float]) -> float:
    return sum(items)


def apply_discount(total: float, discount: float) -> float:
    return total * (1 - discount)


def apply_tax(total: float, tax: float) -> float:
    return total * (1 + tax)


def process_order_functional(order: Dict[str, Any], tax: float) -> float:
    total = calc_sum(order["items"])
    total = apply_discount(total, order["discount"])
    total = apply_tax(total, tax)
    return total


# Task 14: Memoization
def memoize(func: Callable[[int], int]) -> Callable[[int], int]:
    cache: Dict[int, int] = {}

    def wrapper(x: int) -> int:
        if x in cache:
            return cache[x]
        result = func(x)
        cache[x] = result
        return result

    return wrapper


@memoize
def slow_function(x: int) -> int:
    if x <= 1:
        return x
    return slow_function(x - 1) + slow_function(x - 2)


# Task 15: Immutable state history
class Store:
    def __init__(self, initial_state: Dict[str, Any]):
        self.history: List[Dict[str, Any]] = [initial_state]

    def current(self) -> Dict[str, Any]:
        return self.history[-1]

    def update(self, new_state: Dict[str, Any]) -> None:
        self.history.append(new_state)

    def undo(self) -> Dict[str, Any]:
        if len(self.history) > 1:
            self.history.pop()
        return self.current()
