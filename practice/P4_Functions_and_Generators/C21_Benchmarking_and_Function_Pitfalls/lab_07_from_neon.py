import sys

assert sys.version_info[:2] == (3, 14), f"请在 Python 3.14 运行，当前: {sys.version}"


def prepare(record):
    result = record.copy()
    result["tags"].append("checked")
    result["text"] = "Start"
    return result


# 1. 复现原题并核验 4 个输出与引用槽位语义
row = {"text": " Start ", "tags": ["menu"]}
origin_text_ref = row["text"]
origin_tags_ref = row["tags"]

output = prepare(row)
print("1. 原题四个输出:")
print("  row:", row)
print("  output:", output)
print("  row is output:", row is output)
print("  row['tags'] is output['tags']:", row["tags"] is output["tags"])

# 语义核验：原字典的键和引用槽位确实未变，但 L1 内容已被原地改写
assert set(row.keys()) == {"text", "tags"}
assert row["text"] is origin_text_ref
assert row["tags"] is origin_tags_ref
assert row["tags"] == ["menu", "checked"]


# 2. 有针对性的最小复制（仅复制顶层 dict 与 tags 一层 list）
def prepare_minimal(record):
    result = record.copy()
    result["tags"] = [*record["tags"], "checked"]
    result["text"] = "Start"
    return result


clean_row = {"text": " Start ", "tags": ["menu"]}
clean_output = prepare_minimal(clean_row)

assert clean_row == {"text": " Start ", "tags": ["menu"]}
assert clean_output == {"text": "Start", "tags": ["menu", "checked"]}
assert clean_row is not clean_output
assert clean_row["tags"] is not clean_output["tags"]

# 后续修改输出中的 tags，也绝不会反向污染原记录
clean_output["tags"].append("exported")
assert clean_row["tags"] == ["menu"]
print("2. 最小复制隔离验证通过 | clean_row:", clean_row, "| clean_output:", clean_output)
