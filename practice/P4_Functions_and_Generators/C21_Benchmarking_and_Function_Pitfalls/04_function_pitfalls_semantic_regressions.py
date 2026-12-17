"""Finite P4 semantic regressions; no timing or speed ranking.

Run with .venv-py314/Scripts/python.exe -X utf8 and this file's path.
Only synthetic memory data and stdout are used. Assertions are semantic
evidence, not proof of arbitrary inputs or a learner's mastery.
"""

import sys


def section(title):
    print("\n" + "=" * 72)
    print(title)
    print("=" * 72)


def demo_defaults():
    section("1. Mutable defaults: repeated calls can share hidden state")

    def collect_bad(key, keys=[]):
        keys.append(key)
        return keys

    first = collect_bad("menu.start")
    first_snapshot = tuple(first)
    second = collect_bad("menu.quit")
    assert first_snapshot == ("menu.start",)
    assert first is second
    assert first == ["menu.start", "menu.quit"]
    print("first snapshot / after second call ->", first_snapshot, tuple(first))
    print("same default list ->", first is second)

    def collect(key, keys=None):
        if keys is None:
            keys = []
        keys.append(key)
        return keys

    left = collect("menu.start")
    right = collect("menu.quit")
    assert left is not right
    assert left == ["menu.start"] and right == ["menu.quit"]
    supplied = []
    assert collect("menu.save", supplied) is supplied
    assert supplied == ["menu.save"]
    print("omitted list is fresh; supplied list is intentionally mutated")


def demo_closures():
    section("2. Late binding: reading one cell vs saving each reference")
    labels = ("start", "save", "quit")
    late = [lambda: label for label in labels]
    fixed = [lambda label=label: label for label in labels]
    assert [callback() for callback in late] == ["quit", "quit", "quit"]
    assert [callback() for callback in fixed] == list(labels)
    print("late ->", [callback() for callback in late])
    print("fixed ->", [callback() for callback in fixed])
    print("Defaults save references, not general deep snapshots.")
    print("The default-argument repair also exposes an overridable parameter.")


def recursive_sum(values, index=0, *, budget=8):
    """Sum a short list under this experiment's explicit input-depth budget."""
    if index == len(values):
        return 0
    if budget == 0:
        raise ValueError("experiment depth budget exhausted")
    return values[index] + recursive_sum(values, index + 1, budget=budget - 1)


def iterative_sum(values):
    total = 0
    for value in values:
        total += value
    return total


def demo_recursion():
    section("3. Termination does not remove depth limits")
    values = list(range(6))
    assert recursive_sum(values) == iterative_sum(values) == 15
    assert recursive_sum([]) == 0
    print("small recursive and iterative results ->", recursive_sum(values))
    print("current interpreter recursion limit ->", sys.getrecursionlimit())
    try:
        recursive_sum(list(range(9)))
    except ValueError as error:
        print("explicit experiment rejection ->", type(error).__name__)
    else:
        raise AssertionError("the experiment budget must reject nine items")
    assert iterative_sum(list(range(9))) == 36
    print("This ValueError is our budget contract, not a measured RecursionError.")
    print("A terminating recursive algorithm can still exceed interpreter depth.")
    print("No recursion limit is changed; no deep-recursion stress run is made.")


def clean_stream(texts):
    for text in texts:
        cleaned = text.strip()
        if cleaned:
            yield cleaned


def demo_generator_reuse():
    section("4. A new wrapper does not reset an exhausted upstream")
    texts = (" Start ", " ", " Quit ")
    stream = clean_stream(texts)
    assert list(stream) == ["Start", "Quit"]
    assert list(stream) == []
    upstream = iter(texts)
    assert list(clean_stream(upstream)) == ["Start", "Quit"]
    assert list(clean_stream(upstream)) == []
    assert list(clean_stream(texts)) == ["Start", "Quit"]
    print("reuse stream -> []; wrap exhausted upstream -> []")
    print("fresh call over replayable tuple ->", list(clean_stream(texts)))
    print("Each repeated logical workload must obtain its required fresh state.")


def declared_text(value: str) -> str:
    return value


def checked_text(value: str) -> str:
    if not isinstance(value, str):
        raise TypeError("value must be a string")
    return value


def demo_annotations():
    section("5. An annotation is not an automatic runtime check")
    assert declared_text(42) == 42
    assert checked_text("Start") == "Start"
    try:
        checked_text(42)
    except TypeError as error:
        print("explicit validation ->", type(error).__name__)
    else:
        raise AssertionError("checked_text must reject a non-string")
    print("annotated function accepted ->", declared_text(42))
    print("The explicit check enforces this one contract, not all type hints.")


def normalize_key(text):
    return text.strip().casefold()


def run_steps(value, steps):
    for step in steps:
        value = step(value)
    return value


def demo_abstraction():
    section("6. Generality must earn its configuration and contract cost")
    inputs = (" MENU.Start ", "", " Dialog.QUIT ")
    steps = (str.strip, str.casefold)
    direct = [normalize_key(text) for text in inputs]
    configured = [run_steps(text, steps) for text in inputs]
    assert direct == configured == ["menu.start", "", "dialog.quit"]
    wrong_configuration = (str.strip, str.upper)
    assert run_steps(inputs[0], wrong_configuration) != direct[0]
    print("direct and configured results ->", direct)
    print("Wrong configuration can violate the normalization contract.")
    print("For one fixed rule the direct function has fewer configuration choices.")
    print("Reusable composition needs real callers and a stable shared contract.")
    print("Equal finite results do not prove all semantics or a speed advantage.")


def main():
    demo_defaults()
    demo_closures()
    demo_recursion()
    demo_generator_reuse()
    demo_annotations()
    demo_abstraction()
    print("OK: six finite function-pitfall regressions; no benchmark claims")


if __name__ == "__main__":
    main()
