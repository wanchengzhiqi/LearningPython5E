"""Finite P4 contract review and a reproducible benchmark report.

Run with .venv-py314/Scripts/python.exe -X utf8 and this file's path.
Only synthetic memory data and stdout are used. This is not a capstone.
"""

from copy import deepcopy
import gc
import json
import platform
from statistics import median
import sys
import timeit


def normalize(row):
    """Validate one row, then return a fresh record or None for blank text.

    Contract: ordinary dicts with key/text strings and a list of string tags.
    Extra fields are ignored. Missing fields raise KeyError; wrong field
    types raise TypeError. No input mutation, logging, I/O, or deduplication.
    """
    key, text, tags = row["key"], row["text"], row["tags"]
    if not isinstance(key, str) or not isinstance(text, str):
        raise TypeError("key and text must be strings")
    if not isinstance(tags, list) or any(not isinstance(t, str) for t in tags):
        raise TypeError("tags must be a list of strings")
    clean_text = text.strip()
    if not clean_text:
        return None
    return {"key": key.strip().casefold(), "text": clean_text, "tags": list(tags)}


def collect_loop(rows):
    result = []
    for row in rows:
        item = normalize(row)
        if item is not None:
            result.append(item)
    return result


def collect_comprehension(rows):
    # The inner generator invokes normalize exactly once per source row.
    return [item for item in (normalize(row) for row in rows)
            if item is not None]


def stream_normalized(rows):
    for row in rows:
        item = normalize(row)
        if item is not None:
            yield item


def collect_generator(rows):
    # The benchmark times this complete list-returning API, not creation alone.
    return list(stream_normalized(rows))


SCHEMES = (
    ("loop", collect_loop),
    ("comprehension_with_inner_generator", collect_comprehension),
    ("list_of_generator_function", collect_generator),
)


def verify_contract():
    """Check literal expectations and ownership before any timing."""
    sample = [
        {"key": " MENU.Start ", "text": " Start ", "tags": ["ui"]},
        {"key": " MENU.Empty ", "text": " \t ", "tags": []},
        {"key": " MENU.Start ", "text": " Continue ", "tags": ["ui", "review"]},
    ]
    expected = [
        {"key": "menu.start", "text": "Start", "tags": ["ui"]},
        {"key": "menu.start", "text": "Continue", "tags": ["ui", "review"]},
    ]
    for name, scheme in SCHEMES:
        rows = deepcopy(sample)
        first = scheme(rows)
        second = scheme(rows)
        assert first == expected and second == expected, name
        assert first is not second and first[0] is not second[0], name
        assert first[0] is not rows[0], name
        assert first[0]["tags"] is not rows[0]["tags"], name
        assert first[0]["tags"] is not second[0]["tags"], name
        first[0]["tags"].append("output-only")
        first[0]["text"] = "changed"
        assert rows == sample and second == expected, name
        assert scheme([]) == [], name
        assert scheme([sample[1]]) == [], name

        # These APIs fully consume before returning. Failure prevents result
        # assignment; it does not establish rollback for arbitrary iterables.
        for bad_row, error_type in (
            ({"key": "bad", "text": 7, "tags": []}, TypeError),
            ({"key": "bad", "text": "", "tags": [7]}, TypeError),
            ({"key": "bad", "text": "missing tags"}, KeyError),
        ):
            invalid = [sample[0], bad_row, sample[2]]
            before = deepcopy(invalid)
            result = "old binding"
            try:
                result = scheme(invalid)
            except error_type:
                pass
            else:
                raise AssertionError((name, "expected failure", error_type))
            assert result == "old binding" and invalid == before, name

    return {
        "status": "passed",
        "literal_oracle": expected,
        "cases": [
            "order, duplicate keys, whitespace normalization, blank filtering",
            "empty and all-blank input",
            "fresh list/dicts/tag lists on every call; input remains unchanged",
            "invalid second row: TypeError/KeyError and old caller binding",
            "invalid tags checked even when text is blank",
        ],
        "limits": [
            "Finite examples support the stated ordinary-list contract only.",
            "Copied tag lists contain strings; no arbitrary deep-copy claim.",
            "Internal generator startup/partial delivery differs from list APIs.",
            "No rollback guarantee for external iterators or external effects.",
        ],
    }


