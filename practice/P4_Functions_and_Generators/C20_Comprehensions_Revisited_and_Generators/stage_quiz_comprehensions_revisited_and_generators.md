# C20 阶段末测验：生成器函数状态

<!-- quiz-validator: total=100 -->

- 章节：`P4_Functions_and_Generators / C20_Comprehensions_Revisited_and_Generators`
- 角色：`normal`；命题日期：2026-10-22；总分：**100 分**。
- 出卷关卡：本会话正式主线已结束；[唯一启动模板](../../../docs/C20_COMPREHENSIONS_REVISITED_AND_GENERATORS_STARTUP_TEMPLATE.md) 未排期测验前 capstone。路线图候选不作为未完成关卡。
- 范围依据：启动模板六项目标、正式 01—06 实验与本章学习表现；学习画像仅用于难度校准，未因出卷更新。
- 本卷是小阶段测验，不承担 P4 最终综合验收，也不安排新项目。

## 作答约定

1. 建议先独立预测，再用项目 Python 3.14.5 运行核验；若预测修正，保留原判断并说明修正原因。运行不是背答案的替代，也不强制计时。
2. 每题写在对应的 `answer:start` 与 `answer:end` 之间，可自由扩展；保留题号、分值、题干与机器标记。
3. 代码块均按独立程序理解；同题标明“仅作此改动”的变体从新的初始状态运行。除特别说明外，不沿用前题变量或事件。
4. 预测题不仅写结果，还需指出触发消费的动作、暂停或失败位置、相关名字绑定和对象身份。异常只要求类别，不要求完整报错文本或内存地址。
5. 事件列表与输出只证明所观察的时点和路径；不要把未观察到效果写成任意输入下都不可能有效果。
6. F1 的实现与合成内存断言写在本题作答区即可，不要求新建脚本，不访问真实资源、数据库或网络；不操作 `tests/`。
7. 可使用普通函数、循环、条件、字典/列表、`yield`、`yield from` 与题目所需的基础异常捕获。无需第三方库。
8. 不考 `send/throw/close`、`gi_frame`、委托返回值深层协议、异步/并发、完整资源管理、性能测量、装饰器系统或通用流处理框架。

## 冻结命题蓝图

| 分区 | 题号与分值 | 核心考察 | 题型 | 分区合计 |
| --- | --- | --- | --- | --- |
| A | A1 6；A2 6 | 函数/生成器/产出对象，惰性与所有权的证据边界 | 概念解释、承诺审查 | 12 |
| B | B1 9；B2 9 | 实参求值与匹配、启动/恢复、局部状态、重绑和共享 | 代码预测、对象图与控制流阅读 | 18 |
| C | C1 8；C2 8 | 最左侧 iterable、后续读取、作用域、调用绑定、失败时点 | 对照预测、时点解释 | 16 |
| D | D1 8；D2 8 | 产出/终止值、耗尽、空子迭代、顺序委托与外层结束 | 代码预测、结束边界阅读 | 16 |
| E | E1 10；E2 10 | 部分消费、共享游标、重放、流式/物化失败及部分效果 | 综合代码阅读、边界辨析 | 20 |
| F | F1 18 | 小型有限流式接口、对象所有权、消费合同及聚焦验证 | 实现、合同说明、内存断言 | 18 |
| 合计 | 11 题 | 仅覆盖核心与已发生的精度补救 | 六分区 | **100** |

分值蓝图已在填题前冻结。六区合计为 100，每题的小问分值分别相加等于题目分值；
按机制、结果和证据分别评价，不以篇幅多少或使用高级写法加分。卷内不附参考答案。

<!-- quiz-section: id=A score=12 -->
## A. 概念解释与结论边界（12 分）

本区要求用对象、执行状态与消费合同解释概念。结论可以简洁，但必须限定成立条件；不要求引用规范条文。

<!-- quiz-question: id=A1 score=6 -->
### A1. 函数、执行与产出对象（6 分）

阅读以下独立片段。这里“取得一项”指一次成功的 `next()` 返回了产出对象。

~~~python
def records(row):
    yield row
    yield row

source = {"key": "menu.help"}
factory = records
left = factory(source)
right = factory(source)
first = next(left)
~~~

1. **（2 分）** 分别说明 `factory`、`left`、`first` 指向什么种类的对象。给出 `factory is records`、`left is right`、`iter(left) is left`、`first is source` 的结果；不要用“都是生成器”概括三层对象。
2. **（2 分）** 在片段末尾，分别描述 `left` 和 `right` 的执行状态。此时对 `left` 再做一次成功的 `next()`，是否已经观察到了它的正常终止？说明“最后一项已经交付”与“执行已正常结束”的区别。
3. **（2 分）** 假设此后 `left` 被完整耗尽。比较 `list(left)`、`list(records(source))` 所消费的执行；新调用是否同时承诺复制 `source` 或恢复它的历史内容？用引用关系解释。

#### A1 作答区

<!-- answer:start -->

**（1）对象种类与身份判断（2 分）**

| 名字                  | 当前绑定的对象                                               | 说明                                               |
| --------------------- | ------------------------------------------------------------ | -------------------------------------------------- |
| `records` / `factory` | 同一个 **generator function object**（生成器函数对象）       | `factory = records` 只新增一个引用，不调用函数。   |
| `left`                | `factory(source)` 返回的 **generator iterator object**       | 拥有自己的执行位置；片段末停在第一次 `yield row`。 |
| `right`               | 另一次 `factory(source)` 返回的 **另一个 generator iterator object** | 尚未启动函数体。                                   |
| `first`               | 原来的 `source` **dict 对象**                                | `yield row` 返回其引用，而非字典副本。             |

四个判断依次为：

```python
factory is records       # True
left is right            # False
iter(left) is left       # True
first is source          # True
```

`factory` 是函数对象，`left` 是由函数调用创建的生成器对象，`first` 则是其产出的普通字典对象；三者不能笼统称作“生成器”。

**（2）片段末的执行状态与终止证据（2 分）**

- `left`：第一次 `next(left)` 已启动函数体，执行到第一个 `yield row`，把 `source` 指向的字典交给调用者后**暂停**；第二个 `yield row` 尚未执行。
- `right`：只创建了对象，**尚未首次推进**，没有运行任何 `yield`。
- 此时再调用一次 `next(left)`，会取得第二个产出项，仍是同一个 `source` 字典（`next(left) is source` 为 `True`），但执行停在**第二个 `yield`**。这次成功的 `next()` **尚未观察到正常终止**。必须再推进一次，执行越过第二个 `yield` 并到达函数末尾，才会收到 `StopIteration`；`for` / `list()` 会在内部完成这项结束检查。

所以，“已交付最后一个产出值”描述的是**数据交付的时点**；“正常结束”描述的是**恢复后运行至结束并向消费者报告耗尽的时点**。二者不必重合。

**（3）耗尽、重新创建与引用关系（2 分）**

假设题设中的 `left` **后来已完整耗尽**，那么：

```python
list(left)             # []
list(records(source))  # [{'key': 'menu.help'}, {'key': 'menu.help'}]
```

后一行的列表有**两个元素位置**，但两处都引用同一个 `source` 字典，不代表创建了两份字典：

```text
source ───────┐
first ────────┼──> 同一个 dict {'key': 'menu.help'}
新生成器第 1 项 ┤
新生成器第 2 项 ┘
```

`list(left)` 只查看已耗尽的旧生成器，不会重启其函数体；`records(source)` 则创建全新的生成器执行状态，`list()` 对它执行两次产出和一次结束检测。**重新调用不自动复制 `source`、冻结其当前状态，也不恢复它之前的历史内容**：若创建或消费前外部修改 `source`，新的产出仍依照其实际被读取时的对象状态。

<!-- answer:end -->

<!-- quiz-question: id=A2 score=6 -->
### A2. 审查四条流式承诺（6 分）

某同事准备把本地化记录处理改成生成器，并给出下面四条承诺。逐条判断是否可以据此保证，改写为准确的有限结论。**每条 1.5 分，共 6 分。**

1. “这是生成器函数，所以调用它时肯定没有工作、没有副作用，也不会报错；所有事情都等第一次 `next()`。”
2. “每条记录都包成一个新字典再 `yield`，且最终 `list()` 的内容和旧方案相等，因此已经得到独占的深快照，处理效果也完全等价。”
3. “改成流式以后一定更快，而且无条件使用常量内存；即使调用方把所有结果和逐条事件日志都保留下来也一样。”
4. “生成器的局部状态在暂停时被保留，所以它引用的字典也冻结在暂停那一刻；外部修改不会影响以后恢复执行时看到的值。”

至少在第 2 条中指出一个需要单独验证的维度；第 3 条只讨论结论与保留对象的边界，不设计性能基准。无需为四条另建可运行实验。

#### A2 作答区

<!-- answer:start -->

四条均**不能按原文无条件保证**。逐条限定如下。

**1. “调用生成器函数肯定没有工作、副作用或异常，所有事情都等首次 `next()`。”——错误。**

