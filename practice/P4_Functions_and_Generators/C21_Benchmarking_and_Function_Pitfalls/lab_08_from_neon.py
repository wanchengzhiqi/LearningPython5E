import annotationlib
import sys

assert sys.version_info[:2] == (3, 14), f"请在 Python 3.14 运行，当前: {sys.version}"


def normalize_count_raw(text: str, count: int) -> str:
    return text.strip().lower() * count


# 1. 验证原函数行为：True 按 1 重复，-2 静默返回空字符串
res_bool = normalize_count_raw(" A ", True)
res_neg = normalize_count_raw(" A ", -2)
print("1. 原函数输出 repr:", repr(res_bool), "|", repr(res_neg))
assert res_bool == "a"
assert res_neg == ""

# 2. 验证语言事实：bool 是 int 的子类；Python 3.14 注解仅作元数据存储
assert issubclass(bool, int) is True
assert isinstance(True, int) is True
anns = annotationlib.get_annotations(normalize_count_raw)
print("2. 通过 Python 3.14 annotationlib 读取的注解元数据:", anns)
assert anns == {"text": str, "count": int, "return": str}


# 3. 最小运行时校验版
def normalize_count_checked(text: str, count: int) -> str:
    if isinstance(count, bool) or not isinstance(count, int):
        raise TypeError("count must be an int (bool is not allowed)")
    if count <= 0:
        raise ValueError("count must be a positive integer")
    return text.strip().lower() * count


# 4. 边界测试矩阵：覆盖合法值、bool、其他非 int、零与负数
assert normalize_count_checked(" A ", 3) == "aaa"

for bad_type_val in (True, False, "2", 1.5, None):
    try:
        normalize_count_checked(" A ", bad_type_val)
    except TypeError:
        pass
    else:
        raise AssertionError(f"预期抛出 TypeError，却放行了: {bad_type_val!r}")

for bad_range_val in (0, -1, -2):
    try:
        normalize_count_checked(" A ", bad_range_val)
    except ValueError:
        pass
    else:
        raise AssertionError(f"预期抛出 ValueError，却放行了: {bad_range_val!r}")

print("3. 最小运行时校验矩阵（合法 / TypeError / ValueError）全部通过")