def make_rows(size):
    return [
        {"key": f" Menu.Item.{i % 17} ",
         "text": "   " if i % 5 == 0 else f" Label {i} ",
         "tags": ["ui", "synthetic"]}
        for i in range(size)
    ]


def main():
    evidence = verify_contract()
    size, number, repeat, warmup_calls = 256, 100, 5, 2
    rows = make_rows(size)
    baseline = deepcopy(rows)
    expected = collect_loop(rows)
    results = []

    for name, scheme in SCHEMES:
        # Capturing the selected function avoids depending on a loop name
        # when the callable is executed. Source rows stay read-only.
        run_once = lambda fn=scheme: fn(rows)
        for _ in range(warmup_calls):
            assert run_once() == expected
        timer = timeit.Timer(run_once)
        raw_seconds = timer.repeat(repeat=repeat, number=number)
        assert rows == baseline and run_once() == expected
        per_call_us = [seconds / number * 1_000_000 for seconds in raw_seconds]
        results.append({
            "scheme": name,
            "raw_seconds_per_batch": raw_seconds,
            "microseconds_per_complete_call": per_call_us,
            "minimum_us_per_call": min(per_call_us),
            "median_us_per_call": median(per_call_us),
        })

    report = {
        "experiment": "C21 finite P4 contract review; not a capstone",
        "environment": {
            "sys.version": sys.version,
            "sys.executable": sys.executable,
            "platform": platform.platform(),
            "implementation": platform.python_implementation(),
            "gc_enabled_outside_timeit": gc.isenabled(),
        },
        "workload": {
            "input_rows": size,
            "output_rows": len(expected),
            "source": "deterministic synthetic list; same source reused read-only",
            "contract": [
                "Validate every visited row, including blank-text rows.",
                "Strip/casefold key; strip text; filter blank text; keep order/duplicates.",
                "Return a fresh list of fresh dicts and fresh tag lists.",
                "Fully consume all rows on success; no input mutation or I/O.",
            ],
            "comparison": "Three assembly forms using the same normalize function.",
        },
        "measurement": {
            "timer": "timeit.Timer callable, default perf_counter",
            "number_calls_per_batch": number,
            "repeat_batches": repeat,
            "timed_calls_per_scheme": number * repeat,
            "explicit_warmup_calls_per_scheme": warmup_calls,
            "warmup_policy": "Untimed; does not guarantee stable CPU/cache conditions.",
            "scheme_order": [name for name, _ in SCHEMES],
            "gc_policy": "timeit disables cyclic GC during timing, then restores it.",
            "included": [
                "callable wrapper/function calls and per-call iteration state",
                "per-row checks, normalization, filtering, copying tag lists",
                "complete generator consumption and output list/dict creation",
                "discard of returned result inside timeit's callable loop",
            ],
            "excluded": [
                "source construction, baseline copy, correctness checks",
                "explicit warmup, report assembly, JSON serialization, printing",
            ],
            "state_policy": "Fresh output and required iterators inside every call.",
            "unit": "Raw batch seconds / number = seconds per full 256-row call.",
        },
        "correctness": evidence,
        "results": results,
        "interpretation": [
            "Minimum and median describe these repeats; neither is a universal speed.",
            "They summarize batch averages (batch seconds / number), not individual-call latency distributions.",
            "Compare only this workload, output contract, build, and measurement scope.",
            "Shared normalization work is included; this is not a pure syntax contest.",
            "Fixed order, short batches and background activity can affect results.",
            "If a complete list is required, favor clarity unless relevant repeated",
            "measurements justify a change. Streaming-first consumers need another contract.",
        ],
        "not_proven": [
            "Production project throughput, database/GUI performance, or memory usage",
            "Statistical significance, cold-process startup, or all input distributions",
            "Learner mastery, P4 closeout, or completion of any project gate",
        ],
        "status": "OK: contract checks and bounded measurement completed",
    }
    print(json.dumps(report, ensure_ascii=True, indent=2))


if __name__ == "__main__":
    main()