准确说法：**成功创建生成器对象不会立即执行该生成器的函数体**；函数体中的普通语句通常等首次推进才执行。但在调用表达式求值阶段，调用方仍需先求值被调对象和各个实参表达式，并进行参数匹配；实参计算可产生副作用或抛异常，参数个数不符也可在生成器对象成功返回前抛 `TypeError`。此外，单独创建 *generator expression* 时，其最左侧 iterable 表达式也会立即求值并取得迭代器，不能把它与 generator function 调用混为一谈。

**2. “产出新字典且 `list()` 结果相等，所以有独占深快照，效果完全等价。”——错误。**

新外层 `dict` 不意味着内部引用的可变对象也被复制。例如 `yield {'meta': row['meta']}` 仍可与输入共享嵌套的 `meta` 字典与更深层列表；`list()` 仅物化**产出对象引用**，不自动深拷贝它们。即使输出值相等，也必须独立检查至少这些维度：**对象身份和嵌套数据所有权**、消费次数与时点、异常时点、外部副作用、复用/重复遍历合同。结果相等不证明这些维度全等。

**3. “生成器一定更快、无条件常量内存，即使全部结果和日志都保留也一样。”——错误。**

流式生产可以避免在**生产者内部预先构造整批结果**，但不保证更快，也不保证整条处理链常量内存。若消费者执行 `list(g)` 保存所有结果，或者事件日志随记录数增长，保留数据的空间就可能随输入规模增长；生成器自身保留的状态及所引用对象也需要计入。能保证的是**可按需逐项生产的语义**，不能无基准就断言具体速度，也不能忽略消费者的存储与数据所有权。

**4. “暂停保留局部状态，因此引用的字典也冻结，外部修改不可见。”——错误。**

暂停保留的是该生成器的执行位置、局部名字及其当前绑定关系；若局部变量引用某个外部共享的**可变字典**，暂停不会把该字典冻结、独占或深拷贝。外部原地修改同一字典后，生成器恢复时通过该引用读取相应字段，通常会看到当时已发生的修改。若某个值在暂停前已被读出并保存为独立的不可变值，则要另按该局部绑定和对象身份判断；不能把共享对象修改与局部名字重新绑定混为一谈。

<!-- answer:end -->

<!-- quiz-section: id=B score=18 -->
## B. 调用、恢复与对象共享（18 分）

本区重点是时间线：先分开调用、参数匹配与函数体启动，再追踪暂停后的局部绑定及共享对象。事件中的 key/text 保存的是当时读出的字符串，未保存记录字典本身。

<!-- quiz-question: id=B1 score=9 -->
### B1. 调用失败与延迟执行（9 分）

运行下面的完整程序。两次 `emit()` 调用尝试涉及的事件都记录到同一个 `events` 列表；异常捕获不会自动撤销已经发生的动作。

~~~python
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
~~~

1. **（4 分）** 写出五次 `print()` 的完整输出。事件必须保持顺序；说明 `created` / `started` 在后续事件追加后是否跟着增长。
2. **（3 分）** 对失败调用逐项检查：实参求值、参数匹配、生成器对象创建/返回、调用方绑定、函数体推进，哪些实际发生，哪些未发生？按真实先后顺序说明。`rejected` 为什么保留旧值？`pick()` 的记录为什么保留？
3. **（2 分）** 为成功调用解释：为什么 `created` 中没有新增 `body` 事件，第一次产出的 key 却不是最初字符串？`list(stream)` 没再收集到一项，是否意味着这次消费没有执行函数体代码？

#### B1 作答区

<!-- answer:start -->

**（1）五次 `print()` 的完整输出（4 分）**

```text
old
(('argument', 'menu.start'), ('caught', 'call'), ('argument', 'menu.start'))
menu.continue True
(('argument', 'menu.start'), ('caught', 'call'), ('argument', 'menu.start'), ('body', 'menu.continue'))
[] [('argument', 'menu.start'), ('caught', 'call'), ('argument', 'menu.start'), ('body', 'menu.continue'), ('finish', 'menu.continue')]
```

`created`、`started` 都是相应时点用 `tuple(events)` 构造的**元组快照**（其中的事件元素在本题也是保存当时字符串的元组），后续对 `events` 列表执行 `append` **不会延长这两个元组**：`created` 永远三项，`started` 永远四项；只有最后输出的 `events` 列表变为五项。

**（2）失败调用的真实阶段顺序（3 分）**

执行：

```python
rejected = emit(pick(row))
```

1. `emit` 的函数对象被取得，开始计算实参表达式；执行 `pick(row)`，立即追加 `('argument', 'menu.start')`，返回原 `row` 引用。这一调用是**普通函数调用**，其副作用已经发生。
2. 准备调用 `emit` 时进行实参与形参匹配：只提供了 `row`，缺少必须参数 `events`；抛出 **`TypeError`**。这个失败发生在 `emit` 的生成器对象成功创建并返回之前；**没有执行生成器函数体**，没有 `('body', ...)`，也没有第一次 `yield`。
3. 赋值必须等待整个右侧正常完成，因此 `rejected` **没有获得新绑定**，仍是事先绑定的字符串 `'old'`。
4. 外层 `except TypeError` 捕获参数匹配错误，追加 `('caught', 'call')`。异常捕获不回滚先前 `pick()` 已追加的 `('argument', 'menu.start')`。

所以“失败的生成器函数调用未执行函数体”与“调用表达式中已经有实参副作用”同时成立。

**（3）成功调用、后续修改、恢复执行（2 分）**

- `stream = emit(pick(row), events)`：先再次执行 `pick(row)`，追加第二条 `('argument', 'menu.start')`；参数匹配成功后返回生成器对象，绑定到 `stream`，**暂不执行 `emit` 的函数体**。因此 `created` 只含两条 argument 和一条 caught，没有 body。
- `row['key'] = 'menu.continue'`：原字典被**原地修改**。生成器的 `row` 参数与外面的 `row` 名字指向同一个字典，创建生成器时没有保存最初 key 字符串的副本。
- `item = next(stream)`：首次启动函数体，读取已修改的 `row['key']`，追加 `('body', 'menu.continue')`，`yield row` 交付该字典，所以 `item['key'] == 'menu.continue'` 且 `item is row` 为 `True`；`started` 此时记录四条事件。
- `remaining = list(stream)`：从第一次 `yield` 后恢复，执行 `('finish', 'menu.continue')`，再正常到达函数末尾；因为再无新的 `yield`，`remaining == []`。**空列表不等于这次消费没有执行任何函数体代码**。

<!-- answer:end -->

<!-- quiz-question: id=B2 score=9 -->
### B2. 局部重绑与两次独立执行（9 分）

以下两个生成器先共享同一个字典，但函数体在每次恢复之后会局部重绑 `record`。不要把调用方名字重绑与这条局部重绑合并成同一种影响。

~~~python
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
~~~

1. **（3 分）** 写出检查点 I 的 `checkpoint`，并给出 `a is b`、`a is original`、`c is a`、`c["tags"] is original["tags"]` 的结果。将局部 `record` 重绑放到正确的恢复位置解释。
2. **（3 分）** 在检查点 I，分别写出 `original`、`source`、`c` 的 text 与 tags 内容。用一张小引用图或文字关系说明：哪些是不同外层字典，哪些槽位仍共享同一个列表；`a` 与 `b` 先前取得的对象是否会被“替换成” `c`？
3. **（3 分）** 从检查点 I 到 II，`tail_left` 是什么，`events` 新增哪些事件？此时 `right` 是否也已经运行到 count 为 2 或结束？说明为何最后一次产出、恢复执行、循环条件再次判断和终止不能混为一个时点。

#### B2 作答区

<!-- answer:start -->

**（1）检查点 I 的事件与身份（3 分）**

```python
checkpoint == (
    ('L', 'yield', 1, 'Start'),
    ('R', 'yield', 1, 'Begin'),
    ('L', 'resume', 1, 'Begin'),
    ('L', 'yield', 2, 'Begin!'),
)
```

```python
a is b                               # True
a is original                        # True
c is a                               # False
c['tags'] is original['tags']         # True
```

执行时间线：

1. 两次 `twice(...)` 调用只分别创建 `left` / `right`；二者各自第一次启动时才建立自己的 `count = 0`。
2. `a = next(left)`：`left` 的 `count` 变为 1，事件先记录 `'Start'`，然后把**原始字典**交付给 `a`，在 `yield record` 暂停。
3. `a['text'] = 'Begin'` 原地修改原始字典；`source = {'text': 'Detached', 'tags': []}` 随后只把调用方名字 `source` **重新绑定**到另一个字典，**没有改动**两个已创建生成器里绑定的 `record` 引用。
4. `b = next(right)`：`right` 自己的 `count` 从 0 到 1，仍读取原始字典，此时 text 已是 `'Begin'`，产出**同一个原始字典**，故 `a is b is original` 对应的身份比较均为真。
5. `c = next(left)`：`left` 从第一次 `yield` 后恢复，**先**追加 `('L','resume',1,'Begin')`，**再**执行其局部 `record = {'text': record['text'] + '!', 'tags': record['tags']}`，创建一个新外层字典，其 text 为 `'Begin!'`，但 tags 仍引用原始列表；之后 `count` 从 1 增为 2，追加第二个 yield 事件，交付给 `c` 并暂停。
6. `c['tags'].append('reviewed')` 修改两者共享的原始 tags 列表，**不产生题目定义的 `events` 事件**；随后 `checkpoint = tuple(events)` 保存上面四条事件。

