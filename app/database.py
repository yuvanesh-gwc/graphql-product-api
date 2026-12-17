from typing import Dict

products_db: Dict[int, dict] = {}
_counter = 0


def next_id() -> int:
    global _counter
    _counter += 1
    return _counter

tickets_db: Dict[int, dict] = {}
_ticket_counter = 0


def next_ticket_id() -> int:
    global _ticket_counter
    _ticket_counter += 1
    return _ticket_counter