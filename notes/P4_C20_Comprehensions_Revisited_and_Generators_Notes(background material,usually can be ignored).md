# P4 / C20 — Comprehensions Revisited and Generators

**LearningPython 完整章节知识档案 · Python 3.14.5 语义基线**

| 档案项目 | 已确认状态 |
|---|---|
| 目标会话 | `P4_C20_Comprehensions_Revisited_and_Generators` |
| 章节 | `P4_Functions_and_Generators / C20_Comprehensions_Revisited_and_Generators` |
| 教材 | *Learning Python, 5th Edition*；遇到旧版本表述，以本档案核对的 Python 3.14.5 规则为准 |
| 正式测验 | **100/100，11/11 题正确，无扣分、无强制补救** |
| 最终状态 | **C20：CLOSED；P4：尚未收束** |
| 历史覆盖 | C20-1—C20-22 原始正文全部取得；正式卷发布、提交、批改、最终收束和备份详答交付记录均取得 |
| 归档日期 | 2026-10-23 |
| 本次运行环境 | **CPython 3.12.14**；没有在用户的 `.venv-py314` 中运行 |
| 规范核验 | Python 官方 CPython 仓库 **`v3.14.5` 标签文档**；不把滚动更新的 `/3.14/` 页面当作固定补丁版本 |

本档案依据公开会话原始数据和本次六份附件重组，不是仅根据历史摘要编写。可恢复的公开主线去除重复分段后为 **54 则实质对话：27 则用户消息、27 则完整助手回复**；另有 26 条可读进度文字。可读主线起于 **2026-10-02 17:55:28 +08:00**，止于 **2026-10-23 20:00:29 +08:00**。这些数字描述当前分享中可恢复的内容，不证明未分享分支、被删除消息或脱敏工具输出也已取得。完整审计见附录 D。

本次只交付本章知识归档，不改变原批改文件，不重新评分，不开启 C21，不把后期工程扩展转成新增必修任务。

### 阅读与证据约定

- **原始会话**：用 `C20-n / Mxxx` 定位已读取的教学正文；`Mxxx` 是本次采集编号，不是课程自带题号。
- **原始附件**：启动模板、正式批改卷、备份详答卷和两份脚本。正式批改卷保留题干、用户作答、批注；备份卷保留题干与助手详答。
- **正式验收**：仅指正式答卷及批改、最终收束记录。教学演示、可选题和助手完成的备份卷均不等于新的用户独立成绩。
- **官方资料**：标记 `O1—O6`，在第 16 节列出固定版本来源。中文说明为归档转述，不是官方原文引句。
- **归档重建/补充实验**：为集中解释机制而新组织的代码或核验；不会冒充历史原代码。原代码的提取与重跑另行标明。
- **证据不足**：保留缺口及影响。没有看到用户错误的地方，不写成“用户曾误解”。

建议首次按 0—12 节阅读建立完整模型；隔几个月复习时先看第 15 节，再到对应代码轨迹；追查成绩、历史纠偏和文件身份时看第 13、14、16 节及附录 D。

### 目录