**（2）检查点 I 的对象内容与引用关系（3 分）**

```python
original == {'text': 'Begin', 'tags': ['ui', 'reviewed']}
source   == {'text': 'Detached', 'tags': []}
c        == {'text': 'Begin!', 'tags': ['ui', 'reviewed']}
```

核心关系：

```text
original ─┐
a ───────┼──> 字典 D0：text='Begin', tags ─┐
b ───────┘                                  │
left 第 2 项 / c ─> 字典 D2：text='Begin!', tags ─┼──> 同一个列表 T0：['ui', 'reviewed']
                                                │
source ───────────> 字典 D1：text='Detached', tags ───> 另一个空列表 T1
```

注：图中仅表示关键引用路径；`right` 暂停时的局部 `record` 仍引用 D0，`left` 暂停时的局部 `record` 已引用 D2。`a` 和 `b` **不会被自动替换成** `c` 所指向的新字典；它们始终指向 D0，只能通过与 D2 共享的 tags 列表观察到 `reviewed`。`source` 重新绑定不使既有 `original`、`a`、`b` 改变身份。

**（3）检查点 I 到 II（3 分）**

```python
tail_left == []
```

这次 `list(left)` **新增**的事件恰为：

```python
[
    ('L', 'resume', 2, 'Begin!'),
    ('L', 'end', 2),
]
```

`left` 恢复第二次 `yield` 后，先记录 `resume`，又局部重绑一次 `record` 为 text `'Begin!!'` 的新字典（tags 仍共享 T0）；但 `count` 已是 2，下一次判断 `count < 2` 为假，运行末尾的 `('L','end',2)`，然后正常耗尽。没有第三个 `yield`，故 `tail_left` 为空。

整个过程中**没有再次推进 `right`**：`right` 依旧暂停在 `count == 1` 的第一次 `yield`，没有运行 `('R','resume',...)`，也没有到达自身的 end。最后一项产出、恢复执行最后一项之后的语句、重新判断循环条件、执行 end/报告耗尽，是连续但**不同的执行时点**。

<!-- answer:end -->

<!-- quiz-section: id=C score=16 -->
## C. 生成器表达式与函数的有限对照（16 分）

本区只比较本章有限语义，不要求把任意生成器表达式机械改写为完全等价的函数。代码中的词法位置、实参表达式和创建时点都属于题干。

<!-- quiz-question: id=C1 score=8 -->
### C1. 最左侧 iterable 与后续读取（8 分）

下列程序把生成器表达式放在 `scenario()` 内部。请以这份真实嵌套结构判断名字查找，不套用“所有名字都是模块全局变量”。

~~~python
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
~~~

1. **（3 分）** 写出完整打印结果，包括两种结果列表、外层 `item` 和事件顺序。
2. **（3 分）** 解释两次 `source()` 分别何时执行、返回哪一个列表，两种生成器何时取得/使用遍历入口。为什么 `values` 的重绑与 `original.append(3)` 的影响不同？不要把“保留对象引用”写成复制了一份列表元素。
3. **（2 分）** 分别说明表达式中 `config`、函数中形参 `factor`、两处内部循环变量 `item` 的读取或绑定边界。若说形参值“已冻结”，必须澄清这是否意味着 Python 把所有实参深拷贝、禁止以后局部重绑，或保证可变实参不再变化。

#### C1 作答区

<!-- answer:start -->

**（1）唯一一次 `print` 的完整结果（3 分）**

```text
(('source', 'source'), [10, 20, 30], [2, 4, 6], 'outside', ['source', 'source', 'scale:body'])
```

这里 `created == ('source', 'source')`；`expr_result == [10, 20, 30]`；`func_result == [2, 4, 6]`；外层 `item == 'outside'`；函数结束时的 `events == ['source', 'source', 'scale:body']`。

**（2）来源求值、绑定与列表修改的时间线（3 分）**

1. `expression = (item * config['factor'] for item in source())`：在**创建生成器表达式**时，最左侧 `for` 的 iterable 表达式 `source()` **立即调用**，记第一条 `'source'`。此时 `values` 指向最初的列表 L0，即 `[1, 2]`；生成器表达式取得 L0 的迭代器，但不立即求值每个乘积。
2. `function = scale(source(), config['factor'])`：这是**生成器函数调用**。调用前依次求值实参：第二次执行 `source()` 并记第二条 `'source'`，取得当时同一个 L0 列表引用；读取 `config['factor']` 得到整数 `2`。参数匹配成功后创建函数生成器对象，并将 L0 与整数 `2` 分别绑定到形参 `items`、`factor`；**尚不进入 `scale` 函数体**，所以此时尚无 `'scale:body'`。
3. `created = tuple(events)` 得到两条 `'source'` 的固定事件快照。
4. `values = [9]` 只把 `scenario` 中的名字 `values` 重新指向新列表 L1，并不修改旧列表 L0；两种生成器的遍历入口已经取得或保存 L0。
5. `original.append(3)` 对旧列表 L0 **原地追加**元素，使其变为 `[1, 2, 3]`。两个生成器随后从已关联的旧列表读数据，因此都能见到 `3`；这并不说明创建时已复制了 L0 的元素。
6. `config['factor'] = 10` 原地修改配置字典。`list(expression)` 开始逐项推进，乘积表达式消费时才读取 `config['factor']`，故产生 `1*10, 2*10, 3*10`。`list(function)` 才首次启动 `scale`，追加 `'scale:body'`，迭代其 `items`（L0），但乘数使用参数绑定的整数 `2`，故产出 `[2, 4, 6]`。

**（3）名字读取与内部变量作用域（2 分）**

- `expression` 中的 `config` 是 `scenario` 的**封闭作用域（enclosing scope）**中的名字，生成器实际消费计算乘积时经此引用读取字典条目 `['factor']` 的当前值 `10`；并不是模块全局变量，也不是创建表达式时固定的 `2`。
- `scale` 的形参 `factor` 在生成器函数调用时由实参表达式求得的整数 `2` 绑定。之后修改外部 `config` 字典中的条目，并不会修改该参数已有的整数对象或重新绑定形参；但**并不代表 Python 深拷贝了所有实参，也不代表函数内部禁止以后重新绑定 `factor`**。对于可变实参，引用的同一对象仍可能在函数启动前或暂停期间被外部修改，本题的 `items` 即是这种共享情形。
- 生成器表达式的 `item` 是其内部迭代目标；`scale` 内部 `for item in items` 的 `item` 是该生成器函数的局部绑定。两者彼此独立，**都不会重绑 `scenario` 外层的 `item = 'outside'`**；故最终返回的外层 `item` 仍为 `'outside'`。

<!-- answer:end -->

<!-- quiz-question: id=C2 score=8 -->
### C2. 相同表达意图，不同失败时点（8 分）

这里 `source()` 明确返回不可迭代的 `None`。先只分析原程序；末小问才改变返回值。

~~~python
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
~~~

1. **（3 分）** 写出三次打印结果，标注两条路径各自在什么动作中抛出 `TypeError`。
2. **（3 分）** 对比 `expression` 与 `function` 的调用方绑定是否完成，以及 `source` / `body` 哪些效果留下。最后的 `list(function)` 是重试失败的 `for`，还是消费一个已终止执行？给出理由。
3. **（2 分）** 只把 `source()` 的返回语句改为 `return [" A ", 404]`，从新初始状态分别创建并推进两种生成器：第一次成功的 `next()` 交出什么，第二次推进何时失败、异常类别是什么？说明失败发生在获取 `strip` 属性还是执行一个已取得的方法；不要求改写整个原程序。

#### C2 作答区

<!-- answer:start -->

**（1）原程序三次打印及异常位置（3 分）**

```text
old ['source', 'caught:create']
() ['body', 'source', 'caught:advance']
[]
```

- 生成器表达式路径：执行赋值语句右侧 `(item.strip() for item in source(expr_events))` 时，**在创建表达式期间**先调用 `source()`，追加 `'source'`，返回 `None`；接着试图对最左侧 iterable 调用迭代协议，即取得 `iter(None)`，立刻触发 `TypeError`。处理器追加 `'caught:create'`。
- 生成器函数路径：`produce(func_events)` 返回生成器对象，此时 `func_events` 为空，所以 `func_created == ()`。首次 `next(function)` **启动函数体**，先追加 `'body'`，调用 `source(func_events)` 追加 `'source'` 并取得 `None`；执行 `for item in None` 需要迭代器，触发 `TypeError`，处理器追加 `'caught:advance'`。

**（2）绑定、事件与失败后的状态（3 分）**

