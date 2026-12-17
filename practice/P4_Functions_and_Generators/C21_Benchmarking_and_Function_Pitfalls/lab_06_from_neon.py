import copy
import sys

assert sys.version_info[:2] == (3, 14), f"请在 Python 3.14 运行，当前: {sys.version}"


def make_reader(values):
    return lambda saved=values: list(saved)


# 1. 复现原题并验证对象引用与重新绑定的边界
data = [1, 2]
origin_ref = data  # 保留指向原始列表 L1 的引用用于语义验证
reader = make_reader(data)

assert reader.__defaults__[0] is origin_ref  # 默认参数持有 L1 的引用

data.append(3)  # 原地修改 L1
assert reader.__defaults__[0] == [1, 2, 3]

data = [9]  # 名字重新绑定到新列表 L2
assert data is not origin_ref
assert reader.__defaults__[0] is origin_ref  # 默认参数依然指向 L1

out = reader()
print("1. 原题预测输出:", out)
assert out == [1, 2, 3]
assert out is not reader.__defaults__[0]  # 返回的是新列表对象

# 修改返回列表的顶层结构，不会影响默认参数引用的 L1
out.append(999)
assert reader() == [1, 2, 3]
print("2. 顶层浅拷贝隔离验证通过:", reader())

# 3. 工程边界演示：嵌套可变对象（如 JSON/配置字典）的浅拷贝穿透风险
cfg_rows = [{"key": "ui.start", "text": "Start"}]
shallow_reader = make_reader(cfg_rows)

returned_rows = shallow_reader()
returned_rows[0]["text"] = "CORRUPTED"  # 穿透污染内部元素！
assert shallow_reader()[0]["text"] == "CORRUPTED"
print("3. 浅拷贝嵌套字典穿透验证（风险点）:", shallow_reader())


# 4. 工程修复：创建与读取均做深拷贝（或在契约层改用不可变 tuple + frozen dataclass）
def make_safe_reader(values):
    snapshot = copy.deepcopy(values)
    return lambda: copy.deepcopy(snapshot)


safe_rows = [{"key": "ui.start", "text": "Start"}]
safe_reader = make_safe_reader(safe_rows)
safe_rows[0]["text"] = "EXTERNAL_CHANGE"
safe_out = safe_reader()
safe_out[0]["text"] = "CALLER_CHANGE"
assert safe_reader() == [{"key": "ui.start", "text": "Start"}]
print("4. 防御式深拷贝隔离验证通过:", safe_reader())
