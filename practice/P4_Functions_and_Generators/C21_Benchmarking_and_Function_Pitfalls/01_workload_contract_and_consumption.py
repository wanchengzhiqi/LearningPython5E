"""Fix the workload contract before measuring eager and lazy code.

Synthetic finite records only. This script collects semantic evidence, not
timings. Valid records have string key/text and a list of string tags.
"""


def section(title):
    print("\n" + "=" * 72)
    print(title)
    print("=" * 72)


def normalize(row):
    if not isinstance(row["key"], str) or not isinstance(row["text"], str):
        raise TypeError("key and text must be strings")
    return {
        "key": row["key"].strip().casefold(),
        "text": row["text"].strip(),
        "tags": list(row["tags"]),
    }


def stream_rows(rows):
    for row in rows:
        cleaned = normalize(row)
        if cleaned["text"]:
            yield cleaned


def eager_rows(rows):
    result = []
    for row in rows:
        cleaned = normalize(row)
        if cleaned["text"]:
            result.append(cleaned)
    return result


def observed_source(rows, events):
    for index, row in enumerate(rows):
        events.append(("read", index))
        yield row


def main():
    rows = [
        {"key": " Menu.Start ", "text": " Start ", "tags": ["ui"]},
        {"key": " Empty ", "text": "  ", "tags": []},
        {"key": " Menu.Quit ", "text": " Quit ", "tags": ["ui"]},
    ]
    expected = [
        {"key": "menu.start", "text": "Start", "tags": ["ui"]},
        {"key": "menu.quit", "text": "Quit", "tags": ["ui"]},
    ]

    section("1. Full export: same order, values, filtering, and ownership")
    eager = eager_rows(rows)
    streamed = list(stream_rows(rows))
    assert eager == streamed == expected
    assert eager_rows([]) == list(stream_rows([])) == []
    assert eager_rows([rows[1]]) == list(stream_rows([rows[1]])) == []
    for result in (eager, streamed):
        assert result[0] is not rows[0]
        assert result[0]["tags"] is not rows[0]["tags"]
        result[0]["tags"].append("reviewed")
    assert rows[0]["tags"] == ["ui"]
    assert rows[0]["key"] == " Menu.Start "
    print("full export ->", expected)
    print("New dict and tags list; immutable strings may still be shared.")

    section("2. Creation, first item, and full consumption are different tasks")
    events = []
    pending = stream_rows(observed_source(rows, events))
    assert events == []
    print("after creation ->", tuple(events))
    first = next(pending)
    assert first == expected[0] and events == [("read", 0)]
    print("after first item ->", tuple(events))
    tail = list(pending)
    assert [first] + tail == expected
    assert events == [("read", 0), ("read", 1), ("read", 2)]
    assert list(pending) == []
    print("after full export ->", tuple(events))
    print("A full-export benchmark must create AND consume a fresh stream.")

    section("3. New wrapper does not rewind an exhausted upstream")
    upstream = iter(rows)
    assert list(stream_rows(upstream)) == expected
    assert list(stream_rows(upstream)) == []
    assert list(stream_rows(iter(rows))) == expected
    print("Recreate the needed source state for EACH logical export.")

    section("4. Equal valid results do not imply equal failure delivery")
    invalid = [rows[0], {"key": "bad", "text": 7, "tags": []}, rows[2]]
    eager_events = []
    result = "old"
    try:
        result = eager_rows(observed_source(invalid, eager_events))
    except TypeError:
        pass
    else:
        raise AssertionError("the invalid second row must fail")
    assert result == "old" and eager_events == [("read", 0), ("read", 1)]

    lazy_events = []
    delivered = []
    try:
        for item in stream_rows(observed_source(invalid, lazy_events)):
            delivered.append(item)
    except TypeError:
        pass
    else:
        raise AssertionError("consuming the invalid second row must fail")
    assert delivered == [expected[0]]
    assert lazy_events == eager_events
    print("eager caller binding ->", result, "; lazy delivered ->", delivered)
    print("Prior reads remain; a failed assignment is not rollback.")

    section("5. Measurement plan, without timing this instrumented example")
    print("Input: stable finite records; output: complete ordered list.")
    print("Include: fresh iteration, normalization, copies, full materialization.")
    print("Exclude: fixture construction, correctness assertions, events, stdout.")
    print("If the task is first-item latency, define a separate comparison.")
    print("These assertions prove finite semantics, not speed or memory use.")
    print("OK: workload, consumption, ownership, and failure boundaries")


if __name__ == "__main__":
    main()