- `expression` 预先绑定为 `'old'`；其赋值右侧因 `TypeError` 没有返回生成器对象，故**没有发生新的左侧绑定**，仍为字符串 `'old'`。这一路只有 `source()` 的事件和外层 caught 事件，生成器体的 `item.strip()` 未执行。
- `function = produce(func_events)` 已**成功完成绑定**，指向一个生成器对象；创建时没有 `'body'` 或 `'source'`。第一次推进时的 `TypeError` 在函数体内传播而未被生成器内部捕获，使该生成器**异常终止**；事件列表中的已有追加不会被回滚。
- 最后一行 `list(function)` 得到 `[]`：消费的是**已经因异常而终止的同一个生成器对象**，不是重新运行 `produce` 的 `for` 或再次调用 `source()`；因此没有第二次异常，也没有新的事件。`[]` 不是此前扫描正常成功的证据。

**（3）唯一变更：`source()` 返回 `[' A ', 404]`（2 分）**

两条路径分别从新初始状态创建、推进，均出现：

| 路径                         | 第一次成功 `next()` | 第二次 `next()`      | `source` / `body` 的触发时点                                 |
| ---------------------------- | ------------------- | -------------------- | ------------------------------------------------------------ |
| Generator expression         | `'A'`               | **`AttributeError`** | 创建表达式时调用 `source`；逐项表达式在推进时执行；没有 `body` 事件 |
| Generator function `produce` | `'A'`               | **`AttributeError`** | 创建函数生成器时无事件；首次 `next` 才追加 `body` 并调用 `source` |

第一次处理字符串 `' A '`：取得其 `strip` 方法并成功调用，得到 `'A'`。第二次处理整数 `404`：执行 `item.strip()` 时，首先对整数对象**查找 `strip` 属性就失败**，抛出 `AttributeError`；**不是**成功取得某个 `strip` 方法后再执行方法体时出错。两条生成器在这个未捕获异常向外传播后都异常终止。新状态下没有 `TypeError` 的“来源不可迭代”问题，因为列表本身可迭代。

<!-- answer:end -->

<!-- quiz-section: id=D score=16 -->
## D. 终止值与顺序委托（16 分）

本区将“交付一项”“子迭代结束”“外层执行结束”分开。只考单向顺序委托，不考双向通信或捕获子生成器返回值的高级写法。

<!-- quiz-question: id=D1 score=8 -->
### D1. 产出 None 不等于结束（8 分）

以下 `take_end()` 只是观察一次正常终止的辅助函数，不负责循环消费数据。

~~~python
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
~~~

1. **（3 分）** 写出三次打印结果。明确 `head` 的 `None` 属于一次成功产出还是一次终止，以及 `collected` 是否包含摘要字典。
2. **（3 分）** 追踪两个摘要字典分别在何次消费中成为终止值，以及后来为什么不能再从同一个耗尽生成器取回最初摘要。若用普通 `for` 收集产出，摘要会自动成为循环变量的一项吗？
3. **（2 分）** 只把 `report()` 的最后一句改成 `yield {"emitted": 1}`。从新状态执行 `g = report([])` 后，`list(g)` 和随后 `take_end(g)` 分别得到什么？说明自然结束和 `return` 的边界，并简述为何不应手工 `raise StopIteration` 来冒充 `return`；不要求背异常转换规则或 PEP 编号。

#### D1 作答区

<!-- answer:start -->

**（1）三次打印结果（3 分）**

```text
None ('start',)
{'emitted': 1} None ['start', 'return']
[None] None ['start', 'return']
```

`head is None` 来自**第一次 `next(stream)` 成功执行 `yield None`**：`None` 在此是一个正常交付的元素，不是迭代耗尽信号。`before_end == ('start',)` 说明执行停在这次 `yield` 后，尚未运行后面的 `'return'` 事件。`collected == [None]`，不包含摘要字典，因为 `list()` 只收集 `yield` 产出项。

**（2）终止值在哪次消费中产生、为何不能事后取回（3 分）**

- `summary = take_end(stream)`：辅助函数只调用一次 `next(stream)`。这次从 `yield None` 后恢复，追加 `'return'`，执行 `return {'emitted': 1}`，生成器正常终止；`next()` 抛出带 `value == {'emitted': 1}` 的 `StopIteration`，被 `take_end()` 捕获并作为 `summary` 返回。
- `late_summary = take_end(stream)`：对**已经耗尽的同一个生成器**再调用 `next()`，仍立即遇到 `StopIteration`，但**不会重新执行原来的 `return`，也不会重发最初的终止值**，所以这次 `error.value is None`，`late_summary is None`。
- `other = report(other_events)` 创建新的独立生成器。`collected = list(other)` 对它进行完整消费：先收到正常产出的 `None`，再恢复运行 `'return'` 事件与 `return {'emitted': 1}`。`list()` 将该 `StopIteration` 当作正常结束处理，**不把返回值加入产出列表，也没有另行保存终止摘要**。随后 `take_end(other)` 对已耗尽对象只能取得新的 `StopIteration.value is None`。

普通 `for` 也只把成功 `yield` 的对象赋给循环变量；**终止摘要不是 `for` 的一个元素**。

**（3）仅将末尾 `return` 改成 `yield {'emitted': 1}`（2 分）**

从全新的 `g = report([])` 开始，函数先产出 `None`；后续恢复时追加 `'return'`，再真正 `yield` 摘要字典，最后再恢复自然到达函数末尾。因此：

```python
list(g)       # [None, {'emitted': 1}]
take_end(g)   # None
```

这里字典由**产出值**变成了列表中的一项，不再是终止值；自然结束对应的 `StopIteration.value` 为 `None`。把 `yield` 和 `return` 对调会改变消费合同；手动在生成器体内 `raise StopIteration` 也不应代替 `return`，因为它不等价于正常结束，未被生成器内部处理时会沿错误路径传播（在现代 Python 中转换为 `RuntimeError`）。

<!-- answer:end -->

<!-- quiz-question: id=D2 score=8 -->
### D2. 跨过空子段的那一次推进（8 分）

本题特意先创建 B 子生成器，再创建外层生成器。创建和首次启动是不同动作。

~~~python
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
~~~

1. **（3 分）** 写出 `created`、`after_one`，以及从 `after_one` 到 `after_two` 新增的事件。一次 `next(outer)` 为什么可能完成 A 的收尾、穿过空子段并交付 B 的第一项？
2. **（3 分）** 给出 `one is first[0]`、`two is second[0]` 与最后 `first[0]["key"]` 的结果。对“B 在 A 结束前根本不存在”和“空子段什么代码都没执行”两句话分别作出判断，区分子对象创建、函数体启动和实际产出。
3. **（2 分）** `tail` 是什么？代码中 `tail = list(outer)` 这次消费新增哪些事件？就在 `two = next(outer)` 返回时，B 和 outer 分别停在哪里，是否已经记录 end？不要以“最后一个子生成器已经给出最后一项”代替结束证据。

#### D2 作答区

<!-- answer:start -->

**（1）创建、首次产出、跨空子段的事件（3 分）**

```python
created == ()

after_one == (
    ('outer', 'start'),
    ('A', 'start'),
    ('A', 'yield', 'a'),
)
```

从 `after_one` 到 `after_two` **恰好新增**如下八条事件，依次为：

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

`after_two` 是 `after_one` 与以上八条顺序连接所得的元组。第一次 `next(outer)` 启动外层并委托 A，到 A 的首次 `yield` 即暂停；`one['key'] = 'a.changed'` 之后，第二次 `next(outer)` 先恢复 A 的 `yield` 后半段，运行 A 的 `resume`、`end`，外层才记录 `after-A`。接着 `yield from child('empty', [], events)` 启动空子生成器，**仍执行 start/end 代码**但产出零项；外层继续记录 `after-empty` 并启动早已创建的 B，直到 B `yield` 第一项。这些动作都发生于**同一次**推进外层生成器、寻找下一个可产出值的过程中。

**（2）对象身份与创建/启动的分离（3 分）**

```python
one is first[0]                # True
two is second[0]               # True
first[0]['key']                # 'a.changed'
```

`child()` 的 `yield row` 交付的是原字典引用，`yield from` 又把这一引用交给外层消费者；没有复制记录。`one['key'] = 'a.changed'` 原地修改 `first[0]`。虽然首轮已经记录过 `('A','yield','a')`，该事件中保存的字符串 `'a'` 不随源字典修改而改变。

- **“B 在 A 结束前根本不存在”——错误。** `ready_b = child('B', second, events)` 在创建外层 `outer` 以前就已创建了 B 的生成器对象，且 `combined` 的 `ready_b` 参数已绑定该对象。只是当时 B 的函数体**尚未启动**，`('B','start')` 必须等到外层第二次推进、执行到 `yield from ready_b` 才出现。
- **“空子段什么代码都没执行”——错误。** `child('empty', [], events)` 创建子生成器后，`yield from` 立即推进它，执行 `('empty','start')` 和 `('empty','end')`，只是内部 `for` 无元素，因此没有 `('empty','yield',...)` 和任何产出项。

**（3）`list(outer)` 的剩余消费与暂停/结束位置（2 分）**

```python
tail == []
```

本次消费**新增**：

```python
[
    ('B', 'resume'),
    ('B', 'end'),
    ('outer', 'end'),
]
```

