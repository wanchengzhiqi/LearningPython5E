from dataclasses import dataclass


@dataclass(frozen=True)
class CleanReport:
    records: list[tuple[str, str]]
    disabled_count: int
    empty_warning_keys: list[str]


RAW_LOCALIZATION_ROWS = (
    ("ui.start", " Start Game ", True),
    ("ui.debug_menu", " Debug ", False),
    ("ui.broken_label", "   ", True),  # 脏数据：启用但内容全为空白
    ("ui.exit", " Exit ", True),
)


# 方案 A（反面教材）：为了保留列表推导式，强行用副作用列表和复杂表达式满足业务契约
def clean_via_complex_comp(rows) -> CleanReport:
    disabled = 0
    warnings: list[str] = []

    def _side_effect_filter(row) -> bool:
        nonlocal disabled
        key, text, enabled = row
        if not enabled:
            disabled += 1
            return False
        if not text.strip():
            warnings.append(key)
            return False
        return True

    records = [
        (r[0], r[1].strip().lower())
        for r in rows
        if _side_effect_filter(r)
    ]
    return CleanReport(records, disabled, warnings)


# 方案 B（推荐工程实践）：用显式 for 循环直白对应业务契约的每个分支
def clean_via_explicit_for(rows) -> CleanReport:
    records: list[tuple[str, str]] = []
    disabled_count = 0
    empty_warning_keys: list[str] = []

    for key, text, enabled in rows:
        if not enabled:
            disabled_count += 1
            continue

        cleaned_text = text.strip().lower()
        if not cleaned_text:
            empty_warning_keys.append(key)
            continue

        records.append((key, cleaned_text))

    return CleanReport(records, disabled_count, empty_warning_keys)


report_a = clean_via_complex_comp(RAW_LOCALIZATION_ROWS)
report_b = clean_via_explicit_for(RAW_LOCALIZATION_ROWS)

assert report_a == report_b
print("契约核验通过，清洗结果:", report_b.records)
print("禁用条数:", report_b.disabled_count)
print("告警键名:", report_b.empty_warning_keys)