1. [0. Chapter Map](#chapter-0)
2. [1. Unified Iteration Model](#chapter-1)
3. [2. Generator Function and Generator Object](#chapter-2)
4. [3. Yield, Suspension and Resumption](#chapter-3)
5. [4. Termination and StopIteration](#chapter-4)
6. [5. List, Set and Dict Comprehensions](#chapter-5)
7. [6. Generator Expressions](#chapter-6)
8. [7. Consumer Behavior](#chapter-7)
9. [8. Yield From](#chapter-8)
10. [9. Choosing Python Constructs](#chapter-9)
11. [10. State Ownership and Data References](#chapter-10)
12. [11. Localization Streaming Pipeline](#chapter-11)
13. [12. Audit and Publication Contracts](#chapter-12)
14. [13. Important Misconceptions and Corrections](#chapter-13)
15. [14. Formal Stage Quiz Review](#chapter-14)
16. [15. C20 Final Mental Model](#chapter-15)
17. [16. Artifacts and Source Index](#chapter-16)
18. [Appendix A. Execution Timelines](#appendix-a)
19. [Appendix B. Object and Reference Diagrams](#appendix-b)
20. [Appendix C. Python 3.14.5 Notes](#appendix-c)
21. [Appendix D. Source Coverage and Evidence Limitations](#appendix-d)
22. [Appendix E. 两份工程脚本原文](#appendix-e)
23. [Appendix F. 备份 F1 完整断言](#appendix-f)

<a id="chapter-0"></a>
## 0. Chapter Map

### 0.1 章节在学习路线中的位置

C20 是 P4 的 **normal 章节**，承接已收束的 C19；下一章 C21 才是 P4 的 **PART closer**。本章完成不能推出 P4 已完成。原始依据为启动模板、C20-22/M062 和最终收束 M074。

| 前置或后继 | 本章承接的模型 | 边界 |
|---|---|---|
| C14 | iterable、iterator、一次性游标与消费 | C20 用生成器恢复同一迭代协议，不重新开一套协议 |
| C16—C19 | 函数调用、实参绑定、作用域、返回值、函数对象和引用关系 | 这些基础用于解释生成器的延迟执行与共享状态；不重讲之前整章 |
| C20 | 推导式与生成器的时间线、作用域、消费、异常和有限工程合同 | 本档案的主体 |
| C21 | 后续 Benchmarking and Function Pitfalls，承担 P4 收束 | 本档案只记录交接，不开展性能测量或 P4 综合验收 |

用户在首条原始消息明确要求后续 Python 主线按 **Python 3.14.5 / `.venv-py314`** 分析。启动模板记录的日常环境为 Windows 11、PyCharm 2023.3.5，项目根目录 `D:\MySoftwareDownload\PythonPractice\LearningPython5E`。这是学习环境记录，不是本次归档实际运行环境。

### 0.2 原定六项必学核心与验收证据

| 核心 | 必须能解释的行为 | 教学证据 | 正式卷主要证据 |
|---|---|---|---|
| ① 三类对象与启动 | 函数、生成器对象、产出对象；实参求值/匹配与函数体执行分离 | C20-1、2 | Q01 |
| ② 暂停恢复与状态 | 每次调用的局部状态独立；引用对象仍可共享；重绑不等于原地修改 | C20-1、2 | Q01、Q02、Q11 |
| ③ 结束模型 | `yield`、`return`、自然末尾、`StopIteration.value`、耗尽重试、错误逸出 | C20-3 | Q03、Q10 |
| ④ 推导式与生成器表达式 | 子句顺序、作用域、最左侧来源、名字读取、消费者与函数对照 | C20-4—10 | Q04—Q07 |
| ⑤ 最小委托 | `yield from` 逐项委托、空子段、子结束后外层恢复 | C20-11 | Q08 |
| ⑥ 有限工程选择 | 流式/物化、复遍历、共享上游、空输入、部分消费、失败和所有权 | C20-12—21 | Q09—Q11 |

C20-22 的“6/6 已覆盖”是**教学覆盖审查**；随后正式卷的 100/100 才提供独立作答的验收证据。最后 M074 才将章节状态从 OPEN 更新为 CLOSED。不能让三个不同事件合成一次提前发生的“通过”。

### 0.3 历史推进骨架

| 阶段 | 实际内容 | 在最终模型中的作用 |
|---|---|---|
| C20-1—3 | 对象、暂停、终止 | 固定生成器执行主干 |
| C20-4—6 | 容器推导式、作用域、`map`/`filter` 与循环 | 区分结果结构和计算过程 |
| C20-7—10 | genexpr、外部名字、消费者、generator function 对照 | 固定立即/延迟求值边界 |
| C20-11 | 最小 `yield from` | 恢复内外两层执行位置 |
| C20-12—15 | 本地化管线、共享源、对象所有权、综合轨迹 | 将语言行为放入接口合同 |
| C20-16—18 | 证据强度、报告状态、发布边界 | 区分观察、完成、合格和发布 |
| C20-19—21 | 端到端回归、manifest 修订、保证边界反例 | 保留 F/G 缺口及修订后的有限保证 |
| C20-22 | 六项核心对齐，限定正式考试范围 | 防止工程案例无限扩大完成分母 |
| 正式验收及其后 | 11 题正式卷、批改、CLOSED、备份详答 | 固定历史成绩与补充材料身份 |

高级 `send()`/`throw()`/`close()` 传播协议、异步生成器、frame 内省、数据库事务、并发发布和性能结论，均不作为本章新增必修内容。正文遇到相关词，只划边界，不展开下一章教学。

<a id="chapter-1"></a>
## 1. Unified Iteration Model

### 1.1 先问“对象是什么”，再问“谁推进了它”

依据：C20-1、C20-7、C20-9；官方 O1、O2、O5。

| 对象角色 | 核心协议/行为 | 本章例子 | 不能据此推出 |
|---|---|---|---|
| iterable | 可由 `iter(x)` 取得 iterator | list、tuple、generator object | 每次 `iter(x)` 都给独立游标 |
| iterator | `next(it)` 请求下一项；结束以 `StopIteration` 表示；`iter(it) is it` | list iterator、`map`、`filter`、generator object | 一定由含 `yield` 的函数创建 |
| generator function | 函数体自身包含 `yield`/`yield from`，调用产生 generator object | `emit`、`normalize` | 函数名本身能像那个生成器对象一样被 `next()` 推进 |
| generator object | 保存一次生成器执行的状态，是 iterator | `g = emit(...)` | 会自动复制输入或在耗尽后重放 |
| yielded object | 本次成功推进交给消费者的对象 | int、tuple、dict、`None` | 一定是新建对象或不可变对象 |

`iter(list_obj)` 通常产生新的 list iterator；`iter(existing_iterator)` 返回同一游标。这是“重新取得 iterator”和“重新获得原始输入”之间最常见的断层。

```python
# 归档重建：只隔离容器与 iterator 身份
rows = ["A", "B"]
i = iter(rows)
j = iter(rows)
print(i is j, iter(i) is i)
print(next(i), next(j), list(i), list(i))
```

```text
False True
A A ['B'] []
```

两个独立游标能各自读到 A；它们仍然读取同一个 list 中的对象。若输入本来是一次性 iterator，外面再加一层 `iter()` 不会出现两个起点。

### 1.2 一次推进的三种结局

```mermaid
flowchart TD
    N["消费者请求下一项"] --> R["启动或恢复生成器"]
    R --> Y["到达 yield"]
    R --> E["return 或自然末尾"]
    R --> X["未处理异常逸出"]
    Y --> P["交付对象并暂停"]
    P --> N
    E --> S["StopIteration；本次执行结束"]
    X --> F["异常交给消费者；本生成器终止"]
```

这里的“未处理异常”指异常真正离开生成器边界；生成器内部自行捕获、恢复的异常不必终止它。异常来自消费者自己的循环体时，也不能直接画成“生产者发生未处理异常”，见第 11 节。

### 1.3 用十个问题读任何一段本章代码

1. 哪些名字当前指向函数、iterator、普通容器或产出对象？
2. `def`、参数表达式、函数调用、推导式创建分别发生了什么？
3. 哪些名字已经绑定对象，哪些表达式还没有求值？
4. 此刻谁调用了 `next()`，直接调用还是由 `for`/`list`/`any` 间接调用？
5. 本次推进会过滤多少条、跨过多少个子段，才找到下一次 `yield`？
6. 返回时暂停在哪里？哪些 `yield` 后语句还没有执行？
7. 外部改变的是一个名字的绑定，还是某个共享对象的内容？
8. 本次是产出、正常结束还是异常？结果赋值完成了吗？
9. 已交付项、日志、计数、共享源游标和旧绑定分别留下了什么？
10. 这些观察能证明当前后缀完成、原始全集覆盖，还是仅证明某条分支走过？

这条分析链贯穿整个 C20，不用“惰性”一个词替代全部时间线。

<a id="chapter-2"></a>
## 2. Generator Function and Generator Object

### 2.1 `def`、调用、首次推进是三个时点

依据：C20-1/M003、C20-10/M021；正式 Q01；备份 A1、B1。

执行 `def` 语句建立函数对象并绑定函数名；在该函数自身的函数体中使用 `yield`，使它成为生成器函数。内部另一个嵌套函数含 `yield`，不会因此把外层函数也变成生成器函数。普通函数仅仅 `return (expr for ...)`，也仍是普通函数。

调用生成器函数时，调用方实参表达式照常求值，参数匹配照常发生。成功才取得 generator object。**延迟的是生成器函数体的执行，不是整条调用表达式。**

```python
# 归档重建：对应 C20-1 与备份 B1 的调用边界
events = []

def argument():
    events.append("argument")
    return {"key": "start"}

def produce(row, log):
    log.append(("body", row["key"]))
    yield row

g = "old"
try:
    g = produce(argument())          # 缺少 log 参数
except TypeError:
    events.append("call-error")

print(g, events)
g = produce(argument(), events)
print(events)
item = next(g)
print(item, events)
```

```text
old ['argument', 'call-error']
['argument', 'call-error', 'argument']
{'key': 'start'} ['argument', 'call-error', 'argument', ('body', 'start')]
```

第一条调用失败前，`argument()` 的副作用已经发生；没有成功把新生成器赋给 `g`，所以 `g` 保持 `'old'`。第二次调用参数齐全，创建成功，但直到 `next(g)` 才追加 body 事件。这里没有要求记忆 CPython 的 frame 内部布局。

### 2.2 原始 C20-1 完整实验：`emit`

以下为原始会话代码，未经语义改写。本次重跑输出与原始教学推导一致；运行版本说明见附录 C。

```python
events = []


def emit(records, prefix):
    events.append(("body-start", prefix))

    index = 0

    for raw in records:
        index += 1
        text = raw.strip()

        events.append(("before-yield", index, text))

        yield f"{prefix}.{text}"

        events.append(("after-yield", index))

    events.append(("body-end", index))

    return "done"


records = [" start ", " quit "]

g = emit(records, "ui")

print("A:", events)
print("B:", iter(g) is g)

print("C:", next(g))
print("D:", events)

print("E:", next(g))
print("F:", events)

try:
    next(g)
except StopIteration as exc:
    print("G:", type(exc).__name__, exc.value)

print("H:", events)
print("I:", list(g))
```

```text
A: []
B: True
C: ui.start
D: [('body-start', 'ui'), ('before-yield', 1, 'start')]
E: ui.quit
F: [('body-start', 'ui'), ('before-yield', 1, 'start'), ('after-yield', 1), ('before-yield', 2, 'quit')]
G: StopIteration done
H: [('body-start', 'ui'), ('before-yield', 1, 'start'), ('after-yield', 1), ('before-yield', 2, 'quit'), ('after-yield', 2), ('body-end', 2)]
I: []
```

| 时点 | `g` 的位置与局部状态 | 交付或终止 | 尚未执行 |
|---|---|---|---|
| `g = emit(...)` | 未启动；本次调用参数已对应对象 | generator object 绑定给 `g` | 所有函数体语句，包括 `index = 0` |
| `iter(g)` | 同一个对象、同一个状态 | 返回 `g` 自身 | 函数体仍未启动 |
| 第一次 `next(g)` | 启动，`index=1`、`text='start'`；暂停在第一次 yield | `'ui.start'` | `after-yield 1`、第二条处理 |
| 第二次 `next(g)` | 先执行 `after-yield 1`，再使 `index=2`、`text='quit'` | `'ui.quit'` | `after-yield 2`、`body-end`、return |
| 第三次 `next(g)` | 恢复，收尾，再执行 `return 'done'` | `StopIteration.value == 'done'` | 已无可恢复的后续函数体 |
| `list(g)` | 已结束 | `[]` | 不会重启或重做任何事件 |

`emit` 是函数；`g` 是执行状态所在的生成器对象；`'ui.start'` 是产出字符串。三者的身份与责任不同。

### 2.3 一次性不等于函数只能调用一次

同一个 `g` 不重放；再次 `emit(records, 'ui')` 则创建另一次执行。是否读到相同数据，还取决于 `records`：可重遍历 list、已耗尽 iterator、可变内容和来源工厂，给出的保证完全不同。

备份 A1 中两个 `records(source)` 生成器彼此不同，但两次 `yield row` 均可交付同一个源 dict。因此：`factory is records` 为真，`left is right` 为假，`iter(left) is left` 为真，`first is source` 为真。**执行实例独立和产出对象独立不能互相替代。**

<a id="chapter-3"></a>
## 3. Yield, Suspension and Resumption

### 3.1 暂停保存的是本次执行状态

依据：C20-2/M005；正式 Q02；官方 O1。

到达 `yield expression` 时，先求出表达式对象，把它交给消费者，再暂停本次执行。再次推进从暂停位置继续，不重新调用函数，不重新初始化已建立的局部变量。保留的局部绑定仍然是对象引用，不是那些对象的深拷贝。

```python
# 归档重建：集中表达 C20-2 的独立局部计数与共享计数
shared = {"seen": 0}

def stream(items, state):
    local_count = 0
    for item in items:
        local_count += 1
        state["seen"] += 1
        yield local_count, state["seen"], item

left = stream(["A", "B"], shared)
right = stream(["X", "Y"], shared)
print(next(left))
print(next(right))
print(next(left))
print(next(right))
print(shared)
```

```text
(1, 1, 'A')
(1, 2, 'X')
(2, 3, 'B')
(2, 4, 'Y')
{'seen': 4}
```

两个 `local_count` 分别从 0 走到 2；它们参数 `state` 都指向同一个 dict，所以共享计数累计到 4。产出的 tuple 中整数是当次读取的值对象，后来将 `state['seen']` 重绑到 4，不会让之前 tuple 中的 1 变成 4。

这里的“生成器保留局部状态”也不意味着可以用 `g.local_count` 访问局部变量；生成器对象的普通属性接口与函数局部命名空间不是同一概念，本章不依赖 frame 内省。

### 3.2 备份 B2：重绑、mutation 与未产出的最后一次计算

下面是原附件 B2 原题代码。这一题把三种对象关系放在同一条时间线上。

```python
def twice(label, record, events):
    count = 0
    while count < 2:
        count += 1
        events.append((label, "yield", count, record["text"]))
        yield record
        events.append((label, "resume", count, record["text"]))
        record = {
            "text": record["text"] + "!",
            "tags": record["tags"],
        }
    events.append((label, "end", count))

events = []
source = {"text": "Start", "tags": ["ui"]}
original = source
left = twice("L", source, events)
right = twice("R", source, events)

a = next(left)
a["text"] = "Begin"
source = {"text": "Detached", "tags": []}
b = next(right)
c = next(left)
c["tags"].append("reviewed")
checkpoint = tuple(events)  # 检查点 I

tail_left = list(left)       # 检查点 II
```

检查点 I：

```python
checkpoint == (
    ('L', 'yield', 1, 'Start'),
    ('R', 'yield', 1, 'Begin'),
    ('L', 'resume', 1, 'Begin'),
    ('L', 'yield', 2, 'Begin!'),
)

a is b is original                  # True
c is a                              # False
c['tags'] is original['tags']        # True
original == {'text': 'Begin', 'tags': ['ui', 'reviewed']}
source == {'text': 'Detached', 'tags': []}
c == {'text': 'Begin!', 'tags': ['ui', 'reviewed']}
```

先看对象：`a['text']='Begin'` 修改原 dict；随后 `source = ...` 只改变调用方名字，不改变两个生成器参数已经绑定的原 dict。R 首次启动时仍读原 dict，所以产出与 a 同一对象。L 恢复以后局部 `record = {...}` 才产生新外层 dict；新 dict 的 tags 又明确引用旧列表，所以从 c 追加标签会被 original、a、b 一起看到。

再看执行位置：`c = next(left)` 是 L 的第二次产出，L 仍未结束。`list(left)` 再恢复时新增：

```python
('L', 'resume', 2, 'Begin!')
('L', 'end', 2)
```

中间还创建过 text 为 `'Begin!!'` 的局部新 dict，但循环随后结束，没有第三次产出。故 `tail_left == []`，不意味着这次调用没有计算。R 没有被再次推进，仍停在第一次 yield。

事件元组里保存的 `'Start'`、`'Begin'` 等字符串不会随源 dict 槽位重绑而变化。若日志保存的是可变 dict 本身，观察效果又会不同；“记录过日志”不能自动等价于“取得深快照”。

### 3.3 四个不同的“独立”

| 所谓独立 | 必须检查的对象 | 本章常见反例 |
|---|---|---|
| 执行独立 | 是否不同 generator object | `left is not right` 仍可共享 source |
| 游标独立 | 是否不同上游 iterator | 两个包装器都引用同一个 `source=iter(rows)` |
| 产出容器独立 | 是否创建新 dict/list | `yield row` 原样交付源记录 |
| 嵌套内容独立 | 内层可变对象是否也隔离 | 新 dict 中 `tags` 或 `meta` 仍指向旧对象 |

暂停不会冻结以上任何可变对象；来源重绑与来源 mutation 要逐条引用路径分析。

<a id="chapter-4"></a>
## 4. Termination and StopIteration

### 4.1 `yield`、`return` 和自然末尾

依据：C20-3/M007；正式 Q03；备份 D1；官方 O1、O3、O4。

| 写法 | 对当前生成器执行的作用 | 消费者看到什么 |
|---|---|---|
| `yield value` | 产出并暂停，可继续恢复 | 一次成功 `next()` 的值 |
| `yield None` | 同上；None 是普通产出项 | 成功返回 `None`，不是结束 |
| `return value` | 正常终止 | 结束这次执行的 `StopIteration.value` 为 value |
| `return` 或自然末尾 | 正常终止 | 相应终止值为 `None` |
| 未处理的普通异常逸出 | 异常终止 | 原异常传播；本生成器不能继续原执行 |
| 未处理的 `StopIteration` 从生成器函数体逸出 | 按现代生成器规则转换 | `RuntimeError`，不能当作正常 return |

`return` 的值不进入普通迭代项序列，`list(g)` 和 `for` 不把它收集成最后一项。最小委托中外层可以通过 `yield from` 表达式得到子生成器终止值，但这是终止通道，并不是又一次 yield；本章不扩展完整双向协议。

### 4.2 备份 D1：成功产出 None 与第一次终止值

```python
def report(events):
    events.append("start")
    yield None
    events.append("return")
    return {"emitted": 1}

def take_end(stream):
    try:
        next(stream)
    except StopIteration as error:
        return error.value
    raise AssertionError("expected termination")

events = []
stream = report(events)
head = next(stream)
before_end = tuple(events)
summary = take_end(stream)
late_summary = take_end(stream)

other_events = []
other = report(other_events)
collected = list(other)
after_list_summary = take_end(other)

print(head, before_end)
print(summary, late_summary, events)
print(collected, after_list_summary, other_events)
```

```text
None ('start',)
{'emitted': 1} None ['start', 'return']
[None] None ['start', 'return']
```

`head` 为 None 时，生成器仅暂停在 yield；事件仍只有 start。下一次请求才执行 return，第一次捕获的 `StopIteration.value` 是 `{'emitted': 1}`。再次推进已经关闭的这个生成器，终止异常的 value 是 None；它不会反复重放先前的 return 对象。

另一实例交给 `list()`，得到 `[None]`，终止汇总不会成为列表第二项。如果把原来的 `return summary` 改为 `yield summary`，列表才会包含 `[None, {'emitted': 1}]`，而之后自然结束的终止值仍是 None。此改写是原题提出的对照，不是本次改动原卷。

### 4.3 `next(iterator, default)` 只处理协议结束

```python
# 归档补充实验：区分终止默认值与业务异常
def broken():
    yield "first"
    raise ValueError("bad row")

g = broken()
print(next(g, "END"))
try:
    next(g, "END")
except ValueError as exc:
    print(type(exc).__name__, str(exc))
print(next(g, "END"))
```

```text
first
ValueError bad row
END
```

第二次的 ValueError 没有被默认值吞掉；第三次因为本生成器已异常终止、没有下一项，才得到 END。因而事后只观察 `next(g, END) is END`，无法区分“此前正常完成”与“此前已经失败”。需要保留异常路径、事件或报告状态证据。

如果 None 本来就是合法数据，用 `next(g, None)` 又检查 `is None`，就会混淆数据与结束。审计脚本用私有 `end = object()` 并按身份比较；正常外部数据不持有这个私有对象，是该哨兵设计的前提。

### 4.4 为什么不能手工抛 StopIteration 来结束生成器

```python
# 归档重建：对应 C20-3 与正式 Q03
def good():
    yield "item"
    return "receipt"

def bad():
    yield "item"
    raise StopIteration("receipt")
```

`good` 第二次推进是正常结束，并携带 receipt。`bad` 第二次推进产生 RuntimeError。生成器内部对某个子 iterator 调用 `next()`，如果未处理其 StopIteration 而让它逸出，也有同类风险。需要在合适位置处理子迭代结束、使用 for/yield from，或自行捕获后执行 return。

这条规则不表示“任何地方都禁止 StopIteration”：iterator 协议正以它表示结束；关键是**从生成器函数体非正常 return 路径逸出的 StopIteration**。内部显式捕获它，不让它逸出，另当别论。

### 4.5 终止、交付、赋值、回滚分别判断

`tail = list(g)` 的右侧若中途失败，左侧赋值不完成。旧 tail 若存在则保留；若从未绑定，不能把它当作部分列表使用。但内部已经消费的项、已执行的 append、已改动的共享 dict 和已推进的上游不会因为赋值失败自动回滚。第 11 节用原始管线完整追踪这些效果。

最后一项已经 yield、消费者已经返回、函数已经正常结束、全部业务输入已覆盖，是四种不同事实。C20 后半章所有“complete 能证明多少”的讨论都依赖这一分离。


<a id="chapter-5"></a>
## 5. List, Set and Dict Comprehensions

### 5.1 同一个执行骨架，三种结果结构

依据：C20-4/M009、C20-5/M011、正式 Q04—Q05；官方 O1。

| 写法 | 完整表达式成功求值后的对象 | 结果政策 |
|---|---|---|
| `[expr for x in source if cond]` | list | 保留每个合格项目的结果及产生顺序 |
| `{expr for x in source if cond}` | set | 按集合规则合并相等元素；不承诺展示/迭代顺序 |
| `{key: value for x in source if cond}` | dict | 相同键后来的值覆盖先前值 |
| `(expr for x in source if cond)` | generator object | 后续消费时才逐项计算；本节前三种容器与它不可混同 |

前三种会在表达式求值期间构建结果容器；“急切”不表示绝对能返回完整结果：中途异常仍会中断右侧、阻止左侧赋值，并保留已发生的外部副作用。

### 5.2 子句从左到右套入循环，表达式在最内层

```python
# 归档重建：对应 C20-4 的控制流拆解
events = []

def inner(a):
    events.append(("inner", a))
    return [10, 20]

def mark(a, b):
    events.append(("emit", a, b))
    return a * b

result = [
    mark(a, b)
    for a in [1, 2]
    if a > 1
    for b in inner(a)
    if b == 20
]
print(result)
print(events)
```

```text
[40]
[('inner', 2), ('emit', 2, 20)]
```

按控制流等价展开：

```python
result = []
for a in [1, 2]:
    if a > 1:
        for b in inner(a):
            if b == 20:
                result.append(mark(a, b))
```

这个展开用于解释次序，**不声称显式 for 与 comprehension 的循环变量作用域完全相同**。

`a=1` 的过滤在 `inner(a)` 之前，故 inner(1) 根本没调用；`a=2` 才取得内层来源。结果表达式并非因写在最前面就先算，也不会对筛掉的 b=10 调用 mark。若把第一个 if 移到内层 for 后面，inner(1) 会先执行，副作用合同已改变。

多个 for 表示嵌套组合，通常是笛卡尔式遍历，不是多个序列按位置对齐。后一 iterable expression 可以依赖前一层变量，也会按实际到达次数重新求值。

### 5.3 Dict：先 key 后 value，重复覆盖不撤销计算

Python 3.14.5 的 dict comprehension 在每个合格迭代中**先计算 key 表达式，再计算 value 表达式**。此顺序自 Python 3.8 起明确；教材旧版不应覆盖当前规范。正式 Q05 的完整代码及输出见第 14 节。

该题的关键轨迹是：

| 输入 n | 求 key 的事件 | 求 value 的事件 | dict 变化 |
|---:|---|---|---|
| 1 | `('key', 1)` | `('value', 1)` | `{'dup': 10}` |
| 2 | `('key', 2)` | `('value', 2)` | `{'dup': 20}` |
| 3 | `('key', 3)` | `('value', 3)` | `{'dup': 20, 'other': 30}` |

键 dup 的旧值被替换，不代表 n=1 的计算没发生。普通 dict 的键按首次插入顺序保留；更新既有键的值不会把这个键自动移到最后。字典本身允许覆盖，是否应把重复 key 当错误，是项目合同，不能由“使用 dict comprehension”自动实现。

### 5.4 Set：结果去重，过程不去重

Q05 后半段对 n=1、2、2 分别求 value，三个调用都发生；最终集合等于 `{10, 20}`。本题用集合相等打印 True，不依赖集合打印顺序。

如果昂贵计算或日志在 `expr` 内，set 去重不会提前识别输入重复、跳过该表达式，也不会撤销已发生的副作用。它只约束**所得元素放入结果集合后的成员关系**。同理，dict 的覆盖不是源记录去重审计。

### 5.5 循环变量不泄漏，但仍可读外部对象

```python
# 归档重建：对应 C20-5 的作用域例子
x = "outside"
values = [x * 2 for x in [1, 2]]
print(values, x)

x = [1, 2]
values = [x + 1 for x in x]
print(values, x)
```

```text
[2, 4] outside
[2, 3] [1, 2]
```

第二例中最左侧 `in x` 先在外围环境求值，取得外部 list；循环目标 x 在 comprehension 的隔离绑定中逐项取 1、2。外部 x 仍指原 list。正式 Q04 的外部 x 保持 `'outside'`，内部 a 未在外部定义，之后读取 a 导致 NameError。若错误发生在 `print` 的参数求值期间，那个 print 自身尚未真正调用。

独立作用域并不复制可变对象：在表达式里访问外部 dict/list，仍可能读写同一个对象。作用域隔离解决的是名字绑定可见性，不是数据所有权。

**精度边界：**

- 这里说的是 comprehension 的 for 目标变量。赋值表达式 `:=` 有不同的外围绑定规则，不能把“不泄漏”推广到全部赋值形式；本章不展开其限制矩阵。
- class 体也不能简单当作普通闭包来源；不要把一个普通函数中的嵌套作用域例子无条件搬入 class。
- “隐式嵌套作用域”是解释语言绑定语义的模型。**CPython 自 3.12 的 PEP 709 已内联 list/set/dict comprehensions**，不应声称 3.14 每次都创建独立函数对象和运行 frame。循环变量隔离仍成立。生成器表达式不属于该内联变更。此处是归档版本精度修订，不是用户错误。（O1、O6）

<a id="chapter-6"></a>
## 6. Generator Expressions

### 6.1 立即边界：最左侧来源表达式及其 iterator

依据：C20-7/M015、C20-8/M017、C20-10/M021；正式 Q06；备份 C1—C2；官方 O1。

对普通同步表达式：

```python
g = (transform(x, factor) for x in get_source() if accept(x))
```

创建 g 时立即求值最左侧 `get_source()`，并立即为所得 iterable 创建 iterator。因此这两步的异常可在创建时暴露。`accept(x)` 和 `transform(x, factor)` 在后续推进时才执行。更后面的 for 的 iterable expression 同样按推进过程到达它时执行。

| 位置 | 何时求值 | 典型效果 |
|---|---|---|
| 最左侧 `in` 后表达式 | 创建 genexpr 时 | 调用来源函数、读取来源名字 |
| 为最左侧 iterable 取得 iterator | 创建 genexpr 时 | `__iter__` 副作用或 TypeError 可立即发生 |
| for 逐次取项目 | 消费时 | 推进已取得的 iterator |
| if、结果表达式、后续 for 来源 | 消费时实际走到该处 | 筛选、变换、名字读取、可能的异常 |

```python
# 归档重建：把取得 iterator 的动作变得可观察
events = []

class Source:
    def __iter__(self):
        events.append("iter")
        return iter([1, 2])

def transform(x):
    events.append(("transform", x))
    return x * 10

g = (transform(x) for x in Source())
print(events)
print(next(g))
print(events)
```

```text
['iter']
10
['iter', ('transform', 1)]
```

Source.__iter__ 在这里是普通函数。若把它另写成含 yield 的生成器函数，其函数体日志又会延迟；不能换了实现还沿用同一日志时点。

### 6.2 已选中的来源，与之后读取的外围名字

生成器表达式创建时固定的并不是“所有变量的当前值”，而是最左侧来源求值及 iterator 建立这条路径的结果。外围 factor、过滤阈值和可变配置的读取，可能发生在各次推进时。

备份 C1 原题集中说明了来源重绑、原来源 mutation、参数绑定和外围名字读取的不同。

```python
def scenario():
    events = []
    values = [1, 2]
    original = values
    config = {"factor": 2}
    item = "outside"

    def source():
        events.append("source")
        return values

    def scale(items, factor):
        events.append("scale:body")
        for item in items:
            yield item * factor

    expression = (item * config["factor"] for item in source())
    function = scale(source(), config["factor"])
    created = tuple(events)

    values = [9]
    original.append(3)
    config["factor"] = 10

    expr_result = list(expression)
    func_result = list(function)
    return created, expr_result, func_result, item, events

print(scenario())
```

```text
(('source', 'source'), [10, 20, 30], [2, 4, 6], 'outside', ['source', 'source', 'scale:body'])
```

| 对象/名字 | 创建时发生什么 | 后来修改及结果 |
|---|---|---|
| expression 的来源 | 第一次 source() 返回原 `[1,2]`，genexpr 立即取得其 iterator | values 重绑为 `[9]` 不改已取得的来源；原 list 追加 3 被后续遍历看到 |
| expression 中的 factor 读取 | 结果表达式尚未读 `config['factor']` | 消费时读到 10，得到 `[10,20,30]` |
| function 内的 items 参数 | 第二次 source() 也在调用方先执行，参数绑定同一个旧 list | 后来追加 3 仍可见 |
| function 内的 factor 参数 | 调用时先计算 `config['factor']`，将整数 2 绑定给参数 | 此后配置改为 10 不改变参数，得到 `[2,4,6]` |
| 外部 item | 与 genexpr 目标 item 分开 | 保持 `'outside'` |
| scale 函数体 | 创建 func 时没执行 | 消费时才出现 `scale:body` |

这道题的 config 是外围函数中的名字，不应一律称为 global；原则是按实际作用域规则查找。传入 factor 只是把该时刻的对象绑定给参数，不是通用复制或冻结机制；如果传进去的是可变 dict，其内容仍可能变化。

关于追加 list 元素的实验，结论针对这里的 list iterator 与该操作；不要由此推出任意 iterable 在遍历期间发生任意结构修改都安全。尤其不能把 list 的例子当作字典迭代期间增删键的规则。

### 6.3 创建失败与推进失败：备份 C2

```python
def source(events):
    events.append("source")
    return None

def produce(events):
    events.append("body")
    for item in source(events):
        yield item.strip()

expr_events = []
expression = "old"
try:
    expression = (item.strip() for item in source(expr_events))
except TypeError:
    expr_events.append("caught:create")

func_events = []
function = produce(func_events)
func_created = tuple(func_events)
try:
    next(function)
except TypeError:
    func_events.append("caught:advance")

print(expression, expr_events)
print(func_created, func_events)
print(list(function))
```

```text
old ['source', 'caught:create']
() ['body', 'source', 'caught:advance']
[]
```

最左侧来源返回 None 时，genexpr 创建立即因不可迭代而失败，`expression` 的旧值 `'old'` 仍保留，记录 source 和 caught:create。生成器函数版本调用时只是返回对象，体内 `source(...)` 尚未运行；第一次推进才进入 body、调用 source，并出现 caught:advance。此后 `list(function)` 是空，不是错误被修复或函数重新开始。

原题追加的 `[' A ', 404]` 变体：创建 genexpr 可成功，第一次推进产出 `'A'`；第二次尝试 404 的 `.strip` 属性访问时出现 AttributeError，不能写成“成功调用 int.strip 后才抛错”。异常定位要落在真正失败的求值步骤。

### 6.4 三种包装不能按表面括号判断

```python
# 归档重建：C20-10 的有限对照
def eager_list(source):
    return [x.strip() for x in source]

def return_expression(source):
    print("wrapper")
    return (x.strip() for x in source)

def yield_items(source):
    print("body")
    for x in source:
        yield x.strip()
```

`eager_list` 在普通调用期间构建列表；`return_expression` 也是普通函数，因此 wrapper 立即打印，然后创建并返回 genexpr；`yield_items` 是生成器函数，body 等推进才打印。后两者都能给调用方一次性 generator object，但创建副作用、参数/来源边界和语句组织能力不同。

Generator expression 不等于“无状态表达式”：它也保存迭代位置。Generator function 更适合多条语句、多个局部状态、分支、统计、异常处理和多个 yield。不要反过来把一条简单映射硬展开成复杂生成器函数。

语法上，genexpr 作为函数唯一实参时通常可以省去自身一层括号，例如 `sum(x*x for x in nums)`；如果还有其他位置参数或关键字参数，应保留 genexpr 自己的括号。这个语法便利不改变求值规则。

<a id="chapter-7"></a>
## 7. Consumer Behavior

### 7.1 消费者决定生产者走多远

依据：C20-9/M019、C20-12、正式 Q07；官方 O2。

| 消费者 | 成功返回时通常推进到哪里 | 重要边界 |
|---|---|---|
| `next(g)` | 下一个产出项，或结束/异常 | 为了一个产出可能跳过多个原始记录 |
| `next(g, default)` | 同上；正常协议结束给默认值 | 不压制任意业务异常 |
| `list(g)` / `tuple(g)` | 正常成功时耗尽传入对象的剩余项 | 中途失败没有成功返回的完整容器；不回滚副作用 |
| `sum(g)` | 有限正常输入下，累计并耗尽剩余项 | 值类型不支持相加或生产者失败都会中断；不作性能断言 |
| `any(g)` | 取得首个真值项目即返回 True；找不到才耗尽并返回 False | 决定性项目已经消费，yield 后代码可能尚未执行 |
| `all(g)` | 取得首个假值项目即返回 False；找不到才耗尽并返回 True | 同上；空输入返回 True |
| `for ...: break` | 提前离开消费者循环 | 普通 break 不等同于观察到生产者正常结束 |

上述“耗尽”只针对**传入时该 iterator 的剩余范围**。若此前另一个消费者已拿走前缀，成功 `list(g)` 也无法恢复前缀。

### 7.2 正式 Q07：any 的决定性项目仍停在 yield

```python
events = []


def values():
    for value in (0, 2, 3):
        events.append(("before", value))
        yield value
        events.append(("after", value))
    events.append(("done",))


g = values()

print("A", any(g))
print("B", events)
print("C", next(g))
print("D", list(g))
print("E", events)
```

```text
A True
B [('before', 0), ('after', 0), ('before', 2)]
C 3
D []
E [('before', 0), ('after', 0), ('before', 2), ('after', 2), ('before', 3), ('after', 3), ('done',)]
```

| 操作 | 生产者轨迹 | 对调用方的结果 | 未发生 |
|---|---|---|---|
| `any(g)` 请求 0 | before 0，yield 0；0 假，any 继续请求 | 暂不返回 | — |
| any 继续请求 2 | after 0，before 2，yield 2；2 真，any 停止 | True | after 2、3 的处理、done |
| `next(g)` | after 2，before 3，yield 3 | 3 | after 3、done |
| `list(g)` | after 3，done，正常结束 | `[]` | 没有新的产出项 |

any 的结果回答的是“已消费范围内是否找到真值”，不是“所有输入都经过验证”。`any()` 和 `all()` 还会对产出对象做真值判断；该判断本身如果报错，消费者也可能提前失败，不能概括为必定耗尽。这里不扩展自定义真值协议教程。

### 7.3 空输入与短路的精确结论

`any([])` 为 False，`all([])` 为 True。它们没有调用任何元素的处理逻辑，但已走到空 iterable 的结束。对有函数体的空生成器，开始和结束日志仍可能执行。

`any(g) is False`、`all(g) is True` 在本章标准有限输入且正常返回条件下，说明它们已经走到提供的剩余 iterator 末尾；这比“首个项目合格”更强，却仍不能证明独立原始全集覆盖或尚未实现的业务质量规则。

若坏数据藏在短路点后面，某次 any/all 成功返回并不代表坏数据不存在。继续消费才可能暴露异常。换成 list 会更早暴露这个尾部问题，因为它此次尝试把剩余项都取完；这不是 list 自动修复了生产者。

归档补充辨析：`bool(g)` 不是“试取一项看有没有数据”。普通 generator object 的真值不表达剩余项数量，已耗尽的生成器对象仍为真。检测有无下一项通常涉及实际推进，必须把这次消费计入合同。

<a id="chapter-8"></a>
## 8. Yield From

### 8.1 最小顺序委托模型

依据：C20-11/M023、正式 Q08、备份 D2；官方 O1。

```python
# 归档重建：两种语句交付的对象不同
def whole():
    yield ["A", "B"]

def delegated():
    yield from ["A", "B"]

print(list(whole()))
print(list(delegated()))
```

```text
[['A', 'B']]
['A', 'B']
```

`yield iterable` 把 iterable 对象作为一项交付；`yield from iterable` 获取并推进子迭代，逐项转交其项目。它只委托这一层，不递归展平任意嵌套结构，不复制项目，不创建并发任务。

子迭代正常结束后，同一次外层推进可以继续外层语句、跨过空子迭代，再运行另一个子迭代，直到找到下一项或外层本身结束。因此“外层一次 next 等于子层只走一条语句”是错误模型。

### 8.2 备份 D2：预先创建 B，实际到达时才启动

```python
def child(label, rows, events):
    events.append((label, "start"))
    for row in rows:
        events.append((label, "yield", row["key"]))
        yield row
        events.append((label, "resume"))
    events.append((label, "end"))

def combined(first, ready_b, events):
    events.append(("outer", "start"))
    yield from child("A", first, events)
    events.append(("outer", "after-A"))
    yield from child("empty", [], events)
    events.append(("outer", "after-empty"))
    yield from ready_b
    events.append(("outer", "end"))

first = [{"key": "a"}]
second = [{"key": "b"}]
events = []
ready_b = child("B", second, events)
outer = combined(first, ready_b, events)
created = tuple(events)
one = next(outer)
after_one = tuple(events)

one["key"] = "a.changed"
two = next(outer)
after_two = tuple(events)
tail = list(outer)
```

创建完成时 `created == ()`。第一次 `next(outer)` 后：

```python
after_one == (
    ('outer', 'start'),
    ('A', 'start'),
    ('A', 'yield', 'a'),
)
```

随后修改 `one['key']='a.changed'`，会修改 `first[0]`，因为 one 就是原 dict；此前日志里的字符串 `'a'` 不会跟着重绑。

第二次 `next(outer)` 恰好新增八条事件：

```python
(
    ('A', 'resume'),
    ('A', 'end'),
    ('outer', 'after-A'),
    ('empty', 'start'),
    ('empty', 'end'),
    ('outer', 'after-empty'),
    ('B', 'start'),
    ('B', 'yield', 'b'),
)
```

外层先恢复 A；A 结束后外层恢复；空子生成器仍执行 start/end，只是没有项目；最后才推进早已存在的 ready_b，取得 b。B 的**对象创建**在外层创建之前，B 的**函数体启动**却在本次第二次推进期间。

此时 `two is second[0]` 为真。B 暂停在自己的 yield，外层暂停在正在委托 B 的 yield from 中。`tail = list(outer)` 返回空列表，但追加：

```python
('B', 'resume')
('B', 'end')
('outer', 'end')
```

这说明“最后一项已交付”还不能证明内外两层均已结束。

### 8.3 委托的失败边界

子迭代的普通异常如果未被外层捕获，会沿调用链传播，使正在执行的外层生成器也异常终止。不能因此宣称所有关联的其他 iterator 或兄弟生成器都结束；那些对象是否被继续推进，要看各自状态与持有关系。

完整 `yield from` 还有双向通信和终止值传递语义，本章只要求顺序产出委托及结束边界。把教学中的简化展开 `for item in child: yield item` 用于当前单向产出直觉即可，不能宣称它在 send/throw/close 等全部行为上与 yield from 完全等价。

<a id="chapter-9"></a>
## 9. Choosing Python Constructs

### 9.1 先决定返回合同，再选择语法

依据：C20-6/M013、C20-10、C20-14/M032、正式 Q09。

| 业务需要 | 常用选择 | 必须额外确认 |
|---|---|---|
| 一次取得完整、保序、可重复遍历的结果 | list comprehension / 普通函数返回 list | 全量计算与失败时点前移；结果元素未必独占 |
| 只需不同元素的集合 | set comprehension | 去重政策和无顺序承诺是否符合需求 |
| key 到 value 的查找映射 | dict comprehension | 重复 key 是否允许覆盖；不允许时需要显式检查 |
| 简短单项映射/筛选，调用方控制消费 | generator expression | 最左侧来源立即求值；外围名字可能晚读取 |
| 每项有多步处理、日志、多个状态、分支或异常 | generator function | 失败时已交付项、共享源与生命周期合同 |
| 全量审计并同时更新映射、问题表、计数 | 显式 for / 普通审计函数 | 完整扫描、错误政策与返回状态清楚 |
| 现成 callable 的逐项变换 | `map` | 返回 iterator，函数调用延迟；多个来源按位置配对 |
| 现成谓词保留原项目 | `filter` | 返回原项目，不是谓词结果；一次产出可扫描多项 |
| 只需存在性或全称判断 | any/all 与惰性表达式 | 短路；不用于同时保证完整审计 |

不以“写得最短”或“生成器一定更快”选择结构。该章节没有性能基准证据；惰性常能避免提前保存全部结果，但上游、缓存、消费者 list 以及持有的共享对象仍可能占用大量内存。

### 9.2 map/filter 的对象与求值规则

Python 3 中 map 和 filter 返回 iterator；不能称它们必定是 generator function 创建的 generator object。它们在推进时调用映射函数或谓词。传入函数对象这个动作在调用时已经发生，函数体调用才延迟。

```python
# 归档重建：filter 交付原项目，且为一项结果可扫描多项
events = []

def positive(x):
    events.append(x)
    return x > 0

f = filter(positive, [-2, 0, 3, 4])
print(events)
print(next(f), events)
```

```text
[]
3 [-2, 0, 3]
```

`filter(None, source)` 用项目自身的真值筛选，会排除 0、空字符串、空容器等假值，不只是 None。若业务只想排除 None，应明确写 `x is not None`，不能悄悄扩大过滤政策。

`map(f, left, right)` 将两个来源按位置取项再调用 f，不是 comprehension 中两个 for 的嵌套组合。默认遇最短来源结束；Python **3.14 新增 `strict=True`**，若多个来源长短不一致，在消费发现差异时抛 ValueError。此新参数按 v3.14.5 官方文档核验，本次 3.12.14 环境未执行它。

```python
# Python 3.14.5 文档核验示例；本次未在 3.14.5 实跑
g = map(lambda a, b: a + b, [1, 2], [10], strict=True)
# 第一次 next(g) 为 11；继续推进发现长度不一致时 ValueError。
```

还有一个有用的归档补充：`map(f, source)` 保存调用时求出的 callable 对象；`(f(x) for x in source)` 若 f 是外围名字，则在结果表达式执行时再查找。之后重绑 f，二者未必继续调用同一个函数。相同最终输出的简单实验不能证明两种写法所有时点、身份和副作用合同均等价。

### 9.3 C20-14 的六维合同审查

| 维度 | 应写清的问题 |
|---|---|
| 结果 | 返回列表、集合、映射、惰性流、布尔值还是报告？ |
| 完成性 | 正常返回是否承诺扫描全部实际输入？如何表示限量与失败？ |
| 复用 | 同一结果能否复遍历？第二次调用取得独立来源还是共享后缀？ |
| 控制流 | 是否需要 break/continue、多个累计量、逐项异常处理？ |
| 所有权 | 返回原对象、新外层容器还是约定深度的副本？ |
| 失败 | 错误在哪个时点出现？部分结果、日志、旧绑定、源游标留下什么？ |

原课的 enabled 列表例子只要求 enabled 过滤，因此空白 text 仍可进入结果。不要为了“更合理”无授权添加去空规则。重复 key 审查若放在过滤之后，只能覆盖通过过滤的项目；要检查全部源记录的重复，检查位置必须前移。代码位置本身就是业务规则的一部分。

### 9.4 共享一次性输入上的“两遍算法”陷阱

```python
# 归档重建：对应 C20-14 与正式 Q09-F
rows = iter([
    {"key": "a", "text": "A"},
    {"key": "blank", "text": " "},
    {"key": "later", "text": "B"},
])
has_blank = any(not row["text"].strip() for row in rows)
mapping = {row["key"]: row["text"].strip() for row in rows}
print(has_blank, mapping)
```

```text
True {'later': 'B'}
```

any 已经拿走 a 和 blank；第二段只得到 later。`iter(rows)` 不会重置。若同时需要全量 mapping 和是否有空白，可用一个 for 一次扫描，显式维护两项结果；或者在业务接受的时点先物化、再分开处理。选择必须同时考虑内存和异常时点，不是简单把 any 改成 list 就完成设计。

<a id="chapter-10"></a>
## 10. State Ownership and Data References

### 10.1 新包装器不自动创建新上游

依据：C20-13/M029、C20-14 的纠偏、正式 Q11、备份 E1。

```python
# 归档重建：明确游标共享
rows = ["start", "quit"]
source = iter(rows)
left = (x for x in source)
right = (x for x in source)
print(left is right)
print(next(left))
print(list(right))
print(list(left))
```

```text
False
start
['quit']
[]
```

left/right 是不同生成器对象，但指向同一上游 iterator。共享游标使项目按实际推进顺序分配给不同消费者，不会广播给每个人。若先 next(left)，随后 list(left) 再 list(right)，则剩余分配改为 left 得 quit、right 得空；这正是原 C20-13 选择题纠偏需要强调的消费顺序。

要让两个消费者各自得到完整数据，可以分别从可重遍历来源创建 iterator，或让可靠工厂提供独立来源。单凭工厂这个 callable 的外形并不保证它真的创建新游标，见第 12 节。

### 10.2 正式 Q11：外层新字典，内层 meta 仍共享

题中 `project()` 为每条结果创建新 dict，但把源记录的 `meta` 原样放进去。因此 `x is records[0]` 为 False，`x['meta'] is records[0]['meta']` 为 True。对 x 的嵌套 tags 追加 changed 会出现在源记录中。

两个修复目标必须分开：

| 目标 | 针对哪条路径 | 有限解决方式 |
|---|---|---|
| 两个消费者均从头读 | 共享上游 iterator | 各自使用 `iter(records)`，前提 records 可重遍历 |
| 消费者修改 tags 不影响源 | 共享嵌套列表 | 按已知结构重建 `meta={'tags': list(...)}`，或按合同选择 deepcopy |

为输出复制字典不能重置上游；给每个消费者新游标也不能隔离产出的嵌套对象。

### 10.3 浅复制到底复制哪一层

`dict(row)`、`list(rows)` 和相应的浅复制建立新外层容器，仍保存内部元素引用。对于 `str -> str` 映射，字符串不可变，新外层 dict 通常足够隔离“修改映射槽位”的操作；对于 dict 中嵌套 list/dict，则不够。（官方 copy 文档列于 O5 补充链接。）

```python
# 归档重建：一个浅复制与按结构复制的对照
row = {"key": "start", "meta": {"tags": ["ui"]}}
shallow = dict(row)
isolated = {"key": row["key"], "meta": {"tags": list(row["meta"]["tags"])}}
shallow["meta"]["tags"].append("shared")
isolated["meta"]["tags"].append("local")
print(row["meta"]["tags"])
print(isolated["meta"]["tags"])
```

```text
['ui', 'shared']
['ui', 'local']
```

这里按已知结构复制，只承诺示例涉及的列表可变性隔离。`deepcopy` 也应按对象语义和业务需求选择，不把它宣传成任意资源、外部连接、并发来源的自动快照方案。

### 10.4 三个不同的复读合同

| 操作 | 新执行 | 新游标 | 同一内容快照 |
|---|---|---|---|
| 再 `list(g)` | 否 | 否 | 否 |
| 再 `producer(shared_iterator)` | 是 | 通常仍共享旧上游 | 否 |
| 再 `producer(reiterable_list)` | 是 | 通常为这次循环取得新 list iterator | 不保证内容不变 |
| 按明确政策保存/复制数据后再遍历 | 取决于实现 | 可安排独立游标 | 取决于复制时点、深度和来源稳定性 |

备份 F1 将这一区别用于预览与完整导出：只有一次性源时，预览取走且未保存的前缀无法凭空恢复。必须在预览前决定缓存、物化或重新取得来源。物化会改变保留内存和错误暴露时点；这也是接口合同，不是免费转换。


<a id="chapter-11"></a>
## 11. Localization Streaming Pipeline

### 11.1 C20-12 的实际合同和完整处理器

依据：C20-12/M026 原始代码，C20-13—15 深化；正式 Q10；备份 E2、F1。

该阶段使用合成内存数据，不读取真实游戏资源文件。`enabled=False` 的记录先跳过，不再验证 text；已启用记录的 text 必须是字符串，strip 后空则跳过，合格则产出新 `{key, text}` dict。计数与事件属于共享诊断对象，不是自动封存的审计结论。

下列是 C20-12 的来源数据及处理器，按原始两个代码块合并；没有改动处理规则。

```python
RECORDS = (
    {
        "key": "menu.start",
        "text": " 开始游戏 ",
        "enabled": True,
    },
    {
        "key": "menu.hidden",
        "text": "隐藏文本",
        "enabled": False,
    },
    {
        "key": "menu.blank",
        "text": "   ",
        "enabled": True,
    },
    {
        "key": "menu.quit",
        "text": " 退出游戏 ",
        "enabled": True,
    },
)


def iter_normalized(records, report, events):
    for record in records:
        key = record["key"]

        report["seen"] += 1
        events.append(("read", key))

        if not record["enabled"]:
            report["disabled"] += 1
            events.append(("skip-disabled", key))
            continue

        raw = record["text"]

        if not isinstance(raw, str):
            events.append(("error-type", key))
            raise TypeError("text must be str")

        text = raw.strip()

        if not text:
            report["empty"] += 1
            events.append(("skip-empty", key))
            continue

        result = {
            "key": key,
            "text": text,
        }

        report["emitted"] += 1
        events.append(("emit", key))

        yield result

    events.append(("end", report["seen"]))


def new_run(records=RECORDS):
    report = {
        "seen": 0,
        "disabled": 0,
        "empty": 0,
        "emitted": 0,
    }
    events = []

    g = iter_normalized(records, report, events)

    return g, report, events
```

| 字段 | 实际含义 | 不意味着什么 |
|---|---|---|
| `seen` | 已取得 key 并进入本段处理统计的记录数 | 整个原始输入总量，或成功交付总量 |
| `disabled` | 走过禁用分支的数量 | 被跳过文本已经验证合法 |
| `empty` | 已启用、合法字符串、strip 后为空的数量 | 所有未产出项目的总数 |
| `emitted` | 生产者已执行交付前的计数/emit 路径 | 调用方已成功保存同样数量的最终结果 |

代码先取 `record['key']`，再递增 seen；本实验保证所需字段存在。面对任意畸形输入，可能在记录 seen/read 之前就抛 KeyError，不能把示例计数定义无限推广成“凡被上游取走一项都已记账”。这也是后来审计合同需要明确输入形状的原因。

### 11.2 创建、首项、全量三次观察

在全新 `g, report, events = new_run()` 后：

| 消费状态 | 返回/保存的数据 | report | 日志证据 |
|---|---|---|---|
| 只创建 | 尚无产出 | seen=0，disabled=0，empty=0，emitted=0 | `[]` |
| 首次 next | `{'key':'menu.start','text':'开始游戏'}` | 1、0、0、1 | read start、emit start |
| 继续 `list(g)` | 只得到 quit 一项 | 4、1、1、2 | 经过 hidden、blank、quit，最后 end 4 |

从全新生成器直接完整消费时，输出为：

```python
[
    {'key': 'menu.start', 'text': '开始游戏'},
    {'key': 'menu.quit', 'text': '退出游戏'},
]
```

完整事件为：

```python
[
    ('read', 'menu.start'),
    ('emit', 'menu.start'),
    ('read', 'menu.hidden'),
    ('skip-disabled', 'menu.hidden'),
    ('read', 'menu.blank'),
    ('skip-empty', 'menu.blank'),
    ('read', 'menu.quit'),
    ('emit', 'menu.quit'),
    ('end', 4),
]
```

首项之后立刻停止，没有 hidden/blank/quit 的验证，没有 end。第二个有效产出需要跨过两条被过滤记录；一次 next 不等于读取一条原始记录。直接 `list(g)` 会取尽当前剩余项，但部分消费后的 list 不会把之前已交付的 start 再加回来。

还要区分四种“零项目”观察，不能只根据结果 `[]` 猜执行过程：

| 情况（以本节 iter_normalized 为准） | 结果与状态 |
|---|---|
| 只创建空来源生成器、尚未消费 | events 仍为空；还没有观察到结束 |
| 对空来源执行 list | 返回 `[]`，四项计数均为 0，但记录 `('end', 0)` |
| 只有原样 hidden、blank 两条且完整消费 | 返回 `[]`，seen=2、disabled=1、empty=1、emitted=0；有两条处理路径和 `('end', 2)` |
| 对已经正常耗尽的同一 g 再 list | 返回 `[]`，不新增事件、不重放先前处理 |

不同生产者合同会设计不同日志：备份 F1 没有 end 日志，空输入完整消费也仍无事件。因此“空 events 证明未启动”的推断只能绑定到具体代码，不能跨实现复用。

### 11.3 两层惰性管线是同步拉取

`keys = (item['key'] for item in g)` 创建时取得 `iter(g)`，返回同一个 g；并不启动 g 函数体。推进 keys 时，keys 向 g 请求规范化记录，g 再推进原始来源。若同时直接调用 next(g)，就会绕过 keys 消费某个项目，keys 不会再得到该项目。

```mermaid
flowchart TD
    C["调用方 next 或 list"] --> K["keys 生成器表达式"]
    K --> G["iter_normalized"]
    G --> R["原始来源 iterator"]
    D["另一个直接消费者"] --> G
    G --> E["共享 report 与 events"]
```

这里的箭头表示请求/依赖，不表示后台线程。最下游每次推进会同步触发上游足够多的工作，直到取得一项、结束或报错。两个消费者同时持有同一 g 时，仍只有一个消费位置。

### 11.4 第五条坏记录：结果赋值失败，但过去的效果保留

原课在四条记录后追加：

```python
BROKEN_RECORDS = RECORDS + (
    {'key': 'menu.bad', 'text': 42, 'enabled': True},
    {'key': 'menu.after', 'text': '后续文本', 'enabled': True},
)
```

先 `first = next(g)` 保存 start，再执行 `tail = list(g)`：list 内部取得 quit，随后读到 menu.bad，记录 error-type 并抛 TypeError，尾部 menu.after 未读。

| 观察对象 | 异常后的准确状态 |
|---|---|
| first | 已成功绑定的 start dict 仍可使用 |
| tail | 若此前未绑定，则此次没有成功创建该绑定；若此前有旧值，则仍是旧值 |
| list 内部曾取得的 quit | 不会作为成功的 tail 返回；不能据此说 quit 从未被生产 |
| report | seen=5，disabled=1，empty=1，emitted=2 |
| events | 已包含前四条的 read/skip/emit，以及 bad 的 read/error-type；没有正常 end |
| g | TypeError 未在体内处理，已异常终止；之后 next 默认值可给 END |
| menu.after | 原课这条执行路径没有处理它；g 不能从失败处复活 |

没有自动回滚。反过来，没有成功结果绑定也不等于没有发生过任何处理。把同一处理器包进普通函数 `return list(iter_normalized(...))`，只让调用方在正常返回时一次取得完整列表；日志和外部修改仍可能在异常前留下，它不是事务。

### 11.5 C20-15：两个消费者、重复 key 与异常一起出现

这是原始会话的综合实验。保留完整代码和输出，是为了日后能重新推导，不仅记住一句“共享上游危险”。

```python
events = []

records = [
    {"key": "menu.start", "text": " 开始 "},
    {"key": "menu.start", "text": " 启动 "},
    {"key": "menu.quit", "text": " 退出 "},
    {"key": "menu.bad", "text": None},
    {"key": "menu.after", "text": " 后续 "},
]


def normalize(source, events, owner):
    events.append(("start", owner))

    for record in source:
        key = record["key"]
        events.append(("read", owner, key))

        raw = record["text"]

        if not isinstance(raw, str):
            events.append(("error", owner, key))
            raise TypeError("text must be str")

        text = raw.strip()

        events.append(("yield", owner, key, text))
        yield key, text

    events.append(("end", owner))


source = iter(records)

g_a = normalize(source, events, "A")
g_b = normalize(source, events, "B")

# T0：两个生成器已经创建
print("T0:", events)
print("identity:", g_a is g_b, iter(source) is source)

# T1：交错推进
first_a = next(g_a)
first_b = next(g_b)

mapping = {
    key: text
    for key, text in (first_a, first_b)
}

print("T1:", first_a, first_b)
print("mapping:", mapping)

# T2：尝试完整消费 A 的剩余部分
try:
    tail_a = list(g_a)
except TypeError as exc:
    error_type = type(exc).__name__

checkpoint = events.copy()

print("T2:", error_type)
print("checkpoint:", checkpoint)

# T3：A 已经异常终止，但 B 尚未结束
next_b = next(g_b)
rest_b = list(g_b)

print("T3:", next_b, rest_b)
print("A after error:", next(g_a, "END"))
print("final events:", events)
```

```text
T0: []
identity: False True
T1: ('menu.start', '开始') ('menu.start', '启动')
mapping: {'menu.start': '启动'}
T2: TypeError
checkpoint: [('start', 'A'), ('read', 'A', 'menu.start'), ('yield', 'A', 'menu.start', '开始'), ('start', 'B'), ('read', 'B', 'menu.start'), ('yield', 'B', 'menu.start', '启动'), ('read', 'A', 'menu.quit'), ('yield', 'A', 'menu.quit', '退出'), ('read', 'A', 'menu.bad'), ('error', 'A', 'menu.bad')]
T3: ('menu.after', '后续') []
A after error: END
final events: [('start', 'A'), ('read', 'A', 'menu.start'), ('yield', 'A', 'menu.start', '开始'), ('start', 'B'), ('read', 'B', 'menu.start'), ('yield', 'B', 'menu.start', '启动'), ('read', 'A', 'menu.quit'), ('yield', 'A', 'menu.quit', '退出'), ('read', 'A', 'menu.bad'), ('error', 'A', 'menu.bad'), ('read', 'B', 'menu.after'), ('yield', 'B', 'menu.after', '后续'), ('end', 'B')]
```

| 时点 | 上游从头到尾的位置 | A/B 状态 | 能支持的结论 |
|---|---|---|---|
| T0 | 未取记录 | A、B 均未启动；对象不同 | 不代表上游有两份 |
| T1 | 第一条给 A，第二条给 B | A、B 各暂停一次 | 相同 key 的两条源记录分别被交付 |
| 构造 mapping | 不再推进源，只使用 first_a、first_b | mapping 的 start 被后值“启动”覆盖 | dict 覆盖政策，不能反推只读了一条 |
| T2 | A 取 quit，再取 bad 失败 | A 终止；B 仍暂停在其 yield | quit 已被 list 内部取得，tail_a 未成功赋值 |
| T3 | B 取 after，再恢复到源末尾 | B 正常 end；A 再推进为 END | B 的正常结束不能抹去 A 的失败 |

checkpoint 恰包含 10 条事件；继续 B 后增加 read after、yield after、end B。没有 end A。最终 A/B 合起来可能取走全部原始记录，但 A 没有逐一审查 B 取得的项目，B 也没有逐一审查 A 取得的项目；**联合覆盖不等于每个审计者各自全量覆盖**。

原课接着给出单次循环的 `audit_unique_records()` 改进方向：维护 seen_keys、mapping、issues，在同一遍中明确重复 key 与非法文本政策，保留 start 的首个值、quit、after，并记录重复与坏文本。该改进是按业务合同重组审计，不是靠生成器语法自动修复。

### 11.6 备份 E2：同样坏数据，三种消费模式留下不同结果

```python
def normalize(rows, events):
    for row in rows:
        events.append(("read", row["key"]))
        if not isinstance(row["text"], str):
            raise TypeError("text must be str")
        events.append(("clean", row["key"]))
        yield {"key": row["key"], "text": row["text"].strip()}

def nonblank(rows, events):
    for row in rows:
        events.append(("filter", row["key"]))
        if row["text"]:
            yield row

def probe(mode):
    rows = [
        {"key": "a", "text": " A "},
        {"key": "bad", "text": 404},
        {"key": "c", "text": " C "},
    ]
    upstream = iter(rows)
    events = []
    result = "old"
    delivered = []
    try:
        if mode == "eager":
            cleaned = list(normalize(upstream, events))
            result = list(nonblank(cleaned, events))
        else:
            stream = nonblank(normalize(upstream, events), events)
            if mode == "list":
                result = list(stream)
            else:
                for row in stream:
                    delivered.append(row)
    except TypeError:
        events.append(("caught", mode))

    rest = list(stream) if mode != "eager" else "not-created"
    next_raw = next(upstream)
    return (
        result,
        [row["key"] for row in delivered],
        events,
        rest,
        next_raw is rows[2],
        list(upstream),
    )

for mode in ("manual", "list", "eager"):
    print(mode, probe(mode))
```

```text
manual ('old', ['a'], [('read', 'a'), ('clean', 'a'), ('filter', 'a'), ('read', 'bad'), ('caught', 'manual')], [], True, [])
list ('old', [], [('read', 'a'), ('clean', 'a'), ('filter', 'a'), ('read', 'bad'), ('caught', 'list')], [], True, [])
eager ('old', [], [('read', 'a'), ('clean', 'a'), ('read', 'bad'), ('caught', 'eager')], 'not-created', True, [])
```

| 模式 | 已交付并由调用方保存 | 哪一步失败 | result 为什么仍为 old | filter 事件 |
|---|---|---|---|---|
| manual | delivered 保存 a 的规范化 dict；返回的 key 列表为 `['a']` | 下一次推进读 bad 后，类型检查显式抛 TypeError，尚未 strip | 此分支没有给 result 重新赋值 | a 的 filter 已运行 |
| list | 调用方 delivered 仍空；list 内部取得过 a | `result = list(stream)` 的右侧失败 | 赋值未完成，旧绑定保留 | a 的 filter 已运行 |
| eager | 调用方 delivered 空 | 更早的 `cleaned = list(normalize(...))` 失败 | 后续 nonblank 调用和 result 赋值语句尚未到达 | 没有 filter 事件 |

三个模式都在 bad 处保留 read 事件；manual/list 的外层流已经异常终止，继续 list(stream) 得空；eager 的外层 stream 尚未创建，所以返回 `'not-created'`。外部还持有 upstream，其第三条 c 仍未处理，随后 `next(upstream)` 才真正取走它；这次检查本身也是一次消费。

**归档表述精化：** 备份详答末段把 list 与 eager 的 result 都概括为“没有完成右侧求值”。精确到语句，应区分 list 模式确实开始求值后失败，与 eager 模式根本尚未走到 result 赋值；manual 则本来没有在该分支给 result 赋新值。原代码、输出及前面的详细解释已足以支持上述区分；这不是用户答错记录。

### 11.7 消费者自己的错误，不自动变成生产者错误

依据：C20-16/M041 的 consumer-error 测试。

若 `for item in g` 已从 g 取得一项，然后消费者循环体自己 raise RuntimeError，g 在交付时已经暂停；这个 RuntimeError 不会自动注入 g。只要 g 仍被持有、未被其他机制关闭，后来 next(g) 可以继续取得下一项。对比本节前几例：那些是异常在生产者处理数据时逸出，生产者因此终止。

测试时需要保留具体 generator 引用，别把垃圾回收、显式 close 或上下文管理的行为混进这个最小模型。C20 这里只区分异常发生在哪一侧。

### 11.8 备份 F1：把有限流式合同落到实现

题目保证记录具有所需键，tags 为 `list[str]`。要求 key 经 strip/casefold，text 经 strip；只跳过空 text，不额外拒绝空 key，不排序、不去重。每项新建恰含 key/text/tags 的 dict，tags 新建列表；创建时不读源，交付前 emit，交付后不预读下一条。

以下为备份详答的原实现：

```python
def iter_localized(records, events):
    for record in records:
        raw_key = record["key"]
        events.append(("read", raw_key))  # 开始处理该条：先记录原始 key

        raw_text = record["text"]
        if not isinstance(raw_key, str) or not isinstance(raw_text, str):
            raise TypeError("key and text must be str")

        key = raw_key.strip().casefold()
        text = raw_text.strip()
        if not text:
            continue                     # 该条只记录 read，不记录 emit

        item = {
            "key": key,
            "text": text,
            "tags": list(record["tags"]),  # 新的浅拷贝列表
        }
        events.append(("emit", key))      # 交付前记录，不能预读下一条
        yield item                         # 交付新 dict，并暂停
```

没有新增“所有本地化 key 必须非空”之类的隐藏规则，因为那会违背本题有限合同。非字符串 key/text 在实际消费到该条时 TypeError，已交付项保留；空输入无事件、无项目；嵌套 tags 只需隔离列表这一层，因为题设元素都是字符串。

原详答四组断言分别检验正常值/顺序/身份/所有权、空输入、创建与分段消费/复读、第二条错误与上游剩余项。完整原断言保存在附录 F，本次已运行通过。它们是助手完成备份卷的实现核验，不是用户第二次考试得分。

<a id="chapter-12"></a>
## 12. Audit and Publication Contracts

### 12.1 工程扩展的定位

依据：C20-16—21，C20-22 的范围审查。以下报告结构、manifest 和版本切换是**实际教学中发生过的工程应用**，必须归档；但不应要求用户为关闭 C20 另外实现完整发布框架。六项核心已经正式验收，扩展没有变成遗留强制任务。

该系列逐步把“值看起来对”提升为明确的输入、完成、质量和发布合同。它没有引入文件持久化、数据库或并发系统。以下程序里的 complete、verified、published 全是应用字段，不是 Python 内置安全认证。

### 12.2 C20-16：按证据强度设计测试

| 观察/测试 | 能确认的事实 | 不能单独确认的事实 |
|---|---|---|
| 创建后 events 为空 | 在该实验布置下，体内日志尚未执行 | 任意第三方来源绝无创建副作用 |
| 第一项值正确 | 到该 yield 的路径正确 | 尾部没有非法数据 |
| 取得预期最后一项 | 该项交付成功 | yield 后收尾和正常结束已经观察到 |
| 再 next 得默认值 | 此刻无下一项 | 历史上没有发生异常 |
| 正常尾部记录 complete | 在当前日志位置下走到了正常尾部 | 全部原始业务记录均由这个消费者取得 |
| 把 complete 放入 finally | finally 路径执行过 | 正常完成；finally 也可在失败或关闭时执行 |
| ID 集合相等 | 成员相同 | 次数和顺序正确 |
| 两个消费者 ID 并集完整 | 合起来覆盖了目标集合 | 两者各自都完成全量审计 |

原课设计了六类路径：正常完整、首项后停止、生产者错误、共享上游、空输入、消费者自身错误。共享示例中 A 得 `[0,2]`、B 得 `[1]`，两者都可能最终看到自己流的正常结束；这并不让 A 或 B 单独覆盖 `[0,1,2]`。

测试应同时看结果、身份、事件位置、消费范围和异常路径。`assert` 是教学与回归检查工具，Python `-O` 可移除断言，不应把 assert 作为不能绕过的业务输入验证。

### 12.3 C20-17：普通审计函数返回显式状态报告

接口形状：

```text
{
    'status': 'complete' | 'limit_reached' | 'failed',
    'scanned': 0,
    'mapping': {},
    'issues': [],
    'error': None,
}
```

上面是字段说明中的候选取值写法，不是可直接执行的 dict 示例。真正完整实现见附录 E 两份脚本。

| 状态 | 实现怎样得到它 | 下游应怎样使用 |
|---|---|---|
| complete | 审计核心实际请求下一项，观察到私有结束哨兵 | 可以继续检查质量、覆盖和发布政策；不能直接判合格 |
| limit_reached | 下次取项之前检查已达到上限，主动停止 | 诊断/预览结果；未确认源结束 |
| failed | 上游或处理过程的未恢复 Exception 被捕获 | 保留部分 mapping/issues 和 error 作诊断，不作成功发布 |

这是普通函数：调用时同步消费，最后正常 return 一份报告。但**Python 函数正常返回一份 failed 报告，不等于业务成功**。把业务失败编码在结果对象中，是接口设计选择。

可恢复的数据问题进入 issues 并继续扫描；不可恢复的迭代/处理错误变为 failed。具体哪些问题属于哪类，必须读实现，不能从函数名 audit 自动推断。

### 12.4 limit：为什么数量等于输入长度仍不确认完成

核心顺序是：先判断 `scanned >= limit`，未达到才 `next(source, end)`。当 limit=3 且恰有三项时，第三次处理后达到上限，下一轮在取第四次之前就停止。没有请求到 StopIteration，因此保守返回 limit_reached。

这不等于“确定还剩数据”，也不等于“确定只扫了一部分”。准确说法是**达到限制，未确认结束**。如果为了判断是否恰好结束再 next 一次，就可能消耗真实第四项，改变“不额外预读”的合同。

limit=0 时也要分层：脚本会执行 `source = iter(records)`，但不会 next；若输入 iterable 的 `__iter__` 有副作用，它仍可发生。C20-20 的工厂调用放在 traced_source 函数体内，所以对该包装器而言，没有推进时还没调用 factory。不能用统一口号“零上限绝不调用任何输入代码”。

### 12.5 数据质量政策具体藏在哪里

两份上传脚本的审计核心按照这个优先级工作：记录类型 → key 类型/非空 → 重复 key → text 类型 → text.strip 非空 → 加入 mapping。

因此：

- scanned 在核心成功取得一条 row 后递增；非法记录也计入 scanned。
- `seen.add(key)` 发生在 text 校验之前。若第一次遇到该 key 但 text 无效，之后同 key 的合法文本仍会按 duplicate-key 处理。这是“首个出现占位”的当前政策，不是“首个有效值获胜”。
- 同一条记录通常只记录最先命中的问题，然后 continue；issues 并不承诺列出该行所有可能错误。
- key 只检查字符串且非空，没有 strip，所以只含空白的 key 在这份实现中不自动被拒绝；text 才做 strip。
- `except Exception` 不捕获所有 BaseException 子类；非法 limit 的校验在 try 外，会直接抛 ValueError，不能声称所有错误都被转成 failed 报告。

C20-17 文本版与 C20-19 附件不是逐字相同版本：前者对 limit 使用排除 bool 的 isinstance 检查，后者使用精确 `type(limit) is int`；前者报告构造辅助函数复制外层 mapping/issues，后者直接返回本次局部容器。两者都不提供任意深冻结。归档保存演进差别，不把几个版本拼成一个从未存在过的“原代码”。

### 12.6 C20-18：候选数据与正式活动版本分离

危险写法是先 `published.clear()`，再逐项写 candidate。即使候选合格，中途异常仍可能留下半新半旧状态；其他持有同一 dict 的引用也一起看到 mutation。候选质量合格与提交过程不暴露部分改写，是两个不同问题。

当前有限设计把候选构造、检查放在独立对象中，最后只在一个明确位置切换：

```python
candidate = {
    'revision': catalog['current']['revision'] + 1,
    'mapping': dict(report['mapping']),
}
catalog['current'] = candidate
```

这是脚本核心提交片段，需要前置门禁通过及相应对象，不能作为独立完整程序运行。

| 阶段 | 责任 | 旧活动版本 |
|---|---|---|
| 暂存 | 独立产生候选 mapping / version | 不原地修改 |
| 验证 | 检查状态、error、issues、结构及后续覆盖政策 | 不通过则保留 |
| 提交 | `catalog['current']` 指向 candidate | 旧对象仍可被旧引用读取 |

`old = catalog['current']` 在提交前保存旧对象。提交后 `catalog['current'] is old` 为 False，而 old 的旧映射仍在。报告 mapping 又被 `dict(...)` 浅复制，新活动映射不与报告共享外层 dict；str→str 限定下满足本实验的槽位隔离需求。

这不让活动版本不可变：调用者仍可直接修改新 mapping。也没有数据库 ACID、跨文件原子替换、线程安全或版本冲突控制。单个普通 dict 赋值是本程序的业务提交位置，不是跨系统事务证明。

C20-18 示范函数成功时返回 revision；C20-19/20 上传脚本的成功决策是 `{'published': True, 'reason': None}`，revision 存在 catalog.current。读取报告时应尊重具体版本的返回形状。

### 12.7 C20-19：七组回归中保留两个合同缺口

附件 `contract_regression.py` 的身份由文件内 C20-19 说明、函数组合、七个案例及输出共同确认，对应会话中的 `c20_19_contract_regression.py`；不是只凭文件名相似认定。完整原文见附录 E.1。

```text
A clean         status=complete      scanned=3 issues=0 published=True source_complete=True
B issues        status=complete      scanned=4 issues=3 published=False source_complete=True
C limit 1       status=limit_reached scanned=1 issues=0 published=False source_complete=False
D exact limit   status=limit_reached scanned=3 issues=0 published=False source_complete=False
E failure       status=failed        scanned=1 issues=0 published=False source_complete=False
F empty         status=complete      scanned=0 issues=0 published=True source_complete=True
G shared gap    status=complete      scanned=2 issues=0 published=True source_complete=True
All 7 contract regression cases passed (G demonstrates a known gap).
```

| 案例 | 结果的意义 |
|---|---|
| A clean | 正常全量、无问题，发布新版本，旧对象保留，报告后续 mutation 不改发布副本 |
| B issues | 4 项扫描完成，记录重复/空文本/非法文本 3 个问题，拒绝发布 |
| C limit 1 | 只取得首项，未确认完成，拒绝 |
| D exact limit | 已取 3 项但没有再探测结束，仍 limit_reached，拒绝 |
| E failure | 第二次来源推进报错；scanned=1，mapping 留首项用于诊断，拒绝 |
| F empty | 当前政策允许完整空输入发布；不是 Python 错误，但业务可能不接受 |
| G shared gap | 外部先取走 start，审计只读 quit/ok，却正常 complete 且发布；展示已知覆盖缺口 |

G 是“反例被成功复现”的通过测试，不是“系统没有缺陷”的通过。A—G 全部断言满足，只能证明断言实际表达的行为；未写入断言的业务要求不能被自动证明。

### 12.8 C20-20：工厂、独立 manifest 与显式空资源政策

新接口为：

```text
audit_with_manifest(source_factory, expected_ids, *, allow_empty=False, limit=None)
```

source_factory 传 callable，由审计包装器在推进时请求来源。`fresh_source` 和 `fresh_source()` 不同：前者是生产者，后者是已经创建的某次执行对象。但 callable 也可能返回同一个已用 iterator，因此工厂本身不是独立性的证明。

`expected_ids` 必须来自独立可信的预期清单。不能从本次 observed_ids 生成 expected_ids，再宣称自证无遗漏。row_id 表示输入记录身份；业务 key 可以重复，不能替代唯一的行身份。

覆盖层在原始 row 交给审计核心之前提取 row_id 并记录 observed。它分别计算：

```python
missing = sorted(set(expected_ids) - set(observed))
unexpected = sorted(set(observed) - set(expected_ids))
duplicated_ids = sorted(row_id for row_id, count in Counter(observed).items()
                        if count > 1)
verified = (report['status'] == 'complete'
            and not missing and not unexpected and not duplicated_ids)
```

这是公式片段；完整可运行定义及导入在附录 E.2。

| observed | 对 expected `(0,1,2)` 的解释 |
|---|---|
| `(0,1,2)` | 成员、次数匹配；还要 status=complete |
| `(1,2)` | missing `[0]` |
| `(0,1,2,99)` | unexpected `[99]` |
| `(0,1,2,1)` | duplicated_ids `[1]`；仅比较 set 会漏掉 |
| `(2,1,0)` | 当前 coverage 仍可通过；没有顺序规则 |

本实现先把 expected_ids 物化为 tuple，要求唯一且精确为 int，拒绝 bool；这段清单参数校验失败会直接抛 ValueError，不返回 failed 报告。row_id 同样精确检查 int。traced_source 在 yield 前提取 row_id，若缺少该字段或类型非法，会在审计核心取得完整 row 之前失败，可能不进入核心的 scanned 增量或 invalid-record 分支。加入包装器后，要重新审查“哪里出错、哪层记账”，不能假定旧核心每种输入问题都会以原来的 issues 形式出现。

非空政策检查的是已验证的 expected_ids 为空且 allow_empty 为假时拒绝，理由 empty-not-allowed；它不是通用“任何空 mapping 都允许/拒绝”的独立规则。对本脚本可信报告、非空有效完整输入且 issues 为空的限定，正常会形成非空 mapping。若调用方伪造报告或以后改变过滤规则，门禁保证需要重审。allow_empty 本身未做精确 bool 类型校验，使用真值；不要把没有实现的参数校验也写进保证。

```text
A fresh complete      status=complete      observed=[0, 1, 2]  missing=[]    verified=True  published=True  reason=None
F empty rejected      status=complete      observed=[]         missing=[]    verified=True  published=False reason=empty-not-allowed
F empty allowed       status=complete      observed=[]         missing=[]    verified=True  published=True  reason=None
G previously consumed status=complete      observed=[1, 2]     missing=[0]   verified=False published=False reason=coverage-mismatch
U unexpected ID       status=complete      observed=[0, 1, 2, 99] missing=[]    verified=False published=False reason=coverage-mismatch
D duplicate row ID    status=complete      observed=[0, 1, 2, 1] missing=[]    verified=False published=False reason=coverage-mismatch
L exact limit         status=limit_reached observed=[0, 1, 2]  missing=[]    verified=False published=False reason=limit_reached
All 7 C20-20 contract cases passed.
```

案例 G 仍然可能 status=complete，但 observed=(1,2)、missing=[0]、verified=False，所以被拒绝。L 即使 observed 三个 ID 全齐，status=limit_reached，仍不通过 coverage。完整扫描、成员覆盖和允许发布是不同门槛。

### 12.9 C20-21：四个反例限定 verified 的含义

| 原课反例 | 观察结果 | 被否定的过强推论 |
|---|---|---|
| ID 0 的 text 改为“ 不对应的翻译 ”，ID/key 不变 | complete、verified=True、issues=[]；当前门禁允许发布“ 不对应的翻译 ”strip 后值 | 身份覆盖就等于翻译语义正确 |
| `reversed(ROWS)` | observed=(2,1,0)，verified=True | 成员与次数匹配就等于顺序匹配 |
| 来源只留第一条，expected 也错误地只留 `(0,)` | complete、verified=True，只有 start | 所提供 manifest 覆盖通过就证明真实业务全集正确 |
| 两次 fresh_source 都 yield from 同一个可变 rows | 两个 generator object 不同，消费前 mutation 被两者读取 | 新建执行就等于独立内容快照 |

需要顺序时增加 `observed_ids == expected_ids`；需要必需键时显式检查 `REQUIRED_KEYS <= mapping.keys()`；需要准确翻译则需要独立内容依据。这些是原课讨论的额外合同方向，不是已经全部实现的功能。

### 12.10 五种保证与一条完成状态，各自保持明确

| 要证明的性质 | 现有证据/条件 | 剩余前提 |
|---|---|---|
| 当前迭代完成 | complete 由观察结束生成 | 报告确实来自遵守合同的实现 |
| 来源可信 | 来源工厂约定、独立来源/版本依据 | 工厂和清单不会因名字“fresh”自动可信 |
| 记录身份覆盖 | complete + missing/unexpected/duplicated 均空 | ID 可靠、manifest 独立且完整 |
| 顺序符合要求 | 实际序列与期望序列比较 | 业务是否要求顺序必须明说 |
| 内容正确 | 已实现字段规则，必要时独立语义标准 | 非空字符串不等于翻译正确 |
| 发布合格 | 当时门禁的全部明确条件 | 未实现业务规则、并发/持久化能力不自动成立 |

保持 `audit status`、`coverage verification`、`content validation`、`release policy` 的意义分开。一个布尔字段能证明什么，由计算它的具体条件决定；给它取名 verified，不能扩大它的证明力。

<a id="chapter-13"></a>
## 13. Important Misconceptions and Corrections

### 13.1 真实教学材料纠偏：C20-13 → C20-14

原始会话 M029 末尾的可选选择题，没有把真正结果完整列入选项。M032 在开始下一课时主动更正。该执行顺序下，先从 A 取 start，再 list(A)，再 list(B)，正确结果为：

```python
first == 'menu.start'
remaining_a == ['menu.quit']
remaining_b == []
```

不是两个生成器都得到完整列表，也不是取过首项后 A 必然为空。A/B 共享同一个上游，谁随后推进就拿走剩余项。这是**助手题目/选项设计错误**；未发现用户就该题提交错误答案，不能纳入用户补救清单，也不要求补交。

### 13.2 错误模型、反例和最终稳定规则

下表主要是助手主动展示的错误模型、代码反例与归档归纳，不代表用户实际犯过每一项错误。

| 错误模型 | 最小反例/证据 | 最终规则 |
|---|---|---|
| 调用生成器什么都不做 | 备份 B1 的实参函数已追加事件，缺参数立即 TypeError | 函数体延迟；实参求值和参数匹配不延迟 |
| next 是重新调用函数 | 正式 Q01 第二次产出 7；局部值未重置为 2 | 恢复同一次执行 |
| 两个生成器就有两份数据 | Q02 共享计数；Q11 共享源/meta | 状态、游标、数据所有权分别判断 |
| yield 就是可重复的 return | D1 yield None 成功；return 汇总走终止通道 | 产出暂停与结束不同 |
| 最后一项交付就已经结束 | Q01 F、D2 tail 为空但执行收尾 | 还要推进才能观察结束 |
| END 默认值证明从未失败 | Q10 失败后 next 同样 END | 终态观察不能替代历史异常证据 |
| 生成器表达式创建时冻结所有名字 | Q06 factor 晚读取；C1 原 list mutation | 来源立即选定与外围求值时点分开 |
| 生成器表达式全部延迟 | Source.__iter__ 日志、C2 None 来源 | 最左 iterable 及 iterator 创建立即发生 |
| set/dict 只算最终保留项 | Q05 重复 n=2 仍调用 value | 去重/覆盖不撤销表达式副作用 |
| any/all 会完整审核 | Q07 在 2 处短路；尾部未处理 | 消费取决于决定性条件 |
| 空子迭代完全没有执行 | D2 empty start/end | 零产出不等于零执行 |
| yield from 会复制或并行 | D2 one is first[0] | 同步顺序委托引用 |
| list 失败就什么都没发生 | Q10 已读/emit b，但 tail 无新绑定 | 外部副作用与结果绑定分离 |
| 任意消费者错误都使 g 死亡 | C20-16 的 consumer-error 路径 | 错误在消费者还是生产者很关键 |
| 浅复制自动隔离所有数据 | Q11 新 dict 仍共享 meta.tags | 逐层检查引用 |
| complete 就是业务全集 | C20-19 G 只审计剩余后缀 | 需要独立覆盖证据 |
| ID 集合相同意味着各一次且同序 | C20-20 D 与 C20-21 reversed | 次数和顺序另查 |
| factory 必然新建完整源 | `lambda: shared` | 工厂的行为由合同与实现决定 |
| verified 代表所有正确性 | C20-21 文本替换仍通过 | 只证明明确计算的条件 |
| 七组测试通过意味着没有缺口 | C20-19 G 的反例断言通过 | 测试通过范围等于断言范围 |
| 引用切换就是事务系统 | C20-18 只换内存活动对象 | 不附带并发、文件或数据库保证 |

### 13.3 历史证据中没有的内容，不补成“学习经历”

27 则可读用户主线消息主要是启动要求、继续下一步、正式提交、备份作答请求和归档请求。没有把每个可选自测的用户答案找出来，也没有相应证据支持“用户在某某小课曾答错”。正式批改则明确 11/11 全对、无强制补救。

本档案可以解释常见误推，也可以新增清楚标注的补充实验；不能据此构造不存在的追问、错误、更正对话。教学覆盖、助手演示、用户独立作答、本次运行核验，始终是四种不同来源。


<a id="chapter-14"></a>
## 14. Formal Stage Quiz Review

### 14.1 成绩、范围和状态必须按历史顺序保存

依据：正式发布 M067、用户提交 M068、批改 M070、最终收束 M074，以及正式批改附件全文。

| 事件（+08:00） | 原始记录 | 当时状态 |
|---|---|---|
| 2026-10-17 12:51 | C20-22 完成六核心覆盖审查 | OPEN，尚未正式考试 |
| 2026-10-17 17:53 | 发布 11 题、100 分正式卷 | OPEN，待作答 |
| 2026-10-22 21:40 | 用户明确提交已完成答卷 | 等待严格批改 |
| 2026-10-22 21:42 | 全部小问验收，100/100、11/11 | 考试通过；等待最终收束，暂 OPEN |
| 2026-10-23 10:43 | 最终收束 | **C20 CLOSED，P4 OPEN** |
| 2026-10-23 19:43 | 助手完成备份卷详答并交付 | C20 保持 CLOSED，不新增用户考试成绩 |

正式批改附件首页保留阅卷当时 OPEN 的记录；最终会话的 CLOSED 是后续事件，不是两个来源互相矛盾。归档不篡改早期文件中的历史时点。

| 正式题号 | 得分 | 能力证据 |
|---|---:|---|
| Q01 | 8/8 | 创建、启动、暂停、恢复、收尾 |
| Q02 | 9/9 | 独立局部状态与共享 dict |
| Q03 | 9/9 | return、终止值、StopIteration 错误传播 |
| Q04 | 9/9 | list comprehension 顺序与作用域 |
| Q05 | 10/10 | dict/set、key-value 顺序、副作用 |
| Q06 | 9/9 | genexpr 来源立即与 factor 晚读取 |
| Q07 | 9/9 | any 短路、决定性项目与后续消费 |
| Q08 | 10/10 | yield from 顺序与结束边界 |
| Q09 | 10/10 | 六种工程情形的结构选择 |
| Q10 | 9/9 | 延迟错误、内部取得项、赋值未完成 |
| Q11 | 8/8 | 上游共享与嵌套所有权 |
| **总计** | **100/100** | **11/11 全对；无强制补救** |

批改记录明确不仅核对最终输出，还核对解释是否覆盖暂停位置、引用关系、异常时点和证据范围。本次归档没有重新创设评分标准。历史批改使用 Python 3.13.5；本次重跑使用 3.12.14；两者均不能写成用户 3.14.5 环境实测。

### 14.2 Q01—Q03：执行状态与终止

#### Q01 原题代码、结果与得分依据

```python
events = []


def produce(seed):
    events.append(("start", seed))
    local = seed
    yield local
    local += 5
    events.append(("resume", local))
    yield local
    events.append(("end", local))


g = produce(2)

print("A", events)
print("B", iter(g) is g)
print("C", next(g))
print("D", events)
print("E", next(g))
print("F", list(g))
print("G", list(g))
print("H", events)
```

```text
A []
B True
C 2
D [('start', 2)]
E 7
F []
G []
H [('start', 2), ('resume', 7), ('end', 7)]
```

C、E 分别交付整数 2 和 7。第二次 next 恢复第一次暂停点并更新 local，没有重新把 local 设为 seed。F 虽然得到空列表，却恢复第二次 yield 后语句，记录 end 并耗尽；G 才是已经耗尽后的重复消费。H 的完整事件因而为 start、resume、end。用户对此时点解释完整，8/8。

#### Q02 原题代码、结果与得分依据

```python
shared = {"n": 0}


def count(label, state):
    own = 0
    while own < 2:
        own += 1
        state["n"] += 1
        yield (label, own, state["n"])


a = count("A", shared)
b = count("B", shared)

print("I", a is b)
print("II", next(a))
print("III", next(b))
print("IV", next(a))
print("V", shared)
print("VI", next(b))
print("VII", list(a), list(b))
```

```text
I False
II ('A', 1, 1)
III ('B', 1, 2)
IV ('A', 2, 3)
V {'n': 3}
VI ('B', 2, 4)
VII [] []
```

a/b 是不同执行，own 分别从 0 到 2；state 共享同一个 dict，n 按 A、B、A、B 累积到 4。V 只是当时 shared 内容为 3 的观察，之后还会变为 4。末尾 list 对两者各自完成 yield 后的循环检查，无新产出。用户同时追踪局部与共享状态，9/9。

#### Q03 原题代码、结果与得分依据

```python
def finished():
    yield "item"
    return "receipt"


g = finished()
print("A", next(g))
try:
    next(g)
except StopIteration as exc:
    print("B", exc.value)
print("C", next(g, "END"))
print("D", list(finished()))


def wrong():
    yield "item"
    raise StopIteration("manual")


h = wrong()
print("E", next(h))
try:
    next(h)
except Exception as exc:
    print("F", type(exc).__name__)
```

```text
A item
B receipt
C END
D ['item']
E item
F RuntimeError
```

receipt 来自终止值，不是产出项；所以 list(finished()) 只有 item。bad 的 StopIteration 从生成器体逸出，被转换成 RuntimeError。默认 END 只是结束默认值，不会取回 receipt。用户分清三种通道，9/9。

### 14.3 Q04—Q06：推导式求值与名字读取

#### Q04 原题代码、结果与得分依据

```python
events = []
x = "outside"


def mark(v):
    events.append(("mark", v))
    return v + 1


result = [
    mark(a * b)
    for a in (1, 2)
    for b in (10, 20)
    if a * b >= 20
]

print("A", result)
print("B", events)
print("C", x)

try:
    print("D", a)
except NameError as exc:
    print("D", type(exc).__name__)
```

```text
A [21, 21, 41]
B [('mark', 20), ('mark', 20), ('mark', 40)]
C outside
D NameError
```

组合按外层 a、内层 b 顺序为 (1,10)、(1,20)、(2,10)、(2,20)。第一对被条件过滤；后三对 mark 输入 20、20、40，结果 21、21、41。外部 x 不变；a 没有泄漏，读取触发 NameError，打印分支捕获后输出异常类型。用户没有把表达式写在前面误当成先执行，9/9。

#### Q05 原题代码、结果与得分依据

```python
events = []


def make_key(n):
    events.append(("key", n))
    return "dup" if n < 3 else "other"


def make_value(n):
    events.append(("value", n))
    return n * 10


mapping = {
    make_key(n): make_value(n)
    for n in (1, 2, 3)
}

unique = {
    make_value(n)
    for n in (1, 2, 2)
}

print("A", mapping)
print("B", unique == {10, 20})
print("C", events)
```

```text
A {'dup': 20, 'other': 30}
B True
C [('key', 1), ('value', 1), ('key', 2), ('value', 2), ('key', 3), ('value', 3), ('value', 1), ('value', 2), ('value', 2)]
```

每项先 make_key 再 make_value；dup 的第一次结果 10 被第二次结果 20 覆盖，但两个计算都有事件。set 后半段的重复 2 也调用 value，最终 unique 与 {10,20} 相等。用户说明了结果去重与过程副作用的区别，10/10。

#### Q06 原题代码、结果与得分依据

```python
events = []


def get_source():
    events.append("source-called")
    return [1, 2, 3]


factor = 10
threshold = 1

g = (
    n * factor
    for n in get_source()
    if n > threshold
)

print("A", events)

factor = 5
print("B", next(g))

factor = 7
print("C", list(g))
print("D", list(g))
print("E", events)
```

```text
A ['source-called']
B 10
C [21]
D []
E ['source-called']
```

get_source 在创建期只调用一次。消费首项时 factor 已为 5，所以 2×5=10；消费余项时 factor 又为 7，所以 3×7=21。重读同一个已耗尽 g 得空。用户没有把 source 的立即求值和 factor 的晚读取混为一谈，9/9。

### 14.4 Q07—Q08：消费者和委托的暂停位置

Q07 的原代码、全部输出与逐时点表见第 7.2 节，不在此重复。any 已消费 0 和 2，返回 True 时生产者仍停在 2 的 yield，after 2 尚未执行；之后 next 才交付 3，list 再完成 after 3/done。用户完整解释这些边界，9/9。

#### Q08 原题代码、结果与得分依据

```python
events = []


def child(label, data):
    events.append(("child-start", label))
    for value in data:
        events.append(("child-yield", value))
        yield value
    events.append(("child-end", label))


def outer():
    events.append("outer-start")
    yield "HEADER"
    yield from child("A", (1, 2))
    events.append("between")
    yield from []
    yield "FOOTER"
    events.append("outer-end")


g = outer()
print("A", next(g))
print("B", events)
print("C", next(g))
print("D", next(g))
print("E", next(g))
print("F", list(g))
print("G", events)
```

```text
A HEADER
B ['outer-start']
C 1
D 2
E FOOTER
F []
G ['outer-start', ('child-start', 'A'), ('child-yield', 1), ('child-yield', 2), ('child-end', 'A'), 'between', 'outer-end']
```

HEADER 首先交付，子 A 尚未启动；后两次 next 交付 1、2。请求 FOOTER 的那次推进先让 A 正常结束、记录 between，再跨过空 list 委托，然后交付 FOOTER。最后 list 才执行 outer-end。空 list 不会作为一个项目输出。用户推导完整，10/10。

注意此正式题的空子段是直接委托空列表，没有自定义 start/end 日志；备份 D2 的空子段是有日志的 child 生成器，才会出现 empty start/end。不能把不同程序的日志相互搬用。

### 14.5 Q09：六种工程情形

| 情形 | 原题合同 | 正式答案的结构选择及理由 |
|---|---|---|
| A | 即刻返回全部启用 key，保序、允许重复、可复遍历 | list comprehension；结果是完整 list |
| B | 唯一命名空间，不要求顺序 | set comprehension；示意假设记录有 namespace 字段 |
| C | 完整 key→text，允许后值覆盖；再讨论禁止重复 | 允许覆盖用 dict comprehension；禁止重复则显式 seen/冲突检查并报错 |
| D | 是否至少有一条空白，找到即可停 | any 配合 genexpr |
| E | 多步骤规范化、continue、局部计数、逐项暂停 | generator function |
| F | 一次性来源，一遍完整构造 mapping 与 issues，返回最终报告 | 普通函数中的显式 for；不能先 any 消费前缀再假装余下推导式是全量 |

题 B 的字段假设在答案中明确，批改接受，不产生扣分。题 F 必须包括 any 可能短路或耗尽、两者都会改变共享上游后续范围的解释。六情形全部符合合同，10/10。

### 14.6 Q10—Q11：失败与所有权

#### Q10 原题代码、结果与得分依据

```python
events = []


def normalize(records):
    for key, raw in records:
        events.append(("read", key))
        if not isinstance(raw, str):
            events.append(("bad", key))
            raise TypeError(key)
        result = (key, raw.strip())
        events.append(("emit", key))
        yield result


records = [
    ("a", " A "),
    ("b", " B "),
    ("c", None),
    ("d", " D "),
]

g = normalize(records)
first = next(g)

try:
    tail = list(g)
except TypeError as exc:
    caught = type(exc).__name__

print("A", first)
print("B", caught)
print("C", events)
print("D", next(g, "END"))
```

```text
A ('a', 'A')
B TypeError
C [('read', 'a'), ('emit', 'a'), ('read', 'b'), ('emit', 'b'), ('read', 'c'), ('bad', 'c')]
D END
```

first 保存 a；list 在内部取得 b 后读 c，发现 None，记录 bad 并 TypeError。tail 未成功绑定，d 未读。之后 END 只说明该生成器没有下一项，不表示完整成功。已存在的 first 和事件副作用保留。用户准确区分生产者交付、list 内部收集与调用方赋值，9/9。

#### Q11 原题代码、结果与得分依据

```python
records = [
    {"key": "a", "meta": {"tags": []}},
    {"key": "b", "meta": {"tags": []}},
]


def project(source):
    for record in source:
        yield {
            "key": record["key"],
            "meta": record["meta"],
        }


upstream = iter(records)
p = project(upstream)
q = project(upstream)

x = next(p)
y = next(q)
x["meta"]["tags"].append("changed")

print("A", x["key"], y["key"])
print("B", x is records[0])
print("C", x["meta"] is records[0]["meta"])
print("D", records[0]["meta"]["tags"])
print("E", list(p), list(q))
```

```text
A a b
B False
C True
D ['changed']
E [] []
```

p、q 共享 source，分别取得 a、b；project 新建外层 dict，却原样复用 meta。append changed 修改源嵌套列表。随后两者都无剩余项，不表示它们分别完整遍历过两条。独立游标与深度适当的复制解决不同问题。用户解释两种隔离目标，8/8。

### 14.7 备份卷是补充复盘，不是第二次用户成绩

备份请求 M075 明确让助手审读并在原答题区详答；M076 交付已作答版。11 题合计 100 分是该卷的命题总分，不是已经批给用户的第二个 100 分。

| 备份题 | 分值 | 补充价值与本档案落点 |
|---|---:|---|
| A1 | 6 | 函数/执行/产出对象的四个 is 判断；最后一次 yield 与结束；第 2 节 |
| A2 | 6 | 审查四条过强流式承诺；本节下文 |
| B1 | 9 | 实参事件先发生、缺参立即失败、旧绑定、后续源 mutation；第 2 节与附录 A |
| B2 | 9 | 局部重绑、新外层 dict、共享 tags、未产出的末次计算；第 3 节 |
| C1 | 8 | 立即选择来源、延迟读配置、传入标量参数；第 6.2 节 |
| C2 | 8 | None 来源导致创建/推进不同时点失败，404 变体；第 6.3 节 |
| D1 | 8 | yield None、第一次终止值、重复结束与 list 丢弃汇总；第 4.2 节 |
| D2 | 8 | 一次推进跨 A 结束、空子段和 B 启动；第 8.2 节 |
| E1 | 10 | break、共享上游、重新包装仍不重放；下文 |
| E2 | 10 | manual/list/eager 的不同残留效果；第 11.6 节 |
| F1 | 18 | 有限流式实现、所有权及四组内存断言；第 11.8 节、附录 F |

A2 四条承诺的审查结论：

1. **“生成器调用一定完全不做工作”不成立。** 实参求值和参数检查先发生；普通包装函数也可能先做工作。
2. **“每项新建 dict 就得到无共享数据”不成立。** 嵌套可变对象仍可能引用旧对象；必须写明复制深度。
3. **“生成器一定更快且总体恒定内存”不成立。** 需要真实工作负载与性能证据；上游、缓存、持有引用、物化消费者都影响内存。本章不代替 C21 测量。
4. **“暂停期间数据冻结”不成立。** 状态保留不等于源对象快照；未读取字段会看到之后允许发生的 mutation。

#### E1 的原程序与实际输出

```python
def select(rows, label, events):
    for row in rows:
        events.append((label, "read", row["key"]))
        if row["text"].strip():
            yield row
    events.append((label, "end"))

def keys(rows):
    return [row["key"] for row in rows]

rows = [
    {"key": "a", "text": " A "},
    {"key": "blank", "text": "  "},
    {"key": "b", "text": " B "},
    {"key": "c", "text": " C "},
]
events = []
upstream = iter(rows)
left = select(upstream, "L", events)
for head in left:
    break
after_break = tuple(events)

right = select(iter(upstream), "R", events)
first_right = next(right)
middle = tuple(events)

tail_left = list(left)
after_left = tuple(events)
tail_right = list(right)
reused = list(select(upstream, "N", events))
replayed = list(select(iter(rows), "F", []))

print(head["key"], first_right["key"])
print(keys(tail_left), keys(tail_right), keys(reused), keys(replayed))
print(events)
```

```text
a b
['c'] [] [] ['a', 'b', 'c']
[('L', 'read', 'a'), ('R', 'read', 'blank'), ('R', 'read', 'b'), ('L', 'read', 'c'), ('L', 'end'), ('R', 'end'), ('N', 'end')]
```

L 在 for/break 中拿到 a；R 的首次 next 为取得有效项而跨过 blank，交付 b；list(L) 取得 c 并 end；R 后续只执行 end；对已耗尽同一 source 再建立 N 也只 end。只有从可重遍历 rows 新建来源的 F 才重新得到 a、b、c。四个空/非空结果对应不同执行，不可只看某个空列表就概括“函数没运行”。

备份卷原详答保留了合同、身份、时间线与异常边界。本档案在主题处使用其代码和解释，但不把它当作来自用户的独立答题能力证据。

<a id="chapter-15"></a>
## 15. C20 Final Mental Model

### 15.1 一张可反复使用的推理表

| 推理步骤 | 当场写下的事实 | 最容易遗漏的反问 |
|---|---|---|
| 源码结构 | 哪个 def 自身含 yield？哪个只是 return genexpr？ | 函数对象与返回对象混了吗？ |
| 创建 | 参数/来源表达式立即做了什么？iterator 何时取得？ | “lazy”是否掩盖了创建副作用？ |
| 绑定 | 每个名字、参数、dict 槽位具体指向哪个对象？ | 这是复制还是新增引用？ |
| 推进 | 直接/间接 next 的消费者是谁？ | 是否还有第二个消费者共用源？ |
| 路径 | for/if 顺序、跳过项、内外层委托 | 一次输出前实际扫描了几项？ |
| 暂停 | yield 后哪些语句尚未运行？ | 最后一项已交付是否被误当成结束？ |
| 修改 | mutation 沿哪条共享引用传播？重绑只改变哪里？ | 日志保存的是值还是可变对象引用？ |
| 结束/异常 | return、自然末尾、生产者异常还是消费者异常？ | 下游默认值能否区分此前路径？ |
| 结果 | 外部保存了什么？内部临时收集过什么？赋值完成没？ | 异常前副作用被错误地“回滚”了吗？ |
| 证据 | 当前后缀、原始身份、顺序、内容、发布分别验证了什么？ | 是否凭一个 complete/verified 夸大结论？ |

### 15.2 六项核心的最终归纳

- **对象：** def 建立函数；成功调用建立一次执行的 generator object；yield 交付普通对象引用。
- **状态：** next 启动或恢复，yield 保留本次局部绑定与位置；不同执行可共享同一可变对象。
- **终止：** return/自然末尾走终止通道；yield None 仍是一项；未处理业务异常关闭本生成器，但不自动关闭所有关联来源。
- **表达式：** comprehension 按 for/if 顺序运行；dict 先 key 后 value；genexpr 最左来源立即、其余按实际推进；隔离绑定不等于复制内容。
- **委托：** yield from 同步转交子项；空子段可以执行代码；子结束后外层继续，可能同一次 next 跨多个边界。
- **工程：** 返回结构、全量或局部消费、复读、错误时点、所有权和发布条件由合同决定；语言特性不会自动补齐业务保证。

### 15.3 快速复习检查清单

- [ ] 能在代码中标出函数对象、生成器对象、上游 iterator、产出对象四种角色。
- [ ] 能说明生成器创建时的参数求值、绑定/匹配，以及尚未执行的体内语句。
- [ ] 能在每次 next 后写出暂停点、局部状态、共享对象内容和下一次先执行哪句。
- [ ] 能区分最后一次产出、正常结束、异常终止及已关闭后的再次 next。
- [ ] 能给出 return 值与 yield 值的不同去向，解释 list 为什么不收终止值。
- [ ] 能展开多个 for/if，区分计算顺序、作用域、去重/覆盖和副作用。
- [ ] 能分别分析 genexpr 的立即来源、晚读取名字、源 mutation 与来源重绑。
- [ ] 能对 next/list/sum/any/all 写出实际消费范围，包括决定性项目。
- [ ] 能解释 yield from 的子创建、子启动、子暂停、子结束和外层恢复。
- [ ] 能指出新生成器、新游标、新外层容器、嵌套隔离、快照的不同。
- [ ] 能说明 RHS 失败后旧绑定、已交付项、内部临时结果、日志和源游标的状态。
- [ ] 能为 complete/coverage/发布逐项写出证据及前提，不把它们互相替代。

这些是复盘入口，不是新增必交练习。C20 的正式完成状态已经是 CLOSED。后期工程脚本可作为可选研究材料保留，P4 的最终收束继续由 C21 承担。

<a id="chapter-16"></a>
## 16. Artifacts and Source Index

### 16.1 本次实际取得的文件与身份

| 来源标识 | 本次文件名 | 角色及取得情况 |
|---|---|---|
| T | `LearningPython — C20 完整章节知识归档任务.md` | 本次真正任务 prompt，全文读取；不是历史学习成绩证据 |
| S | `C20_COMPREHENSIONS_REVISITED_AND_GENERATORS_STARTUP_TEMPLATE_bak(1).md` | 启动模板全文；规定环境、六项目标、范围和关闭条件 |
| F | `stage_quiz_comprehensions_revisited_and_generators_graded(1).md` | 正式题干、用户作答、逐题批注及总分全文 |
| B | `stage_quiz_comprehensions_revisited_and_generators_bak_answered(1).md` | 不同的备份卷，含原题与助手完整详答全文 |
| R19 | `contract_regression.py` | C20-19 合同回归原脚本全文；内容身份对应历史 `c20_19_contract_regression.py` |
| R20 | `input_integrity.py` | C20-20 输入完整性原脚本全文；内容身份对应历史 `c20_20_input_integrity.py` |

两份脚本按实际代码、docstring、函数结构、七组测试及会话输出确认身份，没有只按名字合并。附录 E 保留上传版本的源码；原历史命名与上传短名均保留在索引中。

用户说明两份卷均是在不修改原题的基础上批改或作答，因此未另外上传空白原卷。当前能直接读取两份组合文件中的完整题干，不把“未另上传空白卷”夸大为“没有题目”。但是没有独立空白文件可做逐字差分，本档案不额外宣称完成了原卷与组合卷的字节级同一性鉴定。

### 16.2 官方资料索引

以下主要使用 `python/cpython` 官方仓库 `v3.14.5` 固定标签的文档源。公开 `/3.14/` 文档此次显示已经滚动到 3.14.9，因此没有把该路径无条件写成“3.14.5 页面”。正文所有规范结论均为中文转述；不复制大段官方文本。

| 标识 | 官方来源 | 本档案核查的内容 |
|---|---|---|
| O1 | [Expressions — v3.14.5](https://github.com/python/cpython/blob/v3.14.5/Doc/reference/expressions.rst) | comprehension 作用域与顺序、dict key/value、genexpr 最左来源与 iterator、yield/yield from、暂停恢复 |
| O2 | [Built-in Functions — v3.14.5](https://github.com/python/cpython/blob/v3.14.5/Doc/library/functions.rst) | any/all/next/map/filter/sum 的 API；3.14 新增 map strict |
| O3 | [Simple Statements — v3.14.5](https://github.com/python/cpython/blob/v3.14.5/Doc/reference/simple_stmts.rst) | return 的生成器终止值、赋值与绑定 |
| O4 | [Built-in Exceptions — v3.14.5](https://github.com/python/cpython/blob/v3.14.5/Doc/library/exceptions.rst) | StopIteration.value、生成器中的 StopIteration 转换 |
| O5 | [Built-in Types — v3.14.5](https://github.com/python/cpython/blob/v3.14.5/Doc/library/stdtypes.rst)；[copy — v3.14.5](https://github.com/python/cpython/blob/v3.14.5/Doc/library/copy.rst) | iterator 自身身份与持续耗尽、容器行为；浅/深复制 |
| O6 | [PEP 709 — Inlined comprehensions](https://peps.python.org/pep-0709/) | 3.12 起 CPython 容器推导式内联；不把绑定隔离等同独立运行 frame |

官方源码版本标识（文件 blob SHA，不是本地附件 SHA256）：

```text
expressions.rst   42b13b61e534cdc3e6866d373a38fe95007972c4
functions.rst     4b849770c1936ac0dc0a90bfb4fd72025d127001
simple_stmts.rst  c990f89bfc2da3fe129f625c4c50f68fdf9f3db9
exceptions.rst    31c3bb7f13fee309430423ec4b7c2d3ccd3ffdfe
stdtypes.rst      37b940a07e6cc0d4fcf3ebd71789865860638bfb
copy.rst          121c44a16ad43b9d46a7e05f51d56706e8a77e3d
```

### 16.3 仅知道名称或交付事件、未取得独立全文的工件

| 工件 | 实际证据 | 本档案处理 |
|---|---|---|
| 正式空白卷 `stage_quiz_comprehensions_revisited_and_generators.md` | 发布消息存在；题干嵌在 F 内 | 以 F 原题及作答/批注归档；不伪称另读空白文件 |
| 历史独立已作答正式卷 | 提交消息存在；作答嵌在 F 内 | 足以追踪正式答题与评分；未独立做版本差分 |
| 备份空白卷 `stage_quiz_comprehensions_revisited_and_generators_bak.md` | 用户请求及 B 内题干 | 以 B 归档，不与正式卷合并 |
| `C21_BENCHMARKING_AND_FUNCTION_PITFALLS_STARTUP_TEMPLATE.md` | M074 明确记录生成唯一模板及链接 | 本次未取得独立文件全文；只记录交接事件，不重建、不开展 C21 |
| 用户本地练习与运行记录 | 未提供独立本地日志 | 不宣称用户本地已执行每个可选实验 |

可将本笔记与正式批改卷、备份详答和两份脚本一起放入章节目录 `practice/P4_Functions_and_Generators/C20_Comprehensions_Revisited_and_Generators/`。目录建议不改变任何工件的证据身份。


<a id="appendix-a"></a>
## Appendix A. Execution Timelines

### A.1 备份 B1：完整的调用失败与延迟执行锚点

以下为原附件 B1 原题代码与本次重跑结果；第 2 节另有更短的归档重建例子。

```python
events = []

def pick(row):
    events.append(("argument", row["key"]))
    return row

def emit(row, events):
    events.append(("body", row["key"]))
    yield row
    events.append(("finish", row["key"]))

row = {"key": "menu.start"}
rejected = "old"
try:
    rejected = emit(pick(row))
except TypeError:
    events.append(("caught", "call"))

stream = emit(pick(row), events)
created = tuple(events)
row["key"] = "menu.continue"
item = next(stream)
started = tuple(events)
remaining = list(stream)

print(rejected)
print(created)
print(item["key"], item is row)
print(started)
print(remaining, events)
```

```text
old
(('argument', 'menu.start'), ('caught', 'call'), ('argument', 'menu.start'))
menu.continue True
(('argument', 'menu.start'), ('caught', 'call'), ('argument', 'menu.start'), ('body', 'menu.continue'))
[] [('argument', 'menu.start'), ('caught', 'call'), ('argument', 'menu.start'), ('body', 'menu.continue'), ('finish', 'menu.continue')]
```

| 顺序 | 操作 | events / 绑定的变化 | 尚未发生 |
|---:|---|---|---|
| 1 | 求第一次 `pick(...)` 实参 | 记录 argument/menu.start | 生成器 body |
| 2 | 缺少必须参数的调用 | TypeError；捕获记 caught/call；rejected 保持 old | 没有把失败调用结果绑定给 rejected |
| 3 | 第二次完整调用 | 再记一次 argument；创建成功 | body/finish |
| 4 | 改源 key | dict 现在是 menu.continue | 已保存的 argument 事件字符串仍是 menu.start |
| 5 | 第一次 next | body 读当前 key；交付原 dict；item 身份相同 | finish |
| 6 | list 剩余 | 恢复后 finish、结束；返回空列表 | 不再产出新项目 |

created、started 采用 tuple(events) 保存各自时点的事件序列，后续 append 不会增加这些 tuple 的长度；其中元素若引用可变对象仍需另查。本题事件保存字符串/元组，准确保留当时 key 文本。

### A.2 一次处理失败的四个视角

以正式 Q10 为锚点：

| 层 | 已完成 | 未完成 |
|---|---|---|
| 上游迭代 | a、b、c 已被取走 | d 未被取走 |
| 生产者 | a、b 已 emit/yield；c 已 read/bad | 没有 c/d 产出，没有正常尾部 |
| list 临时容器 | 内部取得 b | 未成功返回该容器 |
| 调用方 | first=a 已绑定；捕获 TypeError；可看 events | tail 此次绑定未完成 |

这四行不能压成“只得到 a，所以只处理了 a”，也不能压成“生产过 b，所以 tail 必须能取到 b”。

### A.3 末项之后仍需推进的三个来源

| 实验 | 已交付末项后的暂停点 | 下一次推进才发生 |
|---|---|---|
| C20-1 emit | 第二次 yield ui.quit | after-yield 2、body-end、return done |
| 正式 Q01 | 第二次 yield local=7 | end 事件、自然结束 |
| 备份 D2 | B 的 yield b；外层在委托 B | B resume/end、outer end |

“没有新产出”只描述本次结果数量；不能据此删除执行时间线中的收尾工作。

### A.4 异常时点与来源类型对照

| 结构 | 来源表达式错误 | 元素处理错误 | 结果绑定 |
|---|---|---|---|
| list comprehension | 表达式求值期间 | 同一次构建期间 | RHS 全部成功才完成 |
| genexpr | 最左来源/iter 获取时可立即失败 | 后续推进时 | 创建成功可先绑定 g；之后消费结果的赋值仍可能失败 |
| generator function | 调用方实参可立即失败；体内来源延迟 | 体内实际到达时 | 调用成功先绑定 g；不承诺消费成功 |
| 普通函数 return genexpr | 包装体先运行，再创建 genexpr | genexpr 消费时 | 普通函数返回后绑定返回对象 |
| 普通函数返回 list | 调用时执行体内构建 | 调用时暴露 | 函数成功返回才交完整列表；无自动副作用回滚 |

<a id="appendix-b"></a>
## Appendix B. Object and Reference Diagrams

### B.1 备份 B2 检查点 I：新执行、新字典和旧 tags

```mermaid
flowchart TD
    AB["original、a、b"] --> D0["D0：text=Begin"]
    R["right 局部 record"] --> D0
    L["left 局部 record、c"] --> D2["D2：text=Begin!"]
    D0 --> T0["T0：tags 为 ui、reviewed"]
    D2 --> T0
    S["调用方 source"] --> D1["D1：text=Detached"]
    D1 --> T1["T1：独立空列表"]
```

图中的 a/b 指向同一 dict；c 是另一个 dict；D0/D2 共享 T0。对 source 的重绑只移动 source 这条引用，不移动 a/b/right 的引用。图省略了非关键对象，不表示这些就是全部内部实现。

### B.2 两个包装器共享一次性上游

```mermaid
flowchart TD
    A["消费者 A"] --> GA["生成器 A：独立暂停点"]
    B["消费者 B"] --> GB["生成器 B：独立暂停点"]
    GA --> I["同一个 source iterator"]
    GB --> I
    I --> R["原始 rows"]
```

谁推进，谁从 I 的当前位置拿下一项。GA 与 GB 的对象身份不同，不能让 I 的消费位置分裂。

### B.3 发布前构造候选，发布后保留旧对象

```mermaid
flowchart TD
    REP["report.mapping"] --> COPY["dict 浅复制"]
    COPY --> NEW["新版本与新 mapping"]
    CAT["catalog.current 提交后"] --> NEW
    OLDREF["提交前保存的 old"] --> OLD["旧版本与旧 mapping"]
    KEEP["旧读取方的引用"] --> OLD
```

提交改变活动槽位的引用；没有逐项清空旧 dict。报告与新 mapping 外层隔离，在 str→str 限定下满足本实验要求；新 mapping 仍可被直接修改，不是自动不可变对象。

<a id="appendix-c"></a>
## Appendix C. Python 3.14.5 Notes

### C.1 五类事实分层

| 层次 | 本章例子 | 应采用的依据 |
|---|---|---|
| 语言语义 | yield 暂停、return 终止值、作用域、表达式求值 | 固定版本语言参考 O1/O3 |
| 内置/标准库 API | next 默认值、any/all、map strict、copy | O2/O4/O5 |
| CPython 实现 | PEP 709 内联及 frame 差异 | O6；不推广为所有实现内部布局 |
| 具体实跑 | 某段代码在本次实际环境的 stdout/assert | 运行记录的解释器版本 |
| 项目业务规则 | complete 字段、allow_empty、必需 key、发布 revision | 当前脚本与明确合同 |

### C.2 本次实际核验范围

本次解释器：**CPython 3.12.14**。没有安装或假装使用 3.14.5，没有操作用户 Windows 虚拟环境。关键语言规则另与官方 `v3.14.5` 文档核对；这不能替代“相同代码确实在 3.14.5 运行过”的证据，两者在本档案中明确分开。

| 核验对象 | 本次实际动作与结果 |
|---|---|
| 正式卷 Q01—Q08、Q10、Q11 | 提取 10 段原题代码分别执行；stdout 与批改卷对应输出逐字比较通过（仅去除首尾空白） |
| 备份 B1—B2、C1—C2、D1—D2、E1—E2 | 8 段原题代码分别执行；打印结果已与答案复核；B2/D2 额外检查事件、身份和状态 |
| 备份 A1 | 执行原题，并检查 4 项身份关系 |
| 备份 F1 | 执行原实现及全部四组原断言，通过 |
| C20-1、C20-15 | 两段原始综合代码执行，输出与原教学记录复核一致 |
| C20-12 | 原数据与处理器合并执行；归档断言核验创建、首项、全量和第五条失败路径 |
| R19 / R20 | 原脚本各自执行，均报告七组案例通过；R19 的 G 保留为已知缺口反例 |
| C20-21 | 用 R20 核验原课三个覆盖反例：文本替换、逆序、清单与来源共同缺失；归档断言通过 |
| 正文归档重建/补充代码 | 14 段标记代码执行；其中 12 段与紧随的明确输出比较通过，其余为定义/对照示意 |
| 版本敏感行为 | v3.14.5 官方文档核验；map strict 未作为 3.12 可运行用例 |

正式 Q09 是结构选择题，不把它算成某段固定原程序的 stdout 测试。备份 A2 同理。无打印的 A1/B2/D2 需要检查命名空间中的身份、事件和结果，不能用“无异常”假装证明全部答案；本次对此增加了明确标注为归档核验的断言。

历史 M049、M053、M070、M076 明确提到相应核验使用 **Python 3.13.5**。本档案保留该事实，不把历史 3.13.5、本次 3.12.14 与学习目标 3.14.5 混成一个版本。其余教学文字中的示例，也不统一改写成“所有原始代码都曾在某指定版本运行”。

### C.3 版本敏感点

| 行为 | Python 3.14.5 的准确处理 |
|---|---|
| dict comprehension key/value 顺序 | 先 key 后 value；3.8 起明确 |
| map/filter 返回值 | Python 3 返回惰性 iterator；不能套用旧版“直接列表”模型 |
| `map(..., strict=True)` | 3.14 新增；本次只做 3.14.5 文档核验，不在 3.12 上冒充执行 |
| 生成器内 StopIteration 逸出 | 转为 RuntimeError；正常结束使用 return/自然末尾 |
| 容器 comprehension 的绑定隔离 | 仍成立；CPython 3.12+ 的内联不要求独立运行 frame |
| genexpr 最左来源 | 创建时立即求值并取得 iterator；其余表达式按推进执行 |
| iterator 耗尽后 | 合规 iterator 之后应持续报告 StopIteration；具体生成器不会自动重启 |

没有在正文给出“生成器总是更快”“某结构一定更省总体内存”等结论。由于缓存、消费者物化、来源成本和持有引用不同，性能必须另按后续 C21 范围做真实测量。

### C.4 用户环境的复跑入口

原启动模板要求显式使用项目的 `.venv-py314`。在用户本地项目根目录，可按实际保存文件名运行：

```powershell
.\.venv-py314\Scripts\python.exe --version
.\.venv-py314\Scripts\python.exe .\contract_regression.py
.\.venv-py314\Scripts\python.exe .\input_integrity.py
```

如果采用历史长文件名，则相应替换脚本路径。本档案附录代码可保存成对应文件，也可使用已有上传脚本。上述是复跑指令，不是本次已经执行过的用户本地操作。

模板曾提醒未激活环境时裸 python 可能落到其他版本、IDE 的 SDK 显示也不必然等于真实解释器。当前是否如此需要本地实际输出确认，不能把历史环境提醒写成今天已检测到的事实。

<a id="appendix-d"></a>
## Appendix D. Source Coverage and Evidence Limitations

### D.1 采集过程与计数口径

本次取得分享页返回的原始页面数据，恢复其中当前可见线性对话的文本字段，再按消息身份及完整包含关系去除重复分段。不是从页面标题猜测内容，也不是只检索最后几轮。

页面包含 583 个数据节点，但其中有工具/平台节点等，**不能把 583 写成可读用户与助手消息数**。抽取到 78 个非空主对话候选文本：27 则实质用户消息、1 条自定义指令不可用占位、44 个助手最终回复节点、6 条插件输出脱敏占位。44 个最终回复节点中有 17 个是被对应更完整回复包含的重复分段，合并后保留 27 篇完整助手正文。实质主线因此为 27+27=54 则。

另外读取到 26 条实质进度文字，以及 1 条代码已脱敏占位；这些不混入 54 则主线计数。占位说明某些工具或代码内容没有公开，不能被写成完整原输出。源数据时间戳换算为 +08:00，表中日期时间是消息记录时间，不是用户本地文件修改时间。

最早实质用户消息 M001：2026-10-02 17:55:28 +08:00，要求按启动模板开始 C20 并明确 Python 3.14.5。最晚完整助手消息 M078：2026-10-23 20:00:29 +08:00，提供本次归档任务的操作建议与 prompt。公开分享的生成时间和原始会话开始时间不同，本档案没有混用。

### D.2 C20-1—C20-22 逐课覆盖表

以下 **22/22** 只表示明确列出的 22 个原子步骤均取得原始正文；不是“整个账户或所有历史版本 100% 采集”。没有哪一课仅靠摘要重建。

| 步骤 | 来源与日期（+08:00） | 原始内容 | 主要归档位置 |
|---|---|---|---|
| C20-1 | M003 · 2026-10-02 | 已取得全文：创建、三类对象、首次推进 | 2、3、4 |
| C20-2 | M005 · 2026-10-02 | 已取得全文：独立局部状态与共享引用 | 3、10 |
| C20-3 | M007 · 2026-10-03 | 已取得全文：return、终止值与耗尽 | 4 |
| C20-4 | M009 · 2026-10-04 | 已取得全文：comprehension 求值顺序 | 5 |
| C20-5 | M011 · 2026-10-04 | 已取得全文：comprehension 作用域 | 5.5 |
| C20-6 | M013 · 2026-10-04 | 已取得全文：for/map/filter 与结构选择 | 9 |
| C20-7 | M015 · 2026-10-05 | 已取得全文：genexpr 创建时点 | 6.1 |
| C20-8 | M017 · 2026-10-05 | 已取得全文：晚读取、来源重绑与 mutation | 6.2 |
| C20-9 | M019 · 2026-10-06 | 已取得全文：消费者与短路 | 7 |
| C20-10 | M021 · 2026-10-06 | 已取得全文：genexpr 与 generator function | 6.4、9 |
| C20-11 | M023 · 2026-10-07 | 已取得全文：最小 yield from | 8 |
| C20-12 | M026 · 2026-10-08 | 已取得全文：有限本地化流式管线 | 11.1—11.4 |
| C20-13 | M029 · 2026-10-08 | 已取得全文：复遍历、共享源、空输入、所有权 | 10、11、13.1 |
| C20-14 | M032 · 2026-10-09 | 已取得全文：纠正错误选项、六维合同 | 9.3—9.4、13.1 |
| C20-15 | M036 · 2026-10-09 | 已取得全文：双消费者综合执行审查 | 11.5 |
| C20-16 | M041 · 2026-10-14 | 已取得全文：最小测试与证据强度 | 11.7、12.2 |
| C20-17 | M044 · 2026-10-15 | 已取得全文：审计 complete/limit_reached/failed | 12.3—12.5 |
| C20-18 | M046 · 2026-10-15 | 已取得全文：暂存、验证、提交 | 12.6 |
| C20-19 | M049 · 2026-10-16 | 已取得全文：七组合同回归与 F/G 缺口 | 12.7、附录 E.1 |
| C20-20 | M053 · 2026-10-16 | 已取得全文：来源工厂、manifest、非空政策 | 12.8、附录 E.2 |
| C20-21 | M056 · 2026-10-16 | 已取得全文：身份、内容、顺序和来源的边界 | 12.9—12.10 |
| C20-22 | M062 · 2026-10-17 | 已取得全文：六核心覆盖与正式范围审查 | 0、14.1、15 |

### D.3 测验、交接与归档事件覆盖

| 来源 | 内容 | 状态 |
|---|---|---|
| M001 | 启动与版本要求 | 原始用户正文已读 |
| M004—M064 中各继续指令 | 按既定原子步骤继续、不重复、不提前收束 | 原始用户正文已读；不伪构造额外概念追问 |
| M067 | 正式卷发布与六核心映射 | 原始助手正文已读 |
| M068 | 用户正式提交 | 原始用户正文已读 |
| M070 + F | 全题评分、解释核验、100/100 | 原始正文及完整附件均已读 |
| M072/M074 | 请求继续、最终收束、C21 模板交接 | 原始正文已读；C21 模板独立文件未取得 |
| M075/M076 + B | 备份详答请求、交付、全部题干和答案 | 原始正文及完整附件均已读 |
| M077/M078 + T | 提出完整归档需求、建议及本次任务 | 原始正文及附件已读；不作为新教学或考试 |

### D.4 仍然存在的证据边界

1. **公开分享范围之外：** 没有账号全量导出可证明未分享分支、删除/编辑前版本均已采集。结论限定于当前公开可见线性主线。
2. **工具脱敏：** 分享中的部分工具输出和代码被替换为占位。本次有完整上传脚本与答卷，可重跑重要代码，但不把新 stdout 冒充当年的原始工具日志。
3. **独立原卷/答卷版本：** 两份组合卷提供完整题目及答案；没有另外取得独立空白卷和历史提交版做逐字比对。用户本次明确说明了未重复上传原因。
4. **C21 模板：** 可确认已生成唯一交接模板的事件，不能确认其独立文件全部字句；本任务也不要求重建下一章。
5. **用户本地执行：** 没有用户虚拟环境运行日志。可选实验未提交不能被算作未掌握或未完成。
6. **运行版本：** 本次不是 Python 3.14.5 实跑。固定版本官方语义核验与本次运行证据分别列示。
7. **扩展保证：** 脚本测试只覆盖有限合成数据与已写断言，不证明任意外部数据源、恶意伪造报告、并发修改或持久化事务。

这些缺口不妨碍归档 22 个原子步骤、正式验收和备份详答的实际内容；但足以阻止宣称“已经取得所有可能历史分支及全部原始工具输出”。

### D.5 附件完整性指纹

下面是本次实际读入的六份附件字节数与 SHA256，便于辨别同名/改名版本。指纹只识别当前文件字节，不证明未取得的历史原件与其逐字相同。

- `C20_COMPREHENSIONS_REVISITED_AND_GENERATORS_STARTUP_TEMPLATE_bak(1).md` — 18,764 bytes

  SHA256: `29951bbf25575a0c53d1b174482ca4d3f6f48e143d7ba0ebde14bacac59b06af`

- `LearningPython — C20 完整章节知识归档任务.md` — 16,572 bytes

  SHA256: `adfc2d799a24121a95c5f21bcfc5ca438ba4d5b8542fdfc81f6f2fbff794c4bb`

- `contract_regression.py` — 7,156 bytes

  SHA256: `6e5a29ed44035f3cc4f60609276c5c5b767dae9cba873785f3823ae14053a7e8`

- `input_integrity.py` — 8,153 bytes

  SHA256: `0d49d00e46366eafd20328ebd37e888c801a66d607b4cfc8204f819bf507d36f`

- `stage_quiz_comprehensions_revisited_and_generators_bak_answered(1).md` — 65,565 bytes

  SHA256: `bac5f4c5854e99dcb3305c563519f513893967c2af407025bd601969c20805d8`

- `stage_quiz_comprehensions_revisited_and_generators_graded(1).md` — 48,929 bytes

  SHA256: `1f4369094fbb04b2c2983e72e76478fe85e7ffa29e1b3d57ea855a8ea2f4d6fc`

### D.6 主线消息定位标识

课程编号与 M 编号已在覆盖表中映射；下表保存原始消息 ID，便于将本次档案与同一分享/未来导出比对。ID 是来源定位信息，不是额外能力验收证据。

| 采集编号 | 原始 message ID |
|---|---|
| M003 | `3ae8ac02-38a5-4c6f-ab39-7771bd4950ce` |
| M005 | `ca7e6673-18b1-48a5-a81b-b5c9cddad9c7` |
| M007 | `760ee4be-be62-4c83-b410-296bcaaaeb75` |
| M009 | `92afd594-078e-4682-9edd-202767b7c596` |
| M011 | `84bc3aa2-05d5-4e8e-a7ca-307fce4ba141` |
| M013 | `f0179088-3612-4e93-97ec-730819a69988` |
| M015 | `9257b40e-5b27-4ef8-8719-01fb52fea58d` |
| M017 | `d1685dca-bb5e-4654-a0de-558bf4d43805` |
| M019 | `a5a91f3f-a09a-4f45-99dd-d5fe1a5e4010` |
| M021 | `9133892e-c61e-4974-95cb-5e491d345e88` |
| M023 | `461c3193-6161-4b24-93fe-a5b8260badc0` |
| M026 | `4f08e779-611f-4b6e-9c27-fb36758ad857` |
| M029 | `419b877a-1dd3-4c84-b8d0-e925e3d514b0` |
| M032 | `1de06905-36c9-48e6-9b34-e56d1c9a0dff` |
| M036 | `8eb536cf-f5a3-4330-9830-94bcd7352e8a` |
| M041 | `9cc79654-26ec-4a47-85f1-37035a2e792e` |
| M044 | `eb88c37b-c0a8-4041-af3b-db4883485509` |
| M046 | `6f9ba25c-e9f3-413e-abfe-b6942b0eb2cf` |
| M049 | `60d70522-7a21-4d64-a2bf-3b9c7f95f3cc` |
| M053 | `94f90853-2b63-4d6d-a132-94975680db0f` |
| M056 | `5a187270-5a6b-41a5-897f-3bb42ea18e2c` |
| M062 | `3175f87a-5dc0-46a4-91e2-8abb83ae7fef` |
| M067 | `6459bd35-b627-4ffd-911f-d0dccff0d5aa` |
| M070 | `245369dd-354f-4d9d-af78-d2e27c989729` |
| M074 | `8e0dae8b-8f80-4db2-9cf9-7ed7cabd7aab` |
| M076 | `fb0bbe2a-5a8d-45e4-9e5c-3bcb1b63ddfc` |
| M078 | `38e3305f-edb1-42f6-88f1-19250599ff07` |

<a id="appendix-e"></a>
## Appendix E. 两份工程脚本原文

为使本 Markdown 能独立支持长期复跑，下列完整保留本次上传的两份脚本，不将 C20-19 的已知缺口静默修掉，也不把两版门禁混合。代码采用原上传短文件名；与历史长文件名的对应见第 16 节。

### E.1 `contract_regression.py` — C20-19

源码来源：附件 R19。运行期望输出见第 12.7 节。G 是应当继续保留的已知缺口反例。

```python
"""C20-19 | Python 3.14.5 mainline: lazy source -> audit -> publish.

Self-contained teaching regression, not a database/filesystem transaction.
"""


def lazy_rows(rows, events, *, fail_at=None):
    events.append("source:start")
    for index, row in enumerate(rows):
        if index == fail_at:
            events.append(("source:fail", index))
            raise RuntimeError("upstream unavailable")
        events.append(("source:yield", index))
        yield row
    events.append("source:complete")


def audit_records(records, *, limit=None):
    if limit is not None and (type(limit) is not int or limit < 0):
        raise ValueError("limit must be a nonnegative integer or None")

    scanned, mapping, issues, seen = 0, {}, [], set()
    status, error = None, None
    end = object()

    try:
        source = iter(records)
        while True:
            if limit is not None and scanned >= limit:
                status = "limit_reached"
                break

            row = next(source, end)
            if row is end:
                status = "complete"
                break

            scanned += 1
            if not isinstance(row, dict):
                issues.append((scanned, None, "invalid-record"))
                continue
            key = row.get("key")
            if not isinstance(key, str) or not key:
                issues.append((scanned, None, "invalid-key"))
                continue
            if key in seen:
                issues.append((scanned, key, "duplicate-key"))
                continue
            seen.add(key)
            text = row.get("text")
            if not isinstance(text, str):
                issues.append((scanned, key, "invalid-text"))
                continue
            text = text.strip()
            if not text:
                issues.append((scanned, key, "empty-text"))
                continue
            mapping[key] = text
    except Exception as exc:
        status = "failed"
        error = {"type": type(exc).__name__, "message": str(exc)}

    return {
        "status": status,
        "scanned": scanned,
        "mapping": mapping,
        "issues": issues,
        "error": error,
    }


def make_catalog():
    return {
        "current": {
            "revision": 1,
            "mapping": {"menu.start": "旧开始", "menu.quit": "旧退出"},
        }
    }


def try_publish(report, catalog):
    if report["status"] != "complete":
        return {"published": False, "reason": report["status"]}
    if report["error"] is not None:
        return {"published": False, "reason": "processing-error"}
    if report["issues"]:
        return {"published": False, "reason": "data-issues"}

    raw = report["mapping"]
    if not isinstance(raw, dict) or any(
        not isinstance(k, str) or not isinstance(v, str)
        for k, v in raw.items()
    ):
        return {"published": False, "reason": "invalid-mapping"}

    candidate = {
        "revision": catalog["current"]["revision"] + 1,
        "mapping": dict(raw),
    }
    catalog["current"] = candidate
    return {"published": True, "reason": None}


GOOD = [
    {"key": "menu.start", "text": " 开始 "},
    {"key": "menu.quit", "text": " 退出 "},
    {"key": "dialog.ok", "text": " 确定 "},
]


def execute(rows, *, limit=None, fail_at=None):
    events = []
    catalog = make_catalog()
    old = catalog["current"]
    source = lazy_rows(rows, events, fail_at=fail_at)
    assert events == []                    # generator body not started
    report = audit_records(source, limit=limit)
    decision = try_publish(report, catalog)
    return report, decision, events, catalog, old


def show(name, report, decision, events):
    print(
        f"{name:15} status={report['status']:13} "
        f"scanned={report['scanned']} "
        f"issues={len(report['issues'])} "
        f"published={decision['published']} "
        f"source_complete={'source:complete' in events}"
    )


def main():
    # A: Complete + clean -> publish a new version, preserving the old object.
    r, p, e, cat, old = execute(GOOD)
    assert (r["status"], r["scanned"], r["issues"]) == ("complete", 3, [])
    assert p["published"] and "source:complete" in e
    assert cat["current"] is not old
    assert old["mapping"]["menu.start"] == "旧开始"
    r["mapping"]["menu.start"] = "后来修改报告"
    assert cat["current"]["mapping"]["menu.start"] == "开始"
    show("A clean", r, p, e)

    # B: Full scan, recoverable data issues -> no publish.
    bad = GOOD[:1] + [
        {"key": "menu.start", "text": " 启动 "},
        {"key": "menu.blank", "text": "  "},
        {"key": "menu.bad", "text": None},
    ]
    r, p, e, cat, old = execute(bad)
    assert r["status"] == "complete" and r["scanned"] == 4
    assert r["issues"] == [
        (2, "menu.start", "duplicate-key"),
        (3, "menu.blank", "empty-text"),
        (4, "menu.bad", "invalid-text"),
    ]
    assert not p["published"] and cat["current"] is old
    show("B issues", r, p, e)

    # C: Stop early -> not complete, and do not publish partial mapping.
    r, p, e, cat, old = execute(GOOD, limit=1)
    assert r["status"] == "limit_reached" and r["scanned"] == 1
    assert e == ["source:start", ("source:yield", 0)]
    assert not p["published"] and cat["current"] is old
    show("C limit 1", r, p, e)

    # D: Limit matches input length, but no extra next() confirmed exhaustion.
    r, p, e, cat, old = execute(GOOD, limit=len(GOOD))
    assert r["status"] == "limit_reached" and r["scanned"] == 3
    assert "source:complete" not in e
    assert not p["published"] and cat["current"] is old
    show("D exact limit", r, p, e)

    # E: Unrecoverable upstream error, leaving diagnostic partial data.
    r, p, e, cat, old = execute(GOOD, fail_at=1)
    assert r["status"] == "failed" and r["scanned"] == 1
    assert r["error"]["type"] == "RuntimeError"
    assert r["mapping"] == {"menu.start": "开始"}
    assert ("source:fail", 1) in e and "source:complete" not in e
    assert not p["published"] and cat["current"] is old
    show("E failure", r, p, e)

    # F: Empty source is still a normal completion. Current policy ALLOWS it.
    r, p, e, cat, old = execute([])
    assert r["status"] == "complete" and r["scanned"] == 0
    assert e == ["source:start", "source:complete"]
    assert p["published"] and cat["current"]["mapping"] == {}
    show("F empty", r, p, e)

    # G: Deliberate contract gap: a previously consumed input can still look
    #    'complete' to audit_records. The gate cannot certify source provenance.
    events = []
    source = lazy_rows(GOOD, events)
    assert next(source)["key"] == "menu.start"  # external consumption
    catalog = make_catalog()
    r = audit_records(source)
    p = try_publish(r, catalog)
    assert r["status"] == "complete" and r["scanned"] == 2
    assert p["published"]                           # current policy permits it
    assert "menu.start" not in catalog["current"]["mapping"]
    show("G shared gap", r, p, events)

    print("All 7 contract regression cases passed (G demonstrates a known gap).")


if __name__ == "__main__":
    main()
```

### E.2 `input_integrity.py` — C20-20

源码来源：附件 R20。完整脚本自带旧审计核心、覆盖包装、发布门禁和七组测试，不依赖导入 E.1。运行期望输出见第 12.8 节。

```python
"""C20-20: source ownership, trusted coverage manifest, non-empty publishing policy.

Python 3.14.5 learning semantics. Self-contained standard-library-only example.
Scope: single-threaded in-memory objects; manifest and record IDs are trusted inputs.
"""
from collections import Counter


def audit_records(records, *, limit=None):
    """C20-19 core: exhaustive unless limited or interrupted by an exception."""
    if limit is not None and (type(limit) is not int or limit < 0):
        raise ValueError("limit must be a nonnegative integer or None")
    scanned, mapping, issues, seen_keys = 0, {}, [], set()
    end = object()
    status, error = None, None
    try:
        source = iter(records)
        while True:
            if limit is not None and scanned >= limit:
                status = "limit_reached"
                break
            row = next(source, end)
            if row is end:
                status = "complete"
                break
            scanned += 1
            if not isinstance(row, dict):
                issues.append((scanned, None, "invalid-record"))
                continue
            key = row.get("key")
            if not isinstance(key, str) or not key:
                issues.append((scanned, None, "invalid-key"))
                continue
            if key in seen_keys:
                issues.append((scanned, key, "duplicate-key"))
                continue
            seen_keys.add(key)
            raw = row.get("text")
            if not isinstance(raw, str):
                issues.append((scanned, key, "invalid-text"))
                continue
            text = raw.strip()
            if not text:
                issues.append((scanned, key, "empty-text"))
                continue
            mapping[key] = text
    except Exception as exc:
        status = "failed"
        error = {"type": type(exc).__name__, "message": str(exc)}
    return {
        "status": status,
        "scanned": scanned,
        "mapping": mapping,
        "issues": issues,
        "error": error,
    }


def audit_with_manifest(source_factory, expected_ids, *, allow_empty=False, limit=None):
    """New C20-20 layer: track record-level coverage independently of business keys."""
    expected = tuple(expected_ids)
    if any(type(x) is not int for x in expected) or len(expected) != len(set(expected)):
        raise ValueError("expected_ids must contain unique integer row IDs")
    observed = []

    def traced_source():
        # Calls the factory as this generator is actually consumed.
        for row in source_factory():
            row_id = row["row_id"]
            if type(row_id) is not int:
                raise TypeError("row_id must be int")
            observed.append(row_id)
            yield row

    report = audit_records(traced_source(), limit=limit)
    observed_counts = Counter(observed)
    observed_set = set(observed)
    expected_set = set(expected)
    missing = sorted(expected_set - observed_set)
    unexpected = sorted(observed_set - expected_set)
    duplicated_ids = sorted(k for k, count in observed_counts.items() if count > 1)

    verified = (
        report["status"] == "complete"
        and not missing
        and not unexpected
        and not duplicated_ids
    )
    report["coverage"] = {
        "expected_ids": expected,
        "observed_ids": tuple(observed),
        "missing": missing,
        "unexpected": unexpected,
        "duplicated_ids": duplicated_ids,
        "verified": verified,
    }
    report["allow_empty"] = allow_empty
    return report


def make_catalog():
    return {
        "current": {
            "revision": 1,
            "mapping": {"menu.start": "旧开始", "menu.quit": "旧退出"},
        }
    }


def try_publish_verified(report, catalog):
    """Existing gate plus the two new requirements: coverage and non-empty policy."""
    if report["status"] != "complete":
        return {"published": False, "reason": report["status"]}
    if report["error"] is not None:
        return {"published": False, "reason": "processing-error"}
    if report["issues"]:
        return {"published": False, "reason": "data-issues"}
    if not report["coverage"]["verified"]:
        return {"published": False, "reason": "coverage-mismatch"}
    if not report["allow_empty"] and not report["coverage"]["expected_ids"]:
        return {"published": False, "reason": "empty-not-allowed"}

    raw = report["mapping"]
    if not isinstance(raw, dict) or any(
        not isinstance(k, str) or not isinstance(v, str)
        for k, v in raw.items()
    ):
        return {"published": False, "reason": "invalid-mapping"}

    candidate = {
        "revision": catalog["current"]["revision"] + 1,
        "mapping": dict(raw),
    }
    catalog["current"] = candidate
    return {"published": True, "reason": None}


ROWS = [
    {"row_id": 0, "key": "menu.start", "text": " 开始 "},
    {"row_id": 1, "key": "menu.quit", "text": " 退出 "},
    {"row_id": 2, "key": "dialog.ok", "text": " 确定 "},
]
EXPECTED = (0, 1, 2)


def fresh_source():
    """Creates a fresh generator each invocation, from repeatable ROWS."""
    yield from ROWS


def run_case(name, factory, expected, *, allow_empty=False, limit=None):
    cat = make_catalog()
    old = cat["current"]
    report = audit_with_manifest(factory, expected, allow_empty=allow_empty, limit=limit)
    outcome = try_publish_verified(report, cat)
    if not outcome["published"]:
        assert cat["current"] is old
    print(
        f"{name:21} status={report['status']:13} "
        f"observed={list(report['coverage']['observed_ids'])!s:10} "
        f"missing={report['coverage']['missing']!s:5} "
        f"verified={str(report['coverage']['verified']):5} "
        f"published={str(outcome['published']):5} "
        f"reason={outcome['reason']}"
    )
    return report, outcome, cat


def main():
    # A. Fresh generator, trusted manifest, complete normal consumption.
    a, p, cat = run_case("A fresh complete", fresh_source, EXPECTED)
    assert a["coverage"]["verified"] and p["published"]
    assert list(cat["current"]["mapping"]) == ["menu.start", "menu.quit", "dialog.ok"]

    # F. Previously uncovered policy: empty source may or may not be publishable.
    f, p, _ = run_case("F empty rejected", lambda: iter(()), (), allow_empty=False)
    assert f["status"] == "complete" and f["coverage"]["verified"]
    assert p["reason"] == "empty-not-allowed"
    f2, p2, _ = run_case("F empty allowed", lambda: iter(()), (), allow_empty=True)
    assert f2["status"] == "complete" and p2["published"]

    # G. Broken provider contract: returns previously advanced *same* iterator.
    shared = iter(ROWS)
    assert next(shared)["row_id"] == 0
    g, p, _ = run_case("G previously consumed", lambda: shared, EXPECTED)
    assert g["status"] == "complete" and g["coverage"]["missing"] == [0]
    assert p["reason"] == "coverage-mismatch"

    # The factory alone is insufficient if it hands back a used iterator.
    # An unexpected row ID also breaks the manifest contract.
    def extra_source():
        yield from ROWS
        yield {"row_id": 99, "key": "extra.key", "text": " 额外 "}

    u, p, _ = run_case("U unexpected ID", extra_source, EXPECTED)
    assert u["coverage"]["unexpected"] == [99]
    assert p["reason"] == "coverage-mismatch"

    # Duplicate record identity can be detected even with distinct business keys.
    def duplicate_id_source():
        yield from ROWS
        yield {"row_id": 1, "key": "extra.key", "text": " 额外 "}

    d, p, _ = run_case("D duplicate row ID", duplicate_id_source, EXPECTED)
    assert d["coverage"]["duplicated_ids"] == [1]
    assert p["reason"] == "coverage-mismatch"

    # Even identical observed ID membership is insufficient when limit prevents
    # confirmation of the underlying iterator's StopIteration.
    l, p, _ = run_case("L exact limit", fresh_source, EXPECTED, limit=3)
    assert l["coverage"]["missing"] == []
    assert not l["coverage"]["verified"] and p["reason"] == "limit_reached"

    print("All 7 C20-20 contract cases passed.")


if __name__ == "__main__":
    main()
```

<a id="appendix-f"></a>
## Appendix F. 备份 F1 完整断言

源码来源：备份详答附件 B 的 F1。将以下内容接在第 11.8 节 `iter_localized()` 定义后即可执行。四组测试各建新数据，不延用前组的迭代位置。全部 assert 通过时没有打印输出；本次已实际执行，没有使用 `-O`。

```python
def sample_rows():
    return [
        {"key": " Menu.Start ", "text": " Start ", "tags": ["ui"]},
        {"key": " Menu.Blank ", "text": "  ", "tags": []},
        {"key": " Menu.Quit ", "text": " Quit ", "tags": ["ui"]},
    ]


# A. 正常完整消费：值、顺序、外层身份和 tags 所有权
rows = sample_rows()
events = []
output = list(iter_localized(rows, events))
assert output == [
    {"key": "menu.start", "text": "Start", "tags": ["ui"]},
    {"key": "menu.quit", "text": "Quit", "tags": ["ui"]},
]
assert events == [
    ("read", " Menu.Start "),
    ("emit", "menu.start"),
    ("read", " Menu.Blank "),
    ("read", " Menu.Quit "),
    ("emit", "menu.quit"),
]
assert output[0] is not rows[0]
assert output[1] is not rows[2]
assert output[0]["tags"] is not rows[0]["tags"]
assert output[1]["tags"] is not rows[2]["tags"]
output[0]["tags"].append("local-only")
assert output[0]["tags"] == ["ui", "local-only"]
assert rows[0]["tags"] == ["ui"]
output[0]["text"] = "Preview only"
assert rows[0]["text"] == " Start "


# B. 空输入：创建、完整消费均不产生事件或结果
events = []
g = iter_localized([], events)
assert events == []
assert list(g) == []
assert events == []


# C. 创建 / 首项 / 继续消费 / 耗尽 / 从原列表重新创建
rows = sample_rows()
events = []
g = iter_localized(rows, events)
assert events == []              # 只创建，不执行生产者函数体
first = next(g)
assert first == {"key": "menu.start", "text": "Start", "tags": ["ui"]}
assert events == [
    ("read", " Menu.Start "),
    ("emit", "menu.start"),
]                                # 既未预读 blank，也未预读 quit
remaining = list(g)
assert remaining == [
    {"key": "menu.quit", "text": "Quit", "tags": ["ui"]},
]
assert events == [
    ("read", " Menu.Start "),
    ("emit", "menu.start"),
    ("read", " Menu.Blank "),
    ("read", " Menu.Quit "),
    ("emit", "menu.quit"),
]
assert list(g) == []             # 同一生成器耗尽后不重放
replay_events = []
replayed = list(iter_localized(rows, replay_events))
assert replayed == [first, *remaining]
assert replay_events == events  # 新调用重新扫描同一个可重遍历列表


# D. 第二条 text 非字符串：外部持有 upstream，保存已交付项
rows = sample_rows()
rows[1]["text"] = 404
upstream = iter(rows)
events = []
g = iter_localized(upstream, events)
delivered = []
caught = None
try:
    for item in g:
        delivered.append(item)
except TypeError as exc:
    caught = type(exc).__name__

assert caught == "TypeError"
assert delivered == [
    {"key": "menu.start", "text": "Start", "tags": ["ui"]},
]
assert events == [
    ("read", " Menu.Start "),
    ("emit", "menu.start"),
    ("read", " Menu.Blank "),
]
assert all(event[0] != "emit" or event[1] != "menu.blank"
           for event in events)
END = object()
assert next(g, END) is END       # 未捕获错误逸出后，该生成器已终止

# 此处 next(upstream) 是一次实际消费；它才取走仍未处理的第三条。
remaining_raw = next(upstream)
assert remaining_raw is rows[2]
assert remaining_raw["key"] == " Menu.Quit "
assert list(upstream) == []      # 第三条已被上面的 next 主动取走
assert events == [
    ("read", " Menu.Start "),
    ("emit", "menu.start"),
    ("read", " Menu.Blank "),
]                                # 检查原始上游不使已结束的 g 恢复
```

测试验证的是题目要求的有限内存路径。它们保留在已关闭章节的复盘档案中，不形成新的强制补救任务，也不改变正式 100/100 的历史记录。