恰在 `two = next(outer)` 返回时，B **暂停在自己的** `yield row` 处，尚未追加 `('B','resume')` 或 `('B','end')`；外层 `outer` **暂停在正在委托 B 的** `yield from ready_b` 之中，尚未记录 `('outer','end')`。之后 `list(outer)` 才再次推进 B，让它记录 `resume`、结束自身循环并记录 B end，再让外层越过委托并记录 outer end。由于再没有新的产出对象，`list(outer)` 得到空列表，但完成了这些收尾动作。**最后一项已交付不等于子、外两层的结束均已观察到。**

<!-- answer:end -->

<!-- quiz-section: id=E score=20 -->
## E. 消费位置与失败前效果（20 分）

本区的源都是有限内存记录。分别记录上游读取、下游交付、生成器执行状态和调用方绑定；不要用“消费失败”一个词替代这几种状态。

<!-- quiz-question: id=E1 score=10 -->
### E1. break、共享上游与重新创建（10 分）

两个处理器接收的是同一个上游迭代器。过滤空文本也需要读取输入；`events` 的 end 表示对应函数体真的走到了末尾。

~~~python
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
~~~

1. **（4 分）** 写出三次打印结果，并列出 `after_break` 和 `middle`。区分“读取了几条原始记录”和“交出了几条合格记录”。
2. **（3 分）** 在 `after_break` 时，`left` 是否耗尽？在 `after_left` 时，`right` 是否已经执行自己的 end？解释为何共享上游可能已耗尽，但某个仍暂停的处理器还没有运行收尾语句。
3. **（3 分）** 解释 `iter(upstream)` 与 `iter(rows)` 的不同，以及 `reused` 和 `replayed` 为什么不同。如果预览和完整导出都需要完整结果，给出一种本题数据条件下可行的消费策略，并明确它依赖源可重遍历还是依赖保存结果；不要求实现分流框架。

#### E1 作答区

<!-- answer:start -->

**（1）输出、两次快照与消费量（4 分）**

三次打印的完整输出：

```text
a b
['c'] [] [] ['a', 'b', 'c']
[('L', 'read', 'a'), ('R', 'read', 'blank'), ('R', 'read', 'b'), ('L', 'read', 'c'), ('L', 'end'), ('R', 'end'), ('N', 'end')]
```

快照为：

```python
after_break == (
    ('L', 'read', 'a'),
)

middle == (
    ('L', 'read', 'a'),
    ('R', 'read', 'blank'),
    ('R', 'read', 'b'),
)
```

本题上游从初始 `[a, blank, b, c]` 开始，真实消费分布为：

| 推进者                                       | 原始记录读取（read）                                  | 合格记录产出      | 当下效果                                                |
| -------------------------------------------- | ----------------------------------------------------- | ----------------- | ------------------------------------------------------- |
| `for head in left: break`                    | `a`（1 条）                                           | `a`（1 条）       | `left` 停在 `yield a`，未执行 end                       |
| `first_right = next(right)`                  | `blank`、`b`（2 条）                                  | `b`（1 条）       | `blank` 被过滤但**仍消耗游标**；`right` 停在 `yield b`  |
| `tail_left = list(left)`                     | `c`（1 条）                                           | `c`（1 条）       | `left` 继续推进至正常结束，追加 L end                   |
| `tail_right = list(right)`                   | 无新增原始记录                                        | 无新增产出        | 推进 `right` 完成自身的 end                             |
| `reused = list(select(upstream,'N',events))` | 无                                                    | 无                | 上游已耗尽，N 仍执行自己的 end                          |
| `replayed = list(select(iter(rows),'F',[]))` | 从**独立的新列表迭代器**读取 `a, blank, b, c`（4 条） | `a, b, c`（3 条） | F 的事件记录在**另一份** `[]` 列表，不影响本题 `events` |

所以 `tail_left` 仅含 c，`tail_right` 与 `reused` 为空，`replayed` 重新取得 a/b/c；`keys(...)` 只遍历已经得到的结果列表，不会再推进共享 `upstream`。

**（2）`break`、共享上游耗尽与各自的 end（3 分）**

`after_break` 时 `left` **未耗尽**：`for` 只从它成功取得 a 一项就立即 `break`，并未请求第二项，也没有运行 `('L','end')`。对这个仍由变量引用的生成器，之后 `list(left)` 可以继续消费。

`right = select(iter(upstream),...)` 与 `left` 共享**同一个** `upstream` 对象和读取位置。在 `after_left` 时，L 已取走 c 并继续推进到耗尽，出现 L end；但 R 仍暂停在自身的 `yield b`，**尚未恢复以再次请求上游**，所以 R end 不在 `after_left` 中。共享源没有新数据与某个暂停着的包装生成器是否执行到了自己的收尾语句，是两件事。R 只有在后续 `tail_right = list(right)` 推进时才追加 `('R','end')`。

**（3）`iter(upstream)`、`iter(rows)`、复用与预览/完整导出策略（3 分）**

- `upstream` 已是列表迭代器，`iter(upstream) is upstream` 为 `True`；它不产生新游标、不重放已取走的 a，也不会把读取位置归零。
- `rows` 是可以重新迭代的列表，`iter(rows)` 每次创建新的列表迭代器，可以从列表当前的开头重新遍历。因此 `reused == []`，但 `replayed` 仍是三个有效记录的完整产出；重新遍历不代表对元素字典自动复制或冻结。
- **策略一（本题有可重遍历列表）：** 预览使用由 `iter(rows)` 建立的一个来源；完整导出重新调用 `select(iter(rows),...)` 或先物化完整结果再按需要展示，不要错误地拿预览已消费的共享 iterator 的剩余部分当成完整导出。
- **策略二（若只有一次性来源）：** 在任何会丢失前缀的预览之前，先依合同把需要重放的原始记录或规范化结果**保存**到列表，再分别预览和导出。保存整批结果会带来随数据量增长的内存成本，并影响错误暴露时点；若前缀已经被消费且从未保留或无法重新取得来源，不能凭空恢复。两个策略分别依赖**可重遍历来源**与**明确保留数据**。

<!-- answer:end -->

<!-- quiz-question: id=E2 score=10 -->
### E2. 失败后分别留下了什么（10 分）

三种消费方式每次都由 `probe()` 创建独立输入。坏记录放在第二条；`next(upstream)` 是一次真实推进，并非无副作用的查看。

~~~python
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
~~~

1. **（5 分）** 写出三个模式各自的返回元组，或用字段一致的表格给出全部六项。准确标明 read / clean / filter / caught 的顺序，以及哪个模式在失败前已把一项交付给 `delivered`。
2. **（3 分）** 解释 `rest` 的结果与外部上游尾部之间的关系：错误在哪一层产生，传播出哪些正在运行的生成器？`next_raw` 成功是否证明失败的流可以恢复？在它执行以后再消费同一个 `upstream`，还能得到第三条吗？
3. **（2 分）** 比较 `result = list(stream)` 与 eager 路径的 `result` 绑定及先前效果。为什么旧值保留不代表整段调用“完全没执行”或自动回滚？只比较最终 result 能否区分二者，最小还需观察哪项证据？

#### E2 作答区

<!-- answer:start -->

**（1）三个模式的完整返回元组（5 分）**

```python
# mode == 'manual'
(
    'old',
    ['a'],
    [
        ('read', 'a'),
        ('clean', 'a'),
        ('filter', 'a'),
        ('read', 'bad'),
        ('caught', 'manual'),
    ],
    [],
    True,
    [],
)

# mode == 'list'
(
    'old',
    [],
    [
        ('read', 'a'),
        ('clean', 'a'),
        ('filter', 'a'),
        ('read', 'bad'),
        ('caught', 'list'),
    ],
    [],
    True,
    [],
)

# mode == 'eager'
(
    'old',
    [],
    [
        ('read', 'a'),
        ('clean', 'a'),
        ('read', 'bad'),
        ('caught', 'eager'),
    ],
    'not-created',
    True,
    [],
)
```

各位置的含义按题目 `return` 顺序为：`result`、`delivered` 中的 key 列表、`events`、`rest`、`next_raw is rows[2]`、最后的 `list(upstream)`。

- **manual：** `for row in stream` 首先通过 `normalize` 取得 a（read、clean），交给 `nonblank`（filter），最后将这条新产出**成功追加到 `delivered`**；再推进时 `normalize` 读到 bad 的整数 text，追加 `read bad` 并抛 `TypeError`，未对 bad 追加 clean/filter。捕获后记 `caught manual`。`result` 在该分支始终没有被重新赋值。
- **list：** `result = list(stream)` 在右侧确实先取得过合格 a（相同 read、clean、filter 事件），但随后 bad 导致右侧抛异常，`list(...)` **未正常返回**，左侧 `result` 未完成新绑定，仍为 `'old'`；题目没有手动向 `delivered` 追加任何项，因此其 key 列表为空。
- **eager：** `cleaned = list(normalize(upstream, events))` 对 a 已进行 read/clean，随后读到 bad 并抛异常；第一阶段物化没有正常返回，`cleaned` 未成功绑定；第二阶段 `nonblank(cleaned, events)` **根本没有创建或执行**，所以不存在任何 filter 事件，`result` 仍为 `'old'`，`delivered` 为空。

**（2）错误传播、`rest` 与外部上游尾部（3 分）**

