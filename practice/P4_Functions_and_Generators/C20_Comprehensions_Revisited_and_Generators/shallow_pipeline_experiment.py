import sys

print("sys.version   :", sys.version.replace("\n", " | "))
print("sys.executable:", sys.executable)
print()

# ---------- 原题 ----------
rows = [
    {"key": " Menu.Start ", "text": " Start ", "tags": ["ui"]},
    {"key": " Menu.Empty ", "text": "  ", "tags": []},
    {"key": " Menu.Quit ", "text": " Quit ", "tags": ["ui"]},
]


def normalize(records, events):
    for record in records:
        events.append(("read", record["key"]))
        if not isinstance(record["key"], str) or not isinstance(record["text"], str):
            raise TypeError("key and text must be strings")
        key = record["key"].strip().casefold()
        events.append(("clean", key))
        yield {
            "key": key,
            "text": record["text"].strip(),
            "tags": record["tags"],  # 注意：引用传递，没有拷贝！
        }


def nonblank(records, events):
    for record in records:
        events.append(("filter", record["key"]))
        if record["text"]:
            yield record


def streaming(records, events):
    return nonblank(normalize(records, events), events)


def materialized(records, events):
    cleaned = list(normalize(records, events))
    return list(nonblank(cleaned, events))


stream_events = []
stream = streaming(rows, stream_events)
streamed = list(stream)

eager_events = []
eager = materialized(rows, eager_events)

print("A) 身份检查：")
print("   streamed[0] is rows[0]          :", streamed[0] is rows[0])
print("   streamed[0] is eager[0]         :", streamed[0] is eager[0])
print("   streamed[0]['tags'] is rows[0]['tags']:", streamed[0]["tags"] is rows[0]["tags"])
print("   eager[0]['tags'] is rows[0]['tags']   :", eager[0]["tags"] is rows[0]["tags"])
print("   len(streamed), len(eager)       :", len(streamed), len(eager))
print()

streamed[0]["text"] = "Play"
streamed[0]["tags"].append("reviewed")

print("B) 修改后各对象：")
print("   streamed[0]:", streamed[0])
print("   rows[0]    :", rows[0])
print("   eager[0]   :", eager[0])
print()
print("C) 答案：")
print("   rows[0]['text'] :", repr(rows[0]["text"]))
print("   rows[0]['tags'] :", rows[0]["tags"])
print("   eager[0]['text']:", repr(eager[0]["text"]))
print("   eager[0]['tags']:", eager[0]["tags"])
print()

# ---------- 旁证1：完整解耦需要显式拷贝 tags ----------
import copy

row_copy = copy.deepcopy(rows[0])
print("D) deepcopy 后 tags 独立:", row_copy["tags"] is rows[0]["tags"])
print()


# ---------- 旁证2：浅拷贝修复版 ----------
def normalize_safe(records, events):
    for record in records:
        yield {
            "key": record["key"].strip().casefold(),
            "text": record["text"].strip(),
            "tags": list(record["tags"]),  # 显式拷贝
        }


safe = list(normalize_safe(rows, []))
safe[0]["tags"].append("safe-only")
print("E) 显式 list() 拷贝后：")
print("   rows[0]['tags'] =", rows[0]["tags"])
print("   safe[0]['tags'] =", safe[0]["tags"])