- 错误源自内层 `normalize`：在原始记录 bad 上判断 `row['text']` 不是 `str` 后执行 `raise TypeError(...)`，而不是来自 `nonblank` 的真假筛选。对于 manual/list 路径，异常**先逸出 `normalize`，再沿正在执行的 `nonblank` 生成器传播到消费者**，两层生成器都异常终止；对于 eager，`normalize` 直接被第一阶段的 `list()` 消费并异常终止，`nonblank` 尚未创建。
- manual/list 里 `rest = list(stream)` 只再次消费**已经终止**的外层生成器，故均是 `[]`，并未重新执行失败的代码。eager 根本没有 `stream`，按表达式分支直接取得字符串 `'not-created'`。
- 原始 iterator `upstream` 在错误发生时已经依次交出了 **a、bad**，但尚未交出第三条 c；生成器失败并不会把 c 从**独立保存的上游 iterator** 中拿走。故 `next_raw = next(upstream)` 取到的确实是 `rows[2]` 原对象，比较结果为 `True`。这只是**调用方对原始上游进行的一次新的真实消费**，并不证明失败的生成器可以恢复。正因为 c 已被这一调用取走，紧接着 `list(upstream)` 得到 `[]`，不能说 c 从未存在或在失败时已被处理。

**（3）赋值失败、历史效果及最小区分证据（2 分）**

`result = list(stream)` 与 eager 路径的 `result = list(nonblank(...))` 都没有完成右侧求值，因此各自保留初始化的旧值 `'old'`。但是：

- list 路径**执行过** `normalize(a)`、`nonblank(a)`，所以保留 `('filter','a')` 事件；物化过程中临时接收的 a 没有通过成功的 `result` 返回给调用方。
- eager 路径**仅执行过** `normalize(a)`，在其第一次完整物化过程中失败，尚未进入 `nonblank`，所以没有 `filter` 事件。
- manual 路径同样先经过两个处理层，但在异常前将 a 显式存入 `delivered`；这与 list 路径的内部临时收集形成区别。

所以**仅比较最终 `result`（三者同为 `'old'`）不足以区分执行路径**；至少还要观察例如 `events` 中是否出现 `('filter','a')`（区分 eager 与其余两者），以及 `delivered` 是否已保存 a（区分 manual 与 list）。异常和旧值保留不会自动回滚先前的 read、clean、filter、副作用或上游消费。

<!-- answer:end -->

<!-- quiz-section: id=F score=18 -->

## F. 有限工程应用（18 分）

只实现一个小型接口，用合成数据说明合同。它是测验应用题，不是 capstone；无需命令行、配置系统、真实项目接入或通用校验框架。

<!-- quiz-question: id=F1 score=18 -->
### F1. 为本地化预览实现流式接口（18 分）

本地化预览需要逐条获得规范化记录。请实现生成器函数
`iter_localized(records, events)`，并按下面的**明确合同**作答；不能直接导入本章实验来代替实现。

**输入与产出合同**

- `records` 是有限 iterable，元素为普通 dict，必有 `key`、`text`、`tags`；`tags` 已保证是仅含字符串的普通 list。本题只要求显式检查 key / text 是否为字符串，其他形状错误不扩充为新需求。
- `events` 是调用方提供的普通 list；只按合同追加事件，不清空已有记录。
- 调用函数只创建生成器，不提前遍历输入、不新增事件。消费时按输入顺序处理；每开始处理一条，先追加 `("read", 原始key)`。
- key / text 任一不是字符串，立即抛出 `TypeError`；不要跳过、修复或隐藏它。该条已有 read，不能有 emit；此前效果不回滚。
- key 用 `strip().casefold()` 规范化，text 去除两端空白。规范化后 text 为空的记录不产出，但其 read 保留；不去重、不排序，不额外禁止空 key。
- 每个合格项产生一个新 dict，恰含 key / text / tags。tags 使用源列表的**新浅拷贝**，使调用方给产出 tags 追加字符串不影响源 tags；不调用深复制工具，不依赖字符串身份。
- 交出该新 dict 之前追加 `("emit", 规范化key)`。在 yield 处暂停，不为未来一次消费预读下一条；不直接修改源记录、源 tags 或打印。
- 空输入自然结束且无事件。保留生成器并 `break` 后，可以继续消费剩余项；正常耗尽后不会重放。任何未处理错误传播出本次生成器后，本次执行终止。

可从以下合成输入构造你的实验，各组实验自行建立独立输入和事件列表：

~~~python
def sample_rows():
    return [
        {"key": " Menu.Start ", "text": " Start ", "tags": ["ui"]},
        {"key": " Menu.Blank ", "text": "  ", "tags": []},
        {"key": " Menu.Quit ", "text": " Quit ", "tags": ["ui"]},
    ]
~~~

1. **实现（10 分）** 给出完整 `iter_localized(records, events)`。评分分别覆盖：创建/按需推进 2 分；read 与错误时点 2 分；规范化/过滤/顺序 2 分；新 dict 与 tags 所有权 2 分；emit、暂停与结束/错误传播 2 分。允许把小步骤拆为普通辅助函数，但无需额外抽象。
2. **合同解释（4 分）** 用两个简短段落说明：
   - **2 分：** 同一份资源要先预览第一条、再完整导出时，你为“可重遍历列表”和“调用方提供的一次性迭代器”分别选择什么策略？说明为重放而保存数据的时机与代价，不要声称对已消失的前缀还能凭空恢复。
   - **2 分：** 消费者原地修改产出 tags 与给产出 text 重新赋值分别影响什么对象？新 tags 列表的合同能否推广成任意嵌套数据的深快照？同时说明按条惰性读取是否保证源记录在创建时就被冻结。
3. **聚焦验证（4 分，每组 1 分）** 写出四组可运行的纯内存断言，可共用你的函数与 `sample_rows()`；每组应断言关键状态，而非只打印：
   - 正常完整消费：结果内容与顺序正确，产出 dict 和 tags 的身份满足合同，修改产出 tags 不影响源 tags。
   - 空输入：结果与事件均为空。
   - 创建、一次产出与继续消费：创建时无事件，取得首项时只读第一条；继续消费后拿到尾部，重复消费同一对象为空；对原始列表的新调用可重放。
   - 第二条 text 改为整数：用外部持有的上游迭代器和手动 `delivered` 收集，捕获 `TypeError` 后验证已交付项、失败前事件、失败生成器已终止以及上游尚未处理的尾部。若调用 `next(upstream)` 验证尾部，明确把它算作一次消费。

作答只需覆盖这个合同。有限断言通过不等于证明所有第三方迭代器的行为，也不构成速度或内存占用基准。

#### F1 作答区

<!-- answer:start -->

**（1）`iter_localized(records, events)` 的完整实现（10 分）**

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

**逐条核对合同：**

- `iter_localized` 的函数体含 `yield`；调用时只完成正常的实参求值和绑定，返回 generator object，**不执行函数体的 `for`、不遍历输入也不追加事件**。消费者的第一次 `next()` / `for` 迭代才进入函数体。
- 每取得一条记录，先读取题目保证存在的原始 `key` 并追加 `('read', 原始key)`；再检查 `key`、`text` 都为 `str`，不合格立即抛 `TypeError`，本条不 `emit`、不 `yield`，之前的事件及已交付项仍保留。
- 合格的 key 用 `.strip().casefold()` 规范化，text 用 `.strip()`；**仅过滤规范化后 text 为空的记录**。即使 key 规范化为空也不额外拒绝；不执行去重或排序，合格结果维持输入中的相对顺序。
- 每个合格项新建**恰含** `'key'`、`'text'`、`'tags'` 三个键的字典。`list(record['tags'])` 为本题 `list[str]` 创建新的外层 tags 列表，保存原字符串元素的引用；输出和来源不共享这个可变 tags 容器。
- 先追加 `('emit', 规范化key)` 再 `yield item`。此时暂停、保留迭代位置，不预读下一条。空输入自然到末尾且无事件；无新产出后正常耗尽；未捕获的 `TypeError` 使本次生成器异常终止。函数没有打印或修改源字典、源 tags。

**（2）合同解释（4 分）**

**预览与完整导出（2 分）：** 如果来源是题目中的**可重新遍历列表**，可给预览和完整导出分别新建 `iter_localized(records, fresh_events)` 生成器，并分别从该列表的新迭代位置消费；预览首项不会耗尽另一个生成器的输入，前提是源列表在两次读取之间满足所需的内容稳定性。若调用方只有**一次性 iterator**，则不能在预览取走第一条后再对同一个 iterator 执行一次 `iter()` 就指望得到全量：它只会继续从当前位置读。若要求重复使用，必须在预览前先从原始来源**显式物化保存**原始数据或全部规范化结果，或要求调用方另行提供可重新创建的独立来源；若采用缓存，保留整批数据可能需要随输入量增长的内存，并使读取、异常暴露的时点前移。**已经消费又未保存、也不能重新获得的前缀无法凭空恢复。**

**对象所有权与快照边界（2 分）：** 每个合格产出是一个**新外层字典**，`item['tags']` 是源 tags 的**新列表**。消费者执行 `item['tags'].append('new')` 只修改该新列表，不影响源列表；执行 `item['text'] = 'changed'` 只重绑产出字典的 `'text'` 槽位，不改写源记录的 `'text'` 槽位（字符串不可变）。本题 tags 已保证只含字符串，所以浅拷贝足以隔离“向 tags 列表追加字符串”的效果；但它**不能推广成任意嵌套可变对象的独占深快照**。同时，生成器创建时没有遍历或复制源记录；若在第一次或后续推进前修改了仍被来源引用的记录，其字段会按**实际读取时的状态**被处理，惰性读取不等于创建时冻结输入。

**（3）四组独立、可运行的纯内存断言（4 分）**

以下 `sample_rows()` 与四组测试可紧接上面的 `iter_localized()` 运行。每组独立建立样本、事件列表和生成器，不沿用前组状态；均只使用合成内存数据。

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

以上断言只证明本题规定的有限输入与这些具体执行路径符合合同；它们不构成对任意第三方 iterator、并发读写、性能或整体资源业务规则的保证。

<!-- answer:end -->

---

## Codex 批改记录（逐题审批，2026-10-29）

### 审批边界与原卷保留基线

- 审批对象：P4 / C20 生成器函数状态，角色 normal；本次审批起始阶段为 `quiz_review`，完成后移交 `stage_note`。
- 唯一课程范围入口仍为 C20 启动模板；本次不增加考察范围，不创建 capstone 或下一章工件。
- 只追加批改内容，保留题干与原始作答。批改前原卷为 66841 字节、1148 行，SHA-256：`2a9e5a100fc916d222d3bd03dd0a257c177c7df5057901923c2d18bcd649bc6e`。
- 下列位置均为追加前原答案正文行号；追加不改变这些行号。客观行为以项目 `.venv-py314` 解释器核验，格式问题与知识错误分别判断。

### 逐题覆盖账本

<!-- C20_REVIEW_CURSOR:stage_note -->
逐题审批、分值复核及学习画像同步已完成 **11 / 11**，稳定总分 **100 / 100**；最后已审批题 **F1**。下一原子动作是 C20 `stage_note`，本轮未开始笔记或最终收束。

| 题号 | 满分 | 原答案位置 | 审批状态 | 得分 | 发现 / 验证 |
| --- | --- | --- | --- | --- | --- |
| A1 | 6 | L66–L114（A1 作答区） | approved | 6 | 对象/终止正确；澄清 yield 与消费用词 |
| A2 | 6 | L132–L150（A2 作答区） | approved | 6 | 四项判断正确；限定按需推进保证 |
| B1 | 9 | L203–L237（B1 作答区） | approved | 9 | 五行输出精确匹配；调用/绑定正确 |
| B2 | 9 | L283–L350（B2 作答区） | approved | 9 | 恢复、局部重绑、共享 tags 均正确 |
| C1 | 8 | L402–L425（C1 作答区） | approved | 8 | 时点、作用域、参数与列表引用正确 |
| C2 | 8 | L470–L498（C2 作答区） | approved | 8 | 创建/推进失败及属性查找正确 |
| D1 | 8 | L549–L578（D1 作答区） | approved | 8 | 终止与产出正确；修正角色变化措辞 |
| D2 | 8 | L626–L686（D2 作答区） | approved | 8 | 顺序委托、空段与两层结束正确 |
| E1 | 10 | L745–L795（E1 作答区） | approved | 10 | 消费量、暂停/耗尽与重放正确 |
| E2 | 10 | L864–L937（E2 作答区） | approved | 10 | 三路径正确；区分赋值失败与未到达 |
| F1 | 18 | L989–L1147（F1 作答区） | approved | 18 | 实现与四组断言通过；限定物化策略的必要性 |

### 逐题审批详情

#### A1 审批：6 / 6

- **评分：** 对象与身份 2/2；暂停/终止 2/2；耗尽与重新创建 2/2，无扣分。
- 对象三层分类、四个身份判断和两次独立执行均正确；两项列表元素共享原字典的说明准确。正确把第二次成功产出与随后观察到 StopIteration 分开。
- **非扣分用词澄清（L74、L113）：** “yield row 返回其引用”在这里应读作“yield 交出该字典，使本次 next() 返回它”，不是生成器函数执行 return 而结束；“list(left) 只查看”也应理解为发起消费，只是已耗尽而没有新的函数体推进。原答后文已经明确这些控制流边界。
- **核验：** 项目 Python 3.14.5 断言确认四个身份结果、第二项仍为原字典、再消费为空，以及新调用的两项共享同一源对象。

#### A2 审批：6 / 6

- **评分：** 四条各 1.5/1.5，无扣分。实参效果与匹配错误、新外层与深快照、结果与效果、保留对象与内存、暂停与共享可变状态，均区分正确。
- **非扣分边界补充（L145）：** “可按需逐项生产”宜精确为“消费者请求可以推进生成器直到下一次产出或结束”。生成器语法本身不保证函数体不会预先物化，也不保证每交付一项只读取一条输入；过滤一次可能跳过多条。本题所述流式设计成立，但不能把它提升为任意生成器函数的自动保证。
- **核验：** 与 B1 的调用前效果、B2 的共享数据以及后续 E/F 消费路径交叉验证；无需以性能基准评价本题。

#### B1 审批：9 / 9

- **评分：** 五行输出及快照 4/4；失败调用时间线 3/3；成功调用与恢复 2/2，无扣分。
- 原答五行输出与实际运行逐字一致；created 为三项、started 为四项，后续追加没有延长已创建的元组。原答已限定本题事件内部也是不可变内容，没有把浅快照泛化为深快照。
- 参数匹配失败前 pick() 已运行，rejected 未获得新绑定；成功调用先返回生成器，首次 next() 才读取修改后的字典，解释准确。list(stream) 虽得到空列表，仍恢复执行 finish 后结束。
- **核验：** 直接执行题干并与 L206—L212 的原答文本比较，同时断言事件数量、对象身份和最终事件顺序。

#### B2 审批：9 / 9

- **评分：** 检查点事件与身份 3/3；对象内容与引用图 3/3；最后恢复与独立状态 3/3，无扣分。
- 正确区分调用方 source 重绑、left 局部 record 重绑和 tags 原地追加；a/b/original 继续指向 D0，c 指向新字典，只有 tags 共享。
- 原答特别指出第二次 yield 后还会创建 text 为 Begin!! 的局部新字典，再检查条件并结束（L347），这一细节正确。没有把该字典误算作第三项，也没有把 left 耗尽误当作 right 自动恢复或结束。
- **核验：** 四条检查点事件、四个身份判断、三个字典内容、最后两个事件及 right 尚有一次独立产出，均通过内存断言。

#### C1 审批：8 / 8

- **评分：** 完整输出 3/3；来源与列表时间线 3/3；名字和作用域 2/2，无扣分。
- 两次 source() 都在创建阶段作为最左侧 iterable 表达式或实参求值执行；表达式保存 L0 的迭代器，函数形参保存 L0 引用，函数体到消费时才取得并使用遍历入口。旧列表追加可见、外层 values 重绑不追溯改变既有引用，解释准确。
- config 来自真实 enclosing 函数层；乘积在推进时读取其条目，而函数 factor 保持调用时绑定的整数 2。原答明确参数绑定不等于深复制或禁止重绑，两个内部 item 也不覆盖外层 item。
- **核验：** 完整打印结果、两次 source/一次 body 事件、两个结果列表及外层 item 均通过项目解释器核验。

#### C2 审批：8 / 8

- **评分：** 输出/异常位置 3/3；绑定/失败状态 3/3；题内变体 2/2，无扣分。
- 原答准确区分 genexp 创建时获取迭代器失败、生成器函数首次推进时进入 for 失败；expression 旧绑定保留，function 已绑定后异常终止，已有事件不回滚。再次消费为空不证明此前正常成功。
- 变体第一次产出 A，第二次在整数的 strip 属性查找处抛 AttributeError；没有误说成已经进入一个 strip 方法。也没有混淆来源可迭代与元素操作成功。
- **核验：** 原程序三行输出与两条变体路径的首次产出、异常类别、后续耗尽均通过项目解释器核验。

#### D1 审批：8 / 8

- **发现与纠正（L577，非扣分）：** “字典由产出值变成了列表中的一项”应改述为“字典由原先的终止值改为产出值，因此被 list 收集为一项”。终止值与产出值是这次代码改动前后的不同角色，不能跳过这个变化。L562—L574 的解释和两个结果已正确，判为局部措辞问题，不按主干误解扣分。
- **评分：** 三行输出 3/3；两次终止摘要的去向 3/3；yield 变体与结束边界 2/2，无扣分。
- 正确把 yield None 视作成功交付；return 摘要由触发结束的那次推进携带，list/for 不把它纳入普通元素，后续 next 不重发摘要。手工 StopIteration 的补充说明也准确，不作为额外评分门槛。
- **核验：** 三行输出、首次终止摘要、后续 None、变体的两项列表与自然结束，以及所述现代 Python 异常边界均与当前运行模型一致。

#### D2 审批：8 / 8

- **评分：** 事件与跨空段推进 3/3；身份/创建与启动 3/3；剩余消费与两层结束 2/2，无扣分。
- 八条新增事件顺序准确；同一次 next(outer) 可完成 A、空子段并到达 B 的下一项。B 对象早已创建，B 函数体晚启动；空子段仍有 start/end，零产出不等于零执行。
- 正确保留原字典身份，也注意到先前事件中的不可变字符串不会随源字段更新。原答将 B 暂停在 yield、outer 暂停在委托中分开，末尾三个收尾事件和空 tail 正确。
- **核验：** 创建/首次/再次推进快照、原对象身份、修改后的 key 和最终三条事件通过项目解释器断言。

#### E1 审批：10 / 10

- **评分：** 输出/快照/消费量 4/4；break 与各自 end 3/3；共享游标/重放策略 3/3，无扣分。
- 正确统计右侧为获得 b 读取 blank 与 b 两条；keys() 只消费结果列表。after_left 时上游已经耗尽而 right 仍暂停，只有进一步推进 right 才执行自己的 end，解释完整。
- 新生成器不重置同一个 upstream；新列表迭代器才从当前源列表开头重遍历。原答给出的独立遍历或显式保存数据策略均可行，并说明共享对象、内存与错误时点代价。
- **核验：** 三行输出、两个快照、读取/产出分布、end 顺序及重放结果通过项目解释器核验。

#### E2 审批：10 / 10

- **发现与纠正（L930，非扣分）：** 不能把两条路径的 result 赋值都说成“右侧求值未完成”。list 路径已经进入 result = list(stream)，右侧消费中失败；eager 路径在前一条 cleaned = list(normalize(...)) 失败，根本尚未执行 result 那条赋值。L920 已明确后者未创建/执行 nonblank，故这是后文概括不严，不据此认定机制误解或重复扣分。
- **评分：** 三种返回元组 5/5；传播/终止/上游尾部 3/3；绑定/部分效果与证据 2/2，无扣分。
- 三种模式六个字段与事件顺序正确。manual 保留已交付项；list 的临时接收不完成调用方绑定；eager 没有 filter。normalize 异常逸出后，正在消费它的 nonblank 也终止，但外部保存的原始上游仍有第三条。
- “观察即消费”的解释准确：next_raw 取得第三条之后，紧接着 list(upstream) 才为空，不能倒推失败时尾部已被处理。
- **核验：** 三种返回元组、事件和独立上游尾部的身份/消费状态通过项目解释器核验。

#### F1 审批：18 / 18

- **发现与纠正（L1026，非扣分）：** “必须在预览前先完整物化”应限定为你选用的策略，不是所有可行重放方案的必要条件。也可以从首次消费起保留需要重放的前缀，之后把已保存部分和继续消费所得部分交给完整导出。关键是不能丢失所需数据；是否先消费完整来源，要按重放、失败时点和内存合同选择。题目要求可行策略，原答的完整物化或独立来源方案已满足，不要求新增实现，也不扣分。
- **实现：10/10。** 创建/按需推进、read/错误时点、规范化/过滤/顺序、新 dict/tags 浅拷贝、emit/暂停/结束各 2/2。类型检查前有 read，失败记录没有 emit；不会预读下一条，不清空原事件，不修改源记录。空 key 与重复 key 未被越权拒绝或去重。
- **合同解释：4/4。** 重放策略及代价 2/2；对象所有权与快照边界 2/2。正确区分独立遍历入口与源内容稳定性、tags 新列表与共享字符串元素、字典槽位重新绑定与字符串修改、读取时状态与创建时快照。
- **四组验证：4/4，每组 1/1。** 正常内容/身份/所有权、空输入、首次消费/继续/耗尽/重放、错误后的已交付项/事件/外部尾部均覆盖。异常后有 caught 断言，测试不会把根本没抛错的路径误当成功；哨兵检查和 next(upstream) 的消费效果表达准确。
- **核验：** 在 CPython 3.14.5 下，将原答案两个 Python 块按原顺序在内存执行，四组断言全部通过。补核已有事件保留、非法 key、空/重复 key、读取时源变化、全过滤及 break 后继续也通过；这些仅验证题内已有合同，不是新增评分门槛。
- **证据限制：** 同意 L1146 的有限结论；这些验证不证明任意第三方迭代器、并发、真实业务全合同或速度/内存基准。同一原因不会在实现、解释和验证处机械重复扣分。

### 分值复核与审批结论

| 分区 | 逐题复核 | 得分 |
| --- | --- | --- |
| A | A1 6 + A2 6 | 12 / 12 |
| B | B1 9 + B2 9 | 18 / 18 |
| C | C1 8 + C2 8 | 16 / 16 |
| D | D1 8 + D2 8 | 16 / 16 |
| E | E1 10 + E2 10 | 20 / 20 |
| F | F1 10 + 4 + 4 | 18 / 18 |
| 总计 | 11 / 11 题已审批；各题小问与分区复核一致 | **100 / 100** |

程序已核对题号无遗漏、逐题得分与详情一致、分区和总分均为 100、扣分合计为 0。D1、E2 的局部措辞与原答上下文中的正确机制已分别核对；F1 给出了题目要求的可行策略。上述澄清不构成新扣分，也不因同一表述在不同层次出现而重复评价。

**审批结论：C20 阶段测验通过。** 当前仅完成测验审批；C20 尚未最终收束，P4 尚未关闭。没有已排期的测验前 capstone，不把 F1 或候选管线追认为项目关卡。

### 本阶段末评语与能力判断

你已经能把函数对象、调用时绑定、延迟执行、暂停恢复、正常/异常终止与消费者行为组织成连贯的时间线，并用引用关系解释共享可变数据、局部重绑和独立执行状态。C1—E2 的答案不仅给出正确结果，还能定位具体的消费动作、属性读取失败、部分交付和上游剩余状态。

F1 证明你能把这套模型落实为小型流式接口：输入检查、事件顺序、过滤、对象所有权和失败后行为都有清楚的合同，并能用四组可运行断言提供相应证据。原答明确了有限验证、数据保存和可重遍历的边界，没有把惰性当成自动快照、自动回滚或性能保证。

**当前能力判断：中级入门前段已经稳固；C20 生成器函数状态与有限流式接口主干达到优秀，具备独立审查、实现和验证小型同步流式数据流程的能力。** 这不表示已经掌握双向协程、异步、通用资源管理、性能基准或任意业务框架。

没有发现活跃的主干误解。下一步应保持三项精度纪律：说清对象在代码改动前后的产出/终止角色；先判定控制流是否到达赋值，再讨论右侧失败和绑定；把所选工程策略与所有可行策略的必要条件分开。

### 学习画像更新（可复用）

- **阶段与证据：** P4 / C20，normal；阶段测验 100/100、A1—F1 共 11/11 题完整审批。当前项目 CPython 3.14.5 已核验题干输出、身份、事件、异常与消费状态，F1 原答实现及四组断言通过。
- **稳定强项：** 调用与启动分离；暂停/恢复/终止追踪；独立局部状态与共享对象；genexp 最左侧求值和后续名字读取；最小顺序委托；共享上游、重放、失败前效果与数据所有权；以有限断言验证明确合同。
- **当前精修：** D1 L577 的角色变化措辞；E2 L930 的“赋值已开始失败”与“赋值未到达”；F1 L1026 的全量物化是选用策略而非普遍必要条件。均为非扣分澄清，不据此虚构反复薄弱点或补考要求。A1/A2 的交付/消费用词和按需推进保证另见逐题说明。
- **能力层级：** 中级入门前段已经稳固；生成器有限主干优秀，能够独立解释并实现小型同步流式接口的对象、消费和失败合同。
- **后续关注：** 将结果等价、消费次数、时点、身份和副作用分别取证；后续讨论等价工作负载或基准时，仍须先固定消费合同，不把本章断言当作速度或内存测量。
- **下一原子动作：** 画像同步完成后进入 `stage_note`，在现有 `notes/P4_Functions_and_Generators.md` 追加 C20 阶段末笔记；本轮不生成笔记、不执行最终收束、不创建 C21 启动模板，也不更新用户级记忆。

### 验证与保留记录

- 逐题运行核验只使用项目解释器和合成内存数据；F1 两个原答案 Python 块按原顺序执行，未改写实现后再冒称原答通过。
- 原卷前缀 66,841 字节的 SHA-256 在每次追加批改后保持与审批前基线一致；11 个原始作答区保留。读出的行号仍对应原卷。
- 全卷严格校验通过：6 区、11 题、28 个 Python 块，无待填题干或未审批题目；围栏、题号、分值及答案区有效。画像精确回读与旧历史保留检查通过。
- 本轮仅编辑考卷追加区与授权的学习画像，不操作 tests/，不清理或暂存其他文件。
- 上次补丁因片段顺序回退而匹配失败；本次恢复已确认无部分写入，并采用唯一文本预检与按文件位置排序后，通过同一规定编辑链路成功继续。

<!-- C20_PROFILE_SYNC:complete -->
2026-10-29：`notes/Python_Learning_Profile.md` 已依据本次稳定证据同步；旧历史评估完整保留。审批阶段完成，后续仅待 C20 阶段末笔记及其后的生命周期关卡。
