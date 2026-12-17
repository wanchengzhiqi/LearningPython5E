# P4 / C19 Advanced Function Topics

> LearningPython · 长期章节复盘笔记  
> 语义基线：**Python 3.14.5**；学习环境沿用 `.venv-py314`。  
> 整理日期：2026-09-23。

本笔记的解释顺序是：**名字 → binding（绑定）→ 对象 → 调用 → 时间线 → 状态变化 → 合同与证据**。正文恢复知识机制；实验集中保存在第 16 节；正式测验的历史证据与能力解释单列在第 17 节。

**阅读前：来源、缺口与真实性边界**

本次完整读取了《粘贴的 markdown (1)。md》。它是归档任务说明和主题清单，**不是 C19 会话转录，也不是学习完成证据**。按会话标题、测验文件名、主题及具体批改时间检索后，得到了一些历史摘要；文件目录核查只找到本次任务附件，没有取得独立的 C19 源文件。这里的“未取得”只描述本次可访问范围，不表示这些资料从未存在。

| 来源编号 | 来源 | 本次取得情况 | 可以支持的结论 |
| --- | --- | --- | --- |
| S0 | 本次完整任务附件 | 已通读 | 归档范围、解释方法、版本基线、交付要求 |
| S1 | C19 历史会话检索摘要 | 摘要，非完整原始消息 | 试卷主题对应、批改摘要、章节关闭记录；须保留证据等级 |
| S2 | Python 官方 3.14 文档，中英文 | 已核验相关条目 | 版本敏感语义；不证明用户原会话学过这些条目 |
| S3 | 本次编写并在 CPython 3.14.5 运行的实验 | 新编重建实验 | 本文具体代码的输出与机制；不冒充原实验源码 |

**未能读取的来源：**

| 原始来源 | 缺口造成的限制 |
| --- | --- |
| `P4_C19_Advanced_Function_Topics` 从开头到结尾的全部用户消息与助手回复 | 无法证明所有原子步骤、追问、纠偏和综合关卡均已保留；无法恢复逐轮演化史 |
| C19 startup template；检索摘要提到的文件名为 `C19_ADVANCED_FUNCTION_TOPICS_STARTUP_TEMPLATE.md` | 无法核对原始启动约束全文；本次以 S0 和当前项目要求为准 |
| `stage_quiz_advanced_function_topics.md` | 无法逐字复核原题、作答区与原始答案 |
| `stage_quiz_advanced_function_topics_graded.md` | 无法独立重新审核逐题评分依据 |
| `stage_quiz_advanced_function_topics_bak.md` | 无法确认备份卷和正式卷的全部异同 |
| `stage_quiz_advanced_function_topics_bak_answered.md` | 无法复核完整标准答卷 |
| 原会话中的全部实验脚本，尤其 `c19_05` 至 `c19_12` | 本文相应实验均为重建版本；原建议文件名和原代码未获核对 |

正文中的定义、对象图、反例、工程 API 及执行轨迹，除明确注明 S1 的历史摘要外，均属于**按 S0 范围重建的复盘内容**。“常见误区”不等于“用户曾犯过此错”。没有证据的内容不标为“本章已掌握”；`annotationlib` 的详细学习程度尤其未能确认，只保留理解 3.14 注解所需的最小边界。

图中引用关系统一按“名字／slot／binding → 对象”理解。函数与环境之间的连线标明其含义；它不是函数调用箭头。图中 F、B、L 等是解释标签，不是内存地址。

## 0. Chapter Map

### 0.1 在 P4 中的位置

C16 解决“怎样创建并调用一个函数”；C17 解决“名字从哪里解析”；C18 解决“实参怎样绑定到形参”。C19 把这三件事组合起来：**把函数当数据组织，把环境当状态理解，把调用当合同执行**。

| 章节边界 | 本文保留的连接 | 不在本章展开的内容 |
| --- | --- | --- |
| C16 Function Basics | 函数对象、`def` 执行、`return` | 不重新铺开整章函数入门 |
| C17 Scopes | LEGB、自由变量、`nonlocal` | 不扩展完整作用域和 `locals()` 专题 |
| C18 Arguments | 实参／形参、默认值、位置与关键字绑定 | 不重做全部参数组合题 |
| C20 Iterations and Comprehensions | 仅用迭代器的消费时机解释 `map`／`filter` | generator、`yield`、生成器协议及推导式专题 |
| C21 The Benchmarking Interlude | 只作复杂度和资源边界判断 | 基准框架、计时方法与性能排行榜 |
| 后续内容 | 注明需要更强类型表达或显式对象状态的情况 | decorators、完整 typing、ParamSpec、Protocol、async、大型 OOP、字节码深挖 |

### 0.2 六个核心问题

1. 保存、传递、返回的是函数对象，还是一次调用的结果？
2. 谁决定何时调用，怎样传参，怎样处理结果与异常？
3. 函数读取的是哪个 binding？它何时读取？该 binding 当前指向什么对象？
4. 多个调用的局部绑定独立时，是否仍能共享同一可变对象？
5. 递归为什么终止？终止性与资源足够是同一件事吗？
6. 注解、签名、绑定检查、真实调用分别提供哪一种证据？

### 0.3 覆盖与来源清单

| 主线 | 正文位置 | 历史证据与本次处理 |
| --- | --- | --- |
| 一等函数、别名、容器、传入／返回、HOF | 1–2 | S1 有 Q1/Q2 主题摘要；细节重建 |
| callback、注册／执行、dispatch、pipeline、合同 | 2、11–12 | S1 有相关测验主题；API 为本次重建 |
| lambda 的共同语义与边界 | 3 | S1 有 Q3 主题摘要；示例重建 |
| closure、共享 binding、环境隔离、对象共享、nonlocal | 4 | S1 有 Q4 及高风险通过摘要；机制重建 |
| loop late binding、两种修复及签名差异 | 5 | S1 有 Q5 及高风险通过摘要；源码未取得 |
| for、comprehension、map、filter、reduce、求值时机 | 6 | S1 有 Q6 主题摘要；只保留有限工程定位 |
| 递归、局部绑定、回退、终止量、结构递归、环、迭代 | 7–9 | S1 有 Q7/Q8 及高风险通过摘要；实验重建 |
| annotations、三个时间、前向引用、future 边界 | 10 | S1 有 Q9 主题与通过摘要；S2 核验、S3 实测 |
| annotationlib | 10.8 | 原学习深度不明；最小版本核验补充 |
| Callable、callable、signature、bind、业务合同 | 11 | S1 有 Q10 主题摘要；证据模型重建 |
| rule／observer 异常、副作用、状态归属 | 12 | S1 有 Q11 通过摘要；完整 API 重建 |
| 正式测验逐题能力与章节收束 | 17 | 只能做到摘要级恢复，不能独立复判 |

## 1. First-Class Function Objects

### 1.1 `def`、函数对象与名字绑定

一等对象表示对象能够像其他数据一样被命名、存入容器、作为实参传递、作为结果返回。它不表示函数天然纯净、无状态或自动高效。

```python
def clean(text):
    return text.strip()

alias = clean
result = clean("  menu.start  ")
print(alias is clean)
print(result)
```

输出：

```text
True
menu.start
```

时间线：

| 时刻 | 动作 | 建立了什么 |
| --- | --- | --- |
| 编译本段源码 | 检查语法、确定作用域并准备函数体代码 | 尚未运行 `clean` 的函数体 |
| 执行 `def clean` | 创建函数对象，完成相关定义期处理 | 当前作用域 `clean → F` |
| 执行 `alias = clean` | 读取名字 `clean`，绑定另一个名字 | `alias → F` |
| 求值调用表达式 | 取得 F，求值实参，绑定参数 | 本次调用 `text → 输入字符串` |
| 执行函数体 | 调用 `strip`，执行 `return` | 调用表达式的结果为返回对象 |
| 完成赋值 | 将结果绑定到 `result` | `result → 返回的字符串` |

函数体代码存在，不等于函数体已经运行。默认值表达式可以在 `def` 执行时运行；Python 3.14.5 默认注解求值则推迟到需要时，详见第 10 节。

### 1.2 alias

`alias = clean` 不复制函数体，也不创建第二份闭包状态。两个名字指向同一个函数对象。

之后执行 `clean = other_function`，只是改动 `clean` 的 binding；原有 `alias` 仍指向先前对象。重新绑定名字不会追溯修改已经保存的引用。函数的 `__name__` 也不会因为多了一个别名就自动改成别名。

### 1.3 container slots

```python
def clean(text):
    return text.strip()

alias = clean
steps = [clean]
rules = {"trim": clean}
clean = None

print(alias("  A  "))
print(steps[0]("  B  "))
print(rules["trim"]("  C  "))
```

输出依次为 `A`、`B`、`C`。这些容器槽保存的是函数对象引用，不是以后重新解析字符串 `"clean"` 的指令。

```mermaid
flowchart TD
    A["alias binding"] --> F["函数对象 F"]
    S["steps[0] slot"] --> F
    D["rules['trim'] slot"] --> F
    C["clean binding"] --> N["None 对象"]
```

### 1.4 函数作为 argument

```python
def apply_once(operation, value):
    return operation(value)

print(apply_once(str.upper, "start"))
```

`str.upper` 是实参表达式，`operation` 是形参名；进入 `apply_once` 后，本次调用的 `operation` binding 指向该可调用对象。真正执行转换发生在 `operation(value)`，不是参数绑定时。

传函数不会自动复制它、冻结它的环境或检查其全部合同。

### 1.5 函数作为 return value

```python
def choose_rule(name):
    if name == "upper":
        return str.upper
    return str.strip

selected = choose_rule("upper")
print(selected("start"))
```

这里 `choose_rule(...)` 已执行，但被返回的 `str.upper` 尚未因此执行。直到 `selected("start")` 才执行选中的转换。

### 1.6 function object vs call result

| 表达式 | 求值内容 | 需要追问的对象合同 |
| --- | --- | --- |
| `f` | 查找名字，取得其引用对象 | 它现在是否仍绑定函数？ |
| `f(x)` | 调用 f，并取得返回对象 | 返回值是什么类型、代表什么？ |
| `factory(config)` | 调用工厂，可能返回函数 | 工厂的返回合同是否明确？ |
| `factory(config)(x)` | 先调用工厂，再调用其结果 | 两次调用、两套实参绑定 |
| `return f` | 返回 f 引用的对象 | 返回的是行为对象 |
| `return f(x)` | 先执行 f，再返回其结果 | 返回的是该次计算的结果 |

**不能一概说 `register(f())` 都错。** 如果 `f` 是返回 callback 的工厂，这恰好可能是正确写法；如果 f 是返回普通数据的处理函数，而注册接口需要 callable，才是合同错位。

## 2. Higher-Order Functions

### 2.1 HOF 定义

高阶函数接收函数作为参数，或返回函数，或二者兼有。在实际 Python API 中，接受范围经常放宽为符合合同的 callable。高阶不表示“嵌套层数多”，也不要求内部必须写 `lambda`。

### 2.2 callback

callback 是交给另一段代码、由那段代码在约定时机调用的行为对象。“回调”描述控制权关系，不表示一定异步、一定发生在未来线程中或只会执行一次。

例如 `sorted(records, key=key_function)` 同步使用回调；一个规则执行器也可在普通循环中同步调用 rule。这里仅解释回调机制，不扩展排序与异步专题。

### 2.3 registration vs execution

```python
callbacks = []
events = []

def register(callback):
    callbacks.append(callback)

def observer(text):
    events.append(text)

register(observer)
print(events)
callbacks[0]("checked")
print(events)
```

输出：

```text
[]
['checked']
```

本实现的注册动作只保存引用。不是所有名为 `register` 的 API 都保证如此：若实现主动做试调用，注册本身也可能执行用户代码。判断依据是实现与合同，不是函数名。

对 `register(build_callback(config))`，顺序是先求值 `config`、调用工厂、取得返回对象，再进入 `register`。工厂失败时，注册函数体尚未执行；注册之后回调失败，则保存引用早已完成。

### 2.4 dispatch table

dispatch table 把选择键映射到处理函数引用：

```python
rules = {"trim": str.strip, "upper": str.upper}

def dispatch(name, text):
    try:
        rule = rules[name]
    except KeyError:
        raise ValueError("unknown rule") from None
    return rule(text)
```

`try` 只围住查表。`rule(text)` 自己可能抛出 `KeyError`，那不是“找不到规则名”。把查表、执行、通知都塞进同一个 `except KeyError` 会丢失异常来源。第 12 节将此边界落实为完整 API。

### 2.5 pipeline

pipeline 把上一阶段结果作为下一阶段实参：

```python
def run_pipeline(value, steps):
    current = value
    for step in steps:
        current = step(current)
    return current

print(run_pipeline("  start  ", [str.strip, str.upper]))
```

结果为 `START`。这里没有自动复制中间对象；`current = ...` 只改变当前绑定。某阶段若原地修改对象，其他别名也可能观察到修改。

空 pipeline 在这个实现中返回原输入对象。中间函数隐式返回 `None`，后续阶段便接收 `None`，不会自动沿用旧值。某一步失败后，后续阶段未执行；先前副作用不会自动回滚。

### 2.6 callable contract

| 合同维度 | 应明确的问题 |
| --- | --- |
| 调用形状 | 几个位置参数？哪些关键字？是否只允许 `callback(text)`？ |
| 输入含义 | `text` 是否已经规范化？空字符串是否有效？ |
| 输出含义 | 返回转换结果、问题记录、布尔值，还是只通知？ |
| 调用时机 | 注册时、每条记录时、成功后，还是失败后？ |
| 次数与顺序 | 至多一次、恰好一次，还是允许重试？ |
| 状态 | 跨调用累计吗？多个注册项会共享状态吗？ |
| 副作用 | 允许写日志、改输入、更新计数器吗？ |
| 异常 | 传播、包装还是隔离？哪些工作在失败前已完成？ |

高阶 API 的正确性是调用方和 callback 的共同责任。`callable()` 只能回答其中很小一部分。

## 3. Lambda

### 3.1 expression-form function creation

`lambda parameters: expression` 是产生函数对象的表达式。求值 lambda 表达式创建函数对象；执行其函数体表达式发生在调用时。若有默认参数，默认值表达式在创建函数对象时求值。

```python
double = lambda value: value * 2
print(double(6))
```

输出为 `12`。把函数对象赋给名字，并不会消除 lambda 的函数语义。

### 3.2 与 `def` 的共同语义

二者都有参数绑定、局部作用域、返回结果、默认对象引用和外层名字查找。它们都可能形成闭包，都可能共享外层 binding，也都可能出现循环晚绑定。

`lambda x: x * 2` 与函数体为 `return x * 2` 的普通 `def`，在这段计算上等价；不是说其所有元数据都相同。lambda 的 `__name__` 通常为 `'<lambda>'`，普通 `def` 有声明名字，调试定位不同。

### 3.3 single-expression 边界

lambda 的函数体只能是一个表达式；可以是调用、条件表达式或构造容器，不能直接写普通 `return`、`try`、`for` 语句块。一个表达式仍可能非常复杂，“语法允许”不意味着适合维护。

它隐式返回表达式的结果。lambda 语法不能像 `def` 一样直接声明参数和返回注解；需要清晰签名、文档说明或多步控制流时，选择 `def`。

### 3.4 lambda 不等于 pure function

```python
events = []
record = lambda item: events.append(item)
print(record("seen"))
print(events)
```

输出为 `None` 和 `['seen']`。`append` 修改了列表，并返回 `None`；lambda 继承这些行为。使用 lambda 不会自动移除 I/O、异常或可变状态。

### 3.5 工程选择

短小、局部、一次性的转换可用 lambda；有业务名字、分支、日志、异常合同或需要独立复用时，用 `def`。选择依据是理解成本和接口表达力，不是“lambda 属于函数式，所以更高级”。

## 4. Closures

### 4.1 free variable

在这里，自由变量指内部函数使用、但没有在该函数本地绑定，而是来自词法外层函数作用域的名字。应将它与模块全局名字区分：函数引用全局配置，并不因此就有一份包含该配置的 enclosing closure cell。

### 4.2 enclosing binding

```python
def make_prefixer(prefix):
    def add_prefix(text):
        return prefix + text
    return add_prefix

ui = make_prefixer("ui.")
print(ui("start"))
```

`prefix` 是该次 `make_prefixer` 调用的局部参数 binding；对 `add_prefix` 来说，它是自由变量。外层调用返回之后，内部函数仍可访问相关 binding。

### 4.3 function + closure environment 的模型

闭包可理解为函数对象及其访问所需的外层绑定环境。它不等于“把当时变量值全部拷贝进函数”，也不等于“复制外层整个 frame”。

创建内部函数时建立与所需环境的联系；以后执行函数体时，读取对应 binding 当前引用的对象。在 CPython 的可观察表示中，常用 closure cells 表达这种联系；理解行为无需推断内存地址或具体存储布局。

### 4.4 shared cells / shared bindings

```python
def make_state(initial):
    value = initial

    def read():
        return value

    def replace(new_value):
        nonlocal value
        value = new_value

    return read, replace

read, replace = make_state("old")
replace("new")
print(read())
```

输出为 `new`。`read` 和 `replace` 来自同一次 factory call，访问同一 `value` binding；`replace` 改变该 binding 后，`read` 看到新对象。

```mermaid
flowchart TD
    R["read binding"] --> F1["函数对象 F_read"]
    W["replace binding"] --> F2["函数对象 F_replace"]
    F1 -->|closure 环境| B["本次 factory 的 value binding"]
    F2 -->|closure 环境| B
    B --> O["当前对象：new"]
```

图中只有一个 `value` binding。两函数不是各自持有互不相关的“old 快照”。

### 4.5 different factory calls

每次调用 `make_state` 都建立该次调用的局部绑定。不同调用的 `value` binding 不同；重绑定其中一个，不会自动重绑定另一个。

```python
read_a, set_a = make_state("A")
read_b, set_b = make_state("B")
set_a("A2")
print(read_a(), read_b())
```

输出为 `A2 B`。区别来自不同 factory invocation，不来自内部函数使用了不同名字。

### 4.6 binding isolation vs object isolation

```python
shared = []
read_a, set_a = make_state(shared)
read_b, set_b = make_state(shared)
shared.append("x")
print(read_a(), read_b())
set_a(["private"])
shared.append("y")
print(read_a(), read_b())
```

输出：

```text
['x'] ['x']
['private'] ['x', 'y']
```

两个独立 binding 起初都引用同一列表。`append` 改列表；`set_a` 改 A 的 binding。是否对象隔离，取决于对象的创建与引用关系，不取决于 factory 调用次数本身。

```mermaid
flowchart TD
    A["factory A: value binding"] --> L1["列表 L1"]
    B["factory B: value binding"] --> L1
    S["shared binding"] --> L1
    A2["A 重绑定后的 value binding"] --> L2["新列表 L2"]
```

最后一条代表 A 的后续状态；A 的旧连线在重绑定后不再有效，B 与 `shared` 的连线继续有效。

### 4.7 mutation vs rebinding

| 操作 | 改动对象还是绑定 | 嵌套函数里是否需要 `nonlocal items` |
| --- | --- | --- |
| `items.append(x)` | 修改所引用列表 | 单为这次修改不需要 |
| `items[0] = x` | 修改列表槽 | 单为这次修改不需要 |
| `items[:] = values` | 修改原列表内容 | 单为这次修改不需要 |
| `items = values` | 重绑定名字 | 要重绑外层名字则需要 |
| `items += values` | 增强赋值包含对名字的赋值；列表通常还原地修改 | 要操作外层 binding 则需要 |

不能因为列表的 `+=` 往往原地修改，就忽略它在作用域判定上也是赋值。内部函数若无 `nonlocal`，编译器通常将 `items` 判为本地名；读取尚未绑定的该本地名会产生 `UnboundLocalError`。

### 4.8 `nonlocal`

`nonlocal` 指定使用最近适用的外层函数作用域绑定，而不是创建新局部名。它不是“修改任何外部对象的许可证”，也不负责复制对象。

外层必须存在可解析的相应 binding；找不到时是作用域分析阶段的 `SyntaxError`。普通读取外层变量不需要 `nonlocal`；对其所指可变对象的修改也不因此需要它。

闭包适合少量相关状态。状态字段、生命周期、重置规则和操作越来越多时，可以让状态归属更显式；这不改变 Python 的名字与对象模型，见第 12.8 节。

## 5. Loop Late Binding

### 5.1 原始问题

```python
def build_bad():
    callbacks = []
    for index in range(3):
        callbacks.append(lambda text: f"{index}:{text}")
    return callbacks

callbacks = build_bad()
print([callback("x") for callback in callbacks])
```

输出：

```text
['2:x', '2:x', '2:x']
```

时间线：

| 阶段 | `index` binding | 内部函数体是否已经读取它 |
| --- | --- | --- |
| 第一轮 | 指向表示 0 的对象 | 否，只创建并保存函数 |
| 第二轮 | 同一 binding 改为指向表示 1 的对象 | 否 |
| 第三轮 | 同一 binding 改为指向表示 2 的对象 | 否 |
| 循环后依次调用 | 三个函数访问同一个 binding | 是，均读到 2 |

Python 的普通 `for` 每轮赋值，不为每轮建立新的函数局部作用域。若在每轮马上调用，可能当时依次看到 0、1、2；这只改变调用时机，不能证明捕获了三个快照。

模块顶层循环里的类似写法可能读取模块全局名字，未必形成 closure cell；但“稍后读取已变化的绑定”这一问题仍可出现。

### 5.2 为什么不是 lambda bug

```python
def build_bad_with_def():
    callbacks = []
    for index in range(3):
        def callback(text):
            return f"{index}:{text}"
        callbacks.append(callback)
    return callbacks
```

循环后调用同样得到三个 `2:x`。问题由共享绑定和读取时间共同造成，不由 lambda 的语法形式造成。

### 5.3 default-argument fix

```python
def build_defaults():
    callbacks = []
    for index in range(3):
        def callback(text, index=index):
            return f"{index}:{text}"
        callbacks.append(callback)
    return callbacks
```

右侧 `index` 在每次执行 `def` 时求值，取得当轮对象引用，保存到该函数的默认值中。左侧 `index` 是内部函数形参名。以后调用未传第二参数时，本次调用的局部形参 binding 指向保存的默认对象。

两个 `index` 的拼写相同，角色不同；默认值在调用前已保存，形参绑定则在每次调用时建立。这里函数体读取内部局部参数，不再通过外层 `index` 做动态查找。

### 5.4 per-iteration factory fix

```python
def make_callback(index):
    def callback(text):
        return f"{index}:{text}"
    return callback

def build_factories():
    callbacks = []
    for index in range(3):
        callbacks.append(make_callback(index))
    return callbacks
```

每轮调用一次工厂，生成该次调用自己的 `index` binding。返回函数仍然在调用时读取 enclosing binding；之所以结果分开，是环境分开了，不是工厂把闭包变成了“按值复制”。

### 5.5 两种方案的对象图

为避免混合“引用边”和“调用边”，以下用引用表描述对象关系。

| 方案 | 保存期间的引用关系 | callback 调用时 |
| --- | --- | --- |
| 原问题 | F0、F1、F2 的环境都关联同一个外层 B；`B → 2` | 各函数读同一个 B |
| 默认值 | `F0.__defaults__[0] → 0`；`F1.__defaults__[0] → 1`；`F2.__defaults__[0] → 2` | 未覆盖参数时，各自局部 `index binding → 对应默认对象` |
| 工厂 | F0 环境关联 B0，F1 关联 B1，F2 关联 B2；各 B 指向对应对象 | 各函数读不同的 enclosing binding |

表中的 0、1、2 表示数值，不依赖这些整数在实现中是否复用对象。解释依据是引用路径与绑定是否共享。

### 5.6 两种方案的 callable contract 差异

| 比较项 | 默认值方案 | 工厂方案 |
| --- | --- | --- |
| 典型签名 | `(text, index=0)` | `(text)` |
| `callback("x")` | 使用保存的默认对象 | 使用工厂环境的 binding |
| `callback("x", 99)` | 参数合法，覆盖默认值 | 参数过多，函数体未进入 |
| `callback("x", index=99)` | 可覆盖默认值 | 不接受该关键字 |
| 隐藏配置 | 配置暴露为可选形参 | 配置不在 callback 参数表中 |
| 跨调用状态 | 可变默认对象可能共享 | 外层可变对象也可能共享 |

若消费者始终只传一个字符串，两种方案都可以满足该调用形状；有额外可选参数不自动违反 `Callable[[str], str]` 的预期用法。若业务要求调用者不能通过参数覆盖配置，工厂方案更贴切。

把捕获参数设成仅限关键字，只能禁止第二个位置参数，仍可能通过关键字覆盖；这不是隐藏配置的同义词。

### 5.7 mutable object 边界

```python
config = {"prefix": "A:"}
callback = lambda text, config=config: config["prefix"] + text
config["prefix"] = "B:"
config = {"prefix": "C:"}
print(callback("x"))
```

输出为 `B:x`。

1. 创建函数时，默认值 slot 保存原字典 L 的引用。
2. 将 L 的 `prefix` 修改为 `B:`，默认值引用的还是 L。
3. 外部 `config` 重绑到另一字典，不改默认值 slot。
4. 调用时读取 L，得到 `B:`。

工厂若接收同一个字典，也不能自动实现对象隔离。需要隔离的是配置内容时，必须明确创建独立对象或采取适当复制策略；浅复制也不保证嵌套对象独立。本章只保留这一边界，不扩展复制协议专题。

## 6. Functional Tools in Modern Python

本节限于“把 callable 放到遍历操作里，以及由谁在何时调用”的工程定位。它不展开 C20 的生成器和推导式专门课程。

### 6.1 explicit `for`

`for` 适合多步控制流：校验、分支、记录原因、更新多项统计、提前退出、分别处理异常。显式循环并不妨碍使用高阶函数。

```python
cleaned = []
for text in [" A ", " ", " B "]:
    value = text.strip()
    if value:
        cleaned.append(value)
print(cleaned)
```

输出为 `['A', 'B']`。这里每个文本只规范化一次，空值判断发生在规范化之后。

### 6.2 comprehension

列表推导式适合直接构造结果列表的简单映射／筛选。求值该列表推导式时就进行遍历；它不因内部调用函数而自动延迟执行。

```python
normalized = [text.strip() for text in [" A ", " ", " B "]]
nonempty = [text for text in normalized if text]
```

这是两次遍历和一个中间列表。是否合并取决于清晰度与实际需求；不为少写一行而制造重复调用或隐蔽副作用。

### 6.3 `map`

Python 3 的 `map` 返回迭代器；消费时取得输入并调用转换函数。构造表达式本身仍先求值函数与 iterable 实参，取得迭代器也可能触发用户代码；不能把“惰性”理解为创建阶段绝无动作或异常。

多 iterable 的 `map` 逐组取值并把这一组作为多个实参传入同一个函数。默认到最短输入结束；不是把每组自动合成一个 tuple 后只传一个参数。

### 6.4 `filter`

`filter(predicate, iterable)` 消费时调用 predicate，并按结果的真值保留原输入元素。predicate 的返回值用于筛选，**不会替换元素**。

`filter(None, iterable)` 按元素自身真值筛选，可能同时丢弃 `0`、`False`、空容器等；不能用来表达“只删掉 None”，除非业务合同确实允许丢弃所有假值。

### 6.5 `reduce`

`functools.reduce` 按顺序把当前累计结果与下一元素交给二元函数。它在本次调用期间消费输入，不是返回一个等待消费的结果迭代器。

对数据 `[2, 3, 4]`、初值 0 和加法，状态依次为 `0 → 2 → 5 → 9`。有初值时，空输入返回该初值；无初值时空输入抛出 `TypeError`，单元素输入直接返回该元素而不必调用归约函数。归约顺序有意义，不假定操作可交换或可结合。

求和、最大值等已有清晰专用函数时优先考虑它们。多字段累计且需要分支时，显式循环通常更容易复核。这里不作性能排名。

### 6.6 evaluation timing

```python
events = []

def normalize(text):
    events.append(text)
    return text.strip()

pending = map(normalize, [" A ", " B "])
print(events)
print(next(pending))
print(events)
print(list(pending))
print(list(pending))
```

输出：

```text
[]
A
[' A ']
['B']
[]
```

`next` 已消费第一个元素，后来的 `list` 只得到余下部分。再次消费耗尽的同一迭代器不会重跑函数；要重复处理，需要重新建立遍历过程，并确认原始输入本身是否可重复遍历。

若第三个转换抛错，前两个转换已经执行；如果使用 `result = list(pending)`，整个右侧未成功结束，`result` 不会被这条赋值更新。先前 callback 的副作用仍然可能保留。

### 6.7 工程选择

| 需求 | 常见选择 | 需要接受的代价 |
| --- | --- | --- |
| 简单构造结果列表 | 列表推导式 | 立即执行并保存所有结果 |
| 已有命名函数，按需逐项转换 | `map` | 调用与异常可能推迟到消费位置 |
| 按已有 predicate 保留原元素 | `filter` | predicate 返回值必须按真值解释 |
| 多步处理、可解释错误报告 | `for` | 代码较长，但阶段清楚 |
| 清楚的二元累计 | `reduce` | 初值、累计类型、顺序需容易理解 |

同一数学结果不保证同一执行轨迹；副作用、异常位置、消费数量和中间存储可能不同。

### 6.8 Python 3.14 相关版本点

Python 3.14 新增 `map(..., strict=True)`，多个输入长度不一致时在消费过程中报 `ValueError`；此前已处理的组不会回滚。它不是构造时扫描完全部输入的长度检查。[V4]

Python 3.14 允许 `reduce(..., initial=0)` 以关键字传初值；为兼容更早的 Python 3，可使用第三个位置参数。[V5]

这两点是本次官方版本核验补充；原会话对它们的讲解深度未取得。Python 2 时代 `map`／`filter` 的列表结果和 `reduce` 的内置位置不能套回 Python 3.14.5。第五版教材同时讨论多个 Python 年代，阅读时要确认段落所属版本。

## 7. Recursion Foundations

### 7.1 recursive call 是普通函数调用

递归发生在函数执行过程中又调用自身，或经由其他函数形成调用环。每次调用仍遵循普通实参求值、参数绑定、函数体执行和返回规则；不会获得一套特别的变量共享规则。

例如计算非负整数 n 的阶乘：

```python
def factorial(n):
    if type(n) is not int:
        raise TypeError("n must be an int, excluding bool")
    if n < 0:
        raise ValueError("n must be nonnegative")
    if n == 0:
        return 1
    child_result = factorial(n - 1)
    return n * child_result

print(factorial(3))
```

输出为 `6`。此示例明确排除 bool 和 int 子类，是为了使实验输入合同简单；这是 API 的主动选择，不是所有数值函数都必须如此。

### 7.2 base case

base case 是无需继续递归就能给出结果的情形。本例 `n == 0` 返回乘法单位元 1。写了 base case 不代表一定能到达它。

### 7.3 recursive step

递归步把问题缩小并组合结果：求 `factorial(n - 1)`，再乘当前层自己的 n。要分别解释“向下调用”和“拿到子结果后继续做什么”。

### 7.4 progress measure

在输入为非负整数的合同下，n 是进展量：每次非基例调用使它减 1，且不可能无限下降而仍保持在非负整数范围内。因此有限步后到达 0。

“参数看起来变小”不够。例如允许负数时，从 -1 不断减 1 不会达到 0；允许 0.5 时，精确等于 0 的基例也不能按该路径到达。进展量必须建立在正确输入域与每一步变换之上。

### 7.5 per-call local bindings

调用 `factorial(3)` 时，逻辑上存在这些尚未全部返回的调用状态：

| 调用层 | 自己的 `n` binding | 当前等待 |
| --- | --- | --- |
| F3 | `n → 3` | 等待 `factorial(2)` 的结果 |
| F2 | `n → 2` | 等待 `factorial(1)` 的结果 |
| F1 | `n → 1` | 等待 `factorial(0)` 的结果 |
| F0 | `n → 0` | 直接返回 1 |

F2 的 n 不会覆盖 F3 的 n。各层局部绑定独立；若参数是同一个列表，各层局部名字却仍可能指向该共享列表，第 8 节专门处理。

### 7.6 expansion and unwinding

| 回退顺序 | 接收到的子结果 | 当前层完成的工作 | 返回给上一层 |
| --- | --- | --- | --- |
| F0 | 无 | 基例 | 1 |
| F1 | 1 | 自己的 `n=1`，计算 `1 * 1` | 1 |
| F2 | 1 | 自己的 `n=2`，计算 `2 * 1` | 2 |
| F3 | 2 | 自己的 `n=3`，计算 `3 * 2` | 6 |

子调用返回后，父调用从调用点后继续。`return` 只结束当前这一次调用，不会直接跳出所有祖先调用。

### 7.7 missing `return`

```python
def broken(n):
    if n == 0:
        return "done"
    broken(n - 1)

print(broken(2))
```

输出为 `None`。最内层确实返回 `"done"`，但上一层没有传出它，执行到函数末尾隐式返回 `None`。再上一层同样没有返回子结果。

若应直接传递子结果，写 `return broken(n - 1)`；若还要组合本层结果，则先取得子结果，再显式返回组合值。递归本身不会替你补 `return`。

### 7.8 输入合同与终止证明

完整推理要检查：

1. 输入属于哪一域，错误输入在哪一层拒绝。
2. 基例是什么，基例返回值是否满足输出合同。
3. 递归实参仍在允许的域内。
4. 存在严格推进、不能无限推进的量。
5. 每层正确接收、组合并返回子结果。
6. 所需深度和内存是否在当前执行环境允许范围内。

终止证明是“在抽象运算资源足够时有限步结束”；它不保证实际解释器不会先遇到 `RecursionError` 或其他资源限制。

## 8. Structural Recursion

### 8.1 nested structures

数据本身按相同规则嵌套时，可按结构递归。例如本节约定：节点要么是字符串叶子，要么是由同类节点组成的 list／tuple；结构有限、无环，遍历期间不修改结构。

### 8.2 leaf / composite node

```python
def collect_strings(node):
    if isinstance(node, str):
        return [node]
    if not isinstance(node, (list, tuple)):
        raise TypeError("expected str, list, or tuple")

    result = []
    for child in node:
        result.extend(collect_strings(child))
    return result

print(collect_strings(["start", ("save", ["quit"])]))
```

输出为 `['start', 'save', 'quit']`。先判断字符串叶子很关键：字符串虽然可迭代，但不是本合同下需要继续展开的 composite node。

### 8.3 structural progress

这里不是“整数减 1”，而是访问严格子结构。对有限无环结构，沿任何一条子节点路径都不能无限前进，可以用剩余高度作为终止推理的一部分。

不能只说“每次取一个元素，所以会结束”。若元素再次引用当前容器，沿这条路径并没有向更小的无环子结构前进。

### 8.4 per-call result

上例每遇到一个复合节点都会创建该调用自己的 `result` 列表。子调用返回列表后，父层 `extend` 把其中元素引用放入自己的列表。

`extend` 不会把整个子列表作为一个元素加入，也不等于深复制所有叶子对象。与之相对，`append(child_result)` 会保留一层列表嵌套，输出形状不同。

### 8.5 shared accumulator

另一种设计只创建一个结果列表，递归 helper 共享它：

```python
def collect_strings_shared(node):
    result = []

    def visit(current):
        if isinstance(current, str):
            result.append(current)
            return
        if not isinstance(current, (list, tuple)):
            raise TypeError("expected str, list, or tuple")
        for child in current:
            visit(child)

    visit(node)
    return result
```

每次 `visit` 的 `current` binding 独立，但所有调用关联同一个外层 `result` binding。这里只修改列表，不重绑 `result`，所以不需要 `nonlocal`。

也可显式传入 `result` 参数；那时各层有不同的局部参数 binding，但这些 binding 指向同一个列表。**共享 enclosing binding** 与 **多个局部 binding 引用同一对象** 是两种不同路径，可以产生同样的累积效果。

顶层每次调用创建新 `result`，避免跨顶层调用意外共享。不要用 `def collect(node, result=[])` 把累加器放进持久默认对象，除非这种共享正是公开合同。

### 8.6 circular references / object graphs

```python
cyclic = []
cyclic.append(cyclic)
```

这里只有一个列表，却有一条回到自己的引用边。上述两个未检测环的递归函数无法完成正常遍历，通常最终受递归深度限制而抛错。

共享子结构不等于环：

```python
branch = ["shared"]
root = [branch, branch]
```

若合同是“按出现路径收集叶子”，应得到两次 `"shared"`。全局 visited 去重会改变这个合同。若只需拒绝环，应检测**当前递归路径中是否再次出现同一容器对象**；离开分支时移除它。第 16.6 节给出完整、无需内存地址的 `is` 路径检测示例。

结构合同还应说明失败时的部分状态：外部传入的累加器可能已经包含成功前缀；异常不会自动撤销这些修改。

## 9. Recursion vs Iteration

### 9.1 state ownership

递归把每层参数、临时结果和“返回后继续哪里”的状态分散在调用状态中。迭代把相同的信息显式放进循环变量或待处理容器中。

从递归改成循环，关键是迁移状态表示；不是简单把函数名换成 `while`。

### 9.2 implicit call stack vs explicit stack

```python
def collect_strings_iterative(root):
    result = []
    stack = [root]
    while stack:
        current = stack.pop()
        if isinstance(current, str):
            result.append(current)
        elif isinstance(current, (list, tuple)):
            stack.extend(reversed(current))
        else:
            raise TypeError("expected str, list, or tuple")
    return result
```

后进先出的 stack 要倒序压入子节点，才能保持从左到右的叶子输出顺序。迭代实现仍需要输入无环等合同；没有环检测时，只是从递归不终止换成循环不终止。

### 9.3 linear problem vs recursive structure

阶乘、线性累计通常容易写成常量数量状态变量的循环。树状嵌套数据常与递归描述自然对应。结构极深、深度不可控或需要显式暂停／恢复遍历时，显式栈可使状态和资源边界更可控。

这不是绝对排名：简单递归可能更便于证明；复杂迭代可能需要更多维护代码。先看数据形状、状态需求、最大深度和可读性。

### 9.4 recursion depth

CPython 有递归深度保护；精确能再调用多少层取决于当前调用深度、执行环境及实现。不要把某个机器上观察到的次数写成语言常量。

提高限制不能修复缺少进展量、环或指数级重复计算，也不等于资源无限。本文不通过不断提高限制来“验证”递归正确。

### 9.5 tail recursion

```python
def factorial_tail(n, accumulator=1):
    if n == 0:
        return accumulator
    return factorial_tail(n - 1, accumulator * n)
```

此例假定 n 满足非负整数合同。递归调用处于返回位置；本层在拿到子结果后无需额外乘法，因而是尾递归形式。调用前计算新参数仍需要执行。

### 9.6 Python-level TCO boundary

Python 不提供可依赖的通用 Python 函数尾调用消除保证。CPython 3.14.5 不会仅因写成上面的尾递归形式，就把任意深度调用变成常量调用栈。需要这一资源性质时，应明确写循环或合适的显式状态机，而不是期待隐藏优化。[V1]

这里的“栈”指 Python 调用状态这一解释层次；不要未经核验就把每一层 Python 调用与某种 C 栈布局逐一等同。

### 9.7 Python 3.14 tail-call interpreter distinction

Python 3.14 的 tail-call interpreter 是 CPython 内部解释循环的一种实现选择，在 C 层操作码处理函数之间使用尾调用。它不改变 Python 函数的语言可见调用语义，不提供 Python-level TCO。[V1]

因此 `tail-call interpreter`、`tail-recursive Python function`、`Python 函数尾调用消除` 必须分开。本文不展开构建选项或解释器性能测试。

## 10. Function Annotations in Python 3.14.5

本节明确假定普通 Python 函数，且除 10.9 的对照外，模块中**没有** `from __future__ import annotations`。注解的语法合法性仍在编译时检查；延迟求值不等于推迟所有错误。

### 10.1 parameter / return annotations

```python
def normalize(text: str) -> str:
    return text.strip()
```

冒号后的表达式关联参数 `text`；箭头后的表达式关联返回值。函数注解字典用参数名作键，并用 `'return'` 表示返回注解。它不会收集函数体中所有局部变量作为函数参数注解。[V3]

### 10.2 annotations are metadata

注解提供额外信息，常用于表达类型意图，也可供外部工具读取。普通 Python 执行函数时，参数仍按实际传入对象绑定，返回值仍由函数体决定。

```python
def echo(value: int) -> int:
    return value

print(echo("text"))
```

输出为 `text`。注解写 int，不会把字符串自动转换成 int。

### 10.3 no automatic runtime enforcement

若 `normalize(123)` 抛出异常，原因是其函数体尝试在整数上执行 `.strip()`，不是解释器在入参处自动执行了 `str` 类型检查。第三方验证框架或程序自己可以读取注解实施检查，但那是额外行为。

同理，注解为返回 str 的函数仍可能返回 None。需要运行时强制输出合同时，必须真正写检查，见第 12 节。

### 10.4 deferred evaluation

Python 3.14 默认把函数等对象的注解表达式延迟到需要时求值，而不是在执行 `def` 时立即取得所有注解值。[V1][V2]

这影响**表达式什么时候执行、看到哪个绑定、在哪个阶段报错**。它不把整个函数调用延迟，也不让缺失名称永远合法。

### 10.5 default-time vs call-time vs annotation-time

```python
events = []

def mark(label, value):
    events.append(label)
    return value

Tag = str

def sample(value: mark("annotation", Tag) = mark("default", "ok")) -> Tag:
    events.append("body")
    return value

print(events)
Tag = int
print(sample())
print(events)
print(sample.__annotations__)
print(events)
Tag = bytes
print(sample.__annotations__)
print(events)
```

在 CPython 3.14.5 中实测输出：

```text
['default']
ok
['default', 'body']
{'value': <class 'int'>, 'return': <class 'int'>}
['default', 'body', 'annotation']
{'value': <class 'int'>, 'return': <class 'int'>}
['default', 'body', 'annotation']
```

| 时间点 | 求值或绑定 | 此时看到的状态 |
| --- | --- | --- |
| 执行 `def` | 执行默认值表达式，保存其返回对象引用 | events 只有 default；注解表达式未运行 |
| `Tag = int` | 重绑模块名字 Tag | 不改变已保存默认字符串 |
| 调用 `sample()` | 默认对象绑定到本次局部 value，执行函数体 | 返回 ok，events 添加 body |
| 首次读取 `__annotations__` | 求值注解表达式 | 此时 Tag 指向 int，events 添加 annotation |
| `Tag = bytes` 后再读 | 读取已成功求值并缓存的注解字典 | 本例仍是 int，不重复添加 annotation |

这是具体代码的时间线，不是“注解总在第一次函数调用后求值”的固定次序：如果在调用之前先读取注解，注解求值就先发生；若从不读取，也可能一直不发生。

### 10.6 `__annotations__`

对本节普通、未经外部改写的函数，成功求值后会保存注解字典供后续访问使用。[V3] 该字典不是不可变的永恒事实；程序可以修改相关元数据。不能将“读取通常有缓存”推广为所有自定义对象和所有格式接口永不执行代码。

首次求值失败时，不应推断完整结果已经缓存；在失败点之前发生的表达式副作用也不会自动撤销。重试可能再次执行相关表达式。

特别注意：IDE、文档工具或签名内省可能比预想更早触发注解求值。测试定义期／访问期差异时，应使用独立脚本和可见事件记录，避免把外部自动内省当成语言固定顺序。

### 10.7 forward references

```python
def identity(value: Later) -> Later:
    return value

print(identity("works"))
try:
    print(identity.__annotations__)
except NameError:
    print("annotation lookup failed")

class Later:
    pass

print(identity.__annotations__["value"] is Later)
```

输出：

```text
works
annotation lookup failed
True
```

动作分解：定义已成功；第一次普通调用也成功；随后读取注解时查找不到 Later，发生 `NameError`；异常处理后定义 Later；重新读取成功。前向引用解决的是定义顺序的便利性，不保证在任意更早时刻都能解析到尚不存在的对象。

### 10.8 `annotationlib`：最小边界，原学习深度未确认

Python 3.14 提供 `annotationlib` 处理注解内省。这里只记录三种格式的用途，不展开自定义注解求值器和完整 typing 工程。[V2]

| 格式 | 目标 | 不应推出的结论 |
| --- | --- | --- |
| `Format.VALUE` | 取得求值后的对象 | 缺失名字仍可报错；可能执行注解表达式 |
| `Format.FORWARDREF` | 对尚不能解析的名字保留前向引用表示 | 不代表所有其他错误或副作用都会消失 |
| `Format.STRING` | 取得字符串形式，适合展示／部分结构内省 | 不代表已验证类型，也不是普适的无副作用沙箱 |

这些格式是“怎样观察注解”，不是三种运行时入参检查。`get_annotations()` 返回新字典，也不等于它每次都把同一函数的所有注解表达式重跑一遍；缓存与所选格式都会影响路径。

### 10.9 `from __future__ import annotations` 边界

在 Python 3.14.5 中，显式 future import 继续采用把注解保存为字符串的行为。这与默认的延迟取得真实对象并不相同。[V2]

下面必须作为**独立文件**运行，future import 位于文件开头：

```python
from __future__ import annotations

def echo(value: int) -> str:
    return str(value)

print(echo.__annotations__)
```

输出为 `{'value': 'int', 'return': 'str'}`。它也不实施运行时类型检查。只因为教材较旧或为了“支持前向引用”，就机械地加上该 future import，会改变实验的注解观察结果；必须先确认想研究哪一种模型。

## 11. Callable and Evidence Strength

### 11.1 `collections.abc.Callable`

`collections.abc.Callable` 是标准库中的可调用对象抽象接口；在现代 Python 中也可用它表达 callable 类型注解。本文用此入口，不展开完整类型系统。

未参数化的 `isinstance(obj, Callable)` 属于可调用接口层面的检查；它不会证明某个具体调用成功，更不能检查业务意义。需要直接判断可调用能力时，通常用 `callable(obj)` 更直观。

### 11.2 `Callable[[str], str]`

```python
from collections.abc import Callable

def apply_rule(rule: Callable[[str], str], text: str) -> str:
    return rule(text)
```

该注解表达“预计可以给 rule 传入一个 str，并取得 str”。它不完整表达参数名、所有关键字规则、异常、副作用、执行次数或业务语义，也不自动验证 rule。

它不必意味着被传函数的参数表恰好只有一个参数：接受一个必要参数和额外可选参数的函数，也可能兼容这里的调用方式。反过来，一个只接受关键字参数 text 的函数，不能仅凭“有一个 str 参数”就认为支持 `rule(text)` 的位置调用。

不能用 `isinstance(rule, Callable[[str], str])` 执行这种泛型合同验证；参数化泛型不承担这种运行时逐项类型匹配。

### 11.3 `Callable[..., T]`

省略号表示不在该注解中明确参数列表，仍表达返回 T 的类型意图。它不保证真实对象接受任意参数组合，也不提供对 callback 额外参数的合法性证明。

这里的 T 只是说明中的返回类型记号；本章不展开 TypeVar 等完整 typing 内容。

### 11.4 `callable()`

`callable(obj)` 为 True，表示对象看起来支持调用；实际调用仍可能因参数形状、函数体异常或状态而失败。False 则表示当前对象不支持这种普通调用能力。

```python
def needs_two(left, right):
    return left + right

print(callable(needs_two))
try:
    needs_two("x")
except TypeError:
    print("wrong call shape")
```

输出为 True 和 `wrong call shape`。由于参数绑定失败，`needs_two` 的函数体未进入。

### 11.5 `inspect.signature()`

`inspect.signature(obj)` 尝试取得签名元数据。它不是“所有 callable 都必须支持”的能力；有些对象没有可用的签名。签名也可能受到自定义元数据影响，不能当作对任意对象的绝对执行证明。[V6]

Python 3.14 的默认签名内省可能取得 VALUE 形式的注解，从而触发延迟注解求值。`eval_str=False` 只涉及对字符串注解再求值的相关控制，不能被当成“禁止一切延迟注解求值”的开关。

只需观察调用形状时，可以考虑：

```python
import inspect
from annotationlib import Format

def rule(text: str) -> str:
    return text.strip()

signature = inspect.signature(rule, annotation_format=Format.STRING)
```

这样选择注解展示形式不等于执行 rule，也不是对任意来源自定义对象的无副作用保证。没有必要为了注册 callback 而强制解析所有未知类型名称。

### 11.6 `Signature.bind()`

`signature.bind(*args, **kwargs)` 根据该签名检查参数形状，返回 `BoundArguments`；失败通常是 `TypeError`。它本身不运行被检查的函数体，也不按注解检查参数对象类型。[V6]

```python
import inspect

def double(value: int) -> int:
    return value * 2

signature = inspect.signature(double)
bound = signature.bind("ha")
print(bound.arguments)
print(double("ha"))
```

输出为 `{'value': 'ha'}` 和 `haha`。绑定成功说明这一个实参可对应 value；没有证明它是 int，也没有改变它。

`bind()` 依赖默认值成功时，未显式提供的参数通常不出现在 `bound.arguments` 中；`apply_defaults()` 可补入默认项。这仍不是执行函数。`bind_partial()` 允许缺少必要参数，不能替代完整调用的形状检查。

### 11.7 actual invocation

真实调用可以观察本次输入、状态与环境下的结果，或确切失败点。其证据比“没运行过的类型意图”更直接，但覆盖范围有限：一次返回 str 不证明所有输入都返回 str。

真实试调用还可能改变计数器、消费迭代器、写日志或触发 I/O。因此“注册前随便调用一次看看”是 API 行为选择，不能伪装成纯静态检查。

### 11.8 business contract

假设 rule 的业务任务是清理两端空白；它接受一个 str、返回一个 str，却总返回 `"OK"`。调用形状和返回类型都可能合格，业务仍不正确。

游戏本地化场景还可能要求保留占位符、不得修改输入资源、失败时保留来源定位。`Callable[[str], str]`、签名和绑定检查均不足以表达这些要求。

### 11.9 证据强度阶梯：实为多个维度

| 证据 | 可以支持什么 | 不能支持什么 |
| --- | --- | --- |
| 注解／文档 | 作者表达的输入输出意图 | 运行时一定遵守 |
| `callable(obj)` | 当前对象具有可调用能力线索 | 具体实参可绑定、函数体成功 |
| `inspect.signature(obj)` | 可取得的参数结构与元数据 | 元数据永远等同真实行为 |
| `signature.bind(...)` | 该参数组合符合取得的签名 | 参数类型、输出值、业务正确性 |
| 一次真实调用 | 该输入和当前状态下的执行事实 | 所有输入、未来状态、全部副作用合同 |
| 有针对性的案例与不变量检查 | 已覆盖范围的业务证据 | 未测试的所有情况自动正确 |

称“阶梯”只是提醒不要把弱证据夸大。类型意图、调用形状、运行结果和业务语义不是同一个标尺；取得更多证据也仍要问“它回答的是哪个问题”。

## 12. Small Advanced Function API Design

以下是本次为复盘重建的“小型本地化文本规则接口”，不是原会话源码。它把名字绑定、闭包、签名证据和异常责任放到同一场景中。完整可运行代码见第 16.10 节。

### 12.1 rule

本例规则合同：`rule(text)` 接受一个 str，成功时返回 str。框架检查真实返回对象；不会仅因注解写 str 就放行。

规则可能内部失败。业务文本不满足某项规则，与规则自身程序错误是两种情况；真实项目应在合同中规定二者的表示。本示例采用“转换或抛错”，不混入另一个问题记录协议。

### 12.2 dispatch

注册接口保存 `name → rule`，拒绝重复名字，避免静默覆盖。注册时检查 callable 和本 API 将使用的调用形状，不试执行规则体。

执行时只有查表的 `KeyError` 转为“未知规则”的 `ValueError`。规则体或观察者内部的 `KeyError` 按原异常传播；不能吞掉其来源。

### 12.3 pipeline

pipeline 按给定名字顺序执行，每步把已验证的字符串结果交给下一步。空 pipeline 返回原文本。示例在开始执行前复制名字序列为 tuple，以固定这次执行的名字顺序；它不复制函数对象或 closure state。

示例采用逐步查表。因此第二个名字未知时，第一步可能已经执行并通知观察者；这是明确的非事务行为。若要求所有名字预检，应在执行前另做全部解析，并说明失败／状态变化语义；本章不把它扩展成事务框架。

### 12.4 observer / callback

观察者收到 `(name, before, after)`，在 rule 成功并通过输出检查后执行一次。其返回值忽略，它不参与构造下一步结果。

示例最多注册一个 observer。它不需要“返回成功”；成功返回 None 只是常见约定。观察者抛错时按本接口的 fail-fast 策略传播，后续 pipeline 步骤不执行。

### 12.5 exception boundaries

| 失败阶段 | 已发生 | 未发生 | 处理策略 |
| --- | --- | --- | --- |
| 非 callable／签名形状检查失败 | 已求值注册实参，可能已做内省 | 未保存规则，未执行规则体 | 拒绝注册 |
| 名字不存在 | 已验证调用输入、尝试查表 | 未调用规则、未通知 observer | 转为未知规则错误 |
| rule 内部抛错 | 已完成查表、进入规则，可能已有规则副作用 | 未取得正常结果、未通知 observer | 原异常传播 |
| rule 返回非 str | 规则体已执行完成 | 未通知 observer、未继续下一步 | 框架抛 `TypeError` |
| observer 抛错 | 规则结果已算出且验证通过；观察者可能已有副作用 | 当前接口未正常返回，后续步骤未执行 | 原异常传播 |

“调用没有正常返回”不意味着“里面什么都没发生”。异常处理、回滚和原子性必须分别设计。

### 12.6 side effects

本例不承诺回滚。若计数 rule 先累加再失败，计数会保留；observer 先 append 日志再抛错，已追加项也会保留。不能仅因 callback 名字叫 observer 就假定它无副作用。

本例传给 observer 的文本是不可变字符串，减少观察者意外改写中间数据的可能。若以后改成传字典／列表，是否共享或复制必须重新写入合同。

### 12.7 closure state

`make_prefix_rule(prefix)` 可以返回 `rule` 与 `read_count`，在同一次工厂调用中共享计数 binding。注册同一个 rule 到两个名字，这两个入口仍使用同一个函数对象与同一份计数；重新调用工厂才会得到独立计数 binding。

接口工厂自身也可以闭包持有规则字典。每次创建接口，各有一份字典；这与各条 rule 自身是否共享配置对象是不同层次。

### 12.8 explicit object state

| 状态方案 | 适合 | 需要注意 |
| --- | --- | --- |
| 闭包内部 binding | 状态少、行为集中、希望只暴露有限函数入口 | 状态关系不在参数表中；共享关系要有说明 |
| 显式传入 state 字典等对象 | 希望调用方控制状态生命周期、便于检查或重置 | 调用方可以修改它；共享对象责任更公开 |
| 显式对象及方法 | 状态／操作较多，需要清晰命名与生命周期接口 | 设计与维护成本提高；本章不展开完整 OOP |

closure state 和 object state 不是“函数式正确、对象式错误”的对立。它们都由绑定和对象引用实现；真正要问的是谁创建、谁持有、谁允许改、谁负责重置。

### 12.9 responsibility map

| 组件 | 负责 | 不自动负责 |
| --- | --- | --- |
| 调用方 | 合法文本、规则名、所需业务顺序 | 不能假定失败无副作用 |
| register | 名字策略、可调用性和约定形状、保存引用 | 所有输入的业务正确性 |
| dispatch／run | 查表边界、真实输出检查、通知顺序 | 规则内部逻辑正确与自动回滚 |
| pipeline | 结果衔接、顺序和停止策略 | 自动修复不兼容的中间结果 |
| rule | 自己的转换、异常和所持状态 | 框架查表策略 |
| observer | 自己的观察副作用和失败行为 | 修改转换结果，除非合同另外明确 |
| 工厂 | 配置与环境的创建方式 | 自动复制传入的全部对象 |

## 13. High-Risk Misconceptions

下表是按本章范围整理的纠偏模型。S1 能确认部分边界曾在测验批改摘要中被判定通过，但无法证明每个错误说法都曾由用户提出；因此不把它们记成个人错题记录。

| 错误模型 | 为什么错 | 正确模型 |
| --- | --- | --- |
| 给函数起别名会复制函数 | 赋值只保存引用 | 多个名字可指向同一函数对象 |
| 容器保存的是函数名的文字 | 普通容器槽保存对象引用 | 外部名字重绑不追溯修改已有 slot |
| `f`、`f()`、返回值是同一件事 | 名字求值、执行调用、取得结果是不同步骤 | 按表达式和时间线逐层区分 |
| `register(f())` 总是错 | f 可能是 callback 工厂 | 检查 f 的返回合同与注册接口要求 |
| callback 就是异步 | callback 描述控制权 | 也可以在普通同步函数中立即调用 |
| 注册一定从不执行用户代码 | 实现可能内省、验证或试调用 | 阅读具体注册合同与实现 |
| lambda 在创建时执行函数体 | 创建对象不等于调用 | 只有默认值等定义期表达式可能先执行 |
| lambda 自动纯净无副作用 | 其表达式能调用有副作用函数 | 纯度取决于行为，不取决于语法形式 |
| 闭包保存变量值的副本 | 后续 rebinding 可被同一环境的函数观察 | 保留对所需 enclosing bindings 的访问 |
| 闭包复制整个外层 frame | 不需要复制所有无关局部状态 | 使用所需环境模型解释，不推断整帧快照 |
| 同次工厂返回的函数状态必然独立 | 它们可关联同一 binding | 先画环境共享关系 |
| 不同工厂调用保证对象完全独立 | 不同 binding 可指向同一传入对象 | binding isolation 与 object isolation 分开 |
| 修改列表就需要 nonlocal | 方法调用或槽赋值不重绑名字 | 要重绑外层名字时才声明 nonlocal |
| 列表 `+=` 原地，因此不是赋值 | 增强赋值仍影响局部名判定 | 同时分析对象变化和名字绑定 |
| 循环晚绑定只是 lambda bug | `def` 同样访问共享外层 binding | 问题由作用域与调用时间共同决定 |
| 默认参数修复是深复制 | 默认值 slot 保存对象引用 | 可变对象修改仍可见 |
| 默认参数和工厂修复合同完全相同 | 前者通常多一个可覆盖参数 | 分别检查最终 callback 签名 |
| 工厂修复取消了 late lookup | 函数仍在调用时读取环境 | 修复在于每次工厂调用有不同 binding |
| `map` 创建后转换已全部完成 | Python 3 的 map 按消费调用 | 区分构造、消费与耗尽 |
| `filter` 返回 predicate 的结果 | predicate 只决定是否保留 | 输出仍是输入元素 |
| `map(strict=True)` 构造时验证所有长度 | 不预先穷尽输入 | 不匹配在消费时发现，前缀可能已执行 |
| 写了基例就能终止 | 调用可能永远到不了基例 | 输入域、进展量与结构无环都要检查 |
| 递归调用覆盖上一层局部变量 | 每次调用有自己的局部绑定 | 共享对象仍可经多层参数被修改 |
| 子层 return 会直接返回到最外层 | return 只结束当前调用 | 父层必须继续传递或组合结果 |
| 独立局部变量意味着独立累加器 | 不同局部 binding 可引用同一列表 | 分开分析调用状态与共享对象 |
| 列表很短，递归就不会无限 | 一元素列表也可引用自己 | 大小不等于无环 |
| 全局 visited 总能正确解决重复节点 | 会把重复出现路径也去重 | 先定义按路径还是按节点计数的合同 |
| 改成迭代就解决所有终止问题 | 显式栈也能反复访问环 | 终止证明仍需成立 |
| 尾递归在 Python 自动变循环 | 无通用 Python-level TCO 保证 | 深度需求用显式迭代处理 |
| 3.14 tail-call interpreter 是函数尾调用消除 | 实现层次不同 | C 层解释器技术不改变 Python 函数语义 |
| 注解在每次调用前自动检查类型 | 普通函数不自动强制注解 | 注解为元数据，执行由函数体决定 |
| Python 3.14 所有定义期表达式都延迟 | 默认参数仍在 def 执行时求值 | 分开 default-time／call-time／annotation-time |
| 第一次函数调用必然触发注解 | 普通调用不需要读取注解 | 内省等需要时才可能触发 |
| forward reference 消除了 NameError | 过早 VALUE 求值仍找不到名字 | 延迟定义可行不等于任意时刻可解析 |
| eval_str=False 禁止所有注解执行 | 字符串求值与延迟注解是不同路径 | 明确选择格式并了解内省行为 |
| `callable` 为 True 就能接收我的参数 | 它没验证本次参数形状 | 分别获取签名、bind、执行与业务证据 |
| bind 成功证明实参符合注解 | bind 做签名映射 | 类型意图与参数形状不同 |
| 一次调用成功证明总是正确 | 只覆盖这次输入及状态 | 结论要带覆盖范围 |
| 捕获所有 KeyError 都表示规则不存在 | rule／observer 内部也会抛同类异常 | 用最窄 try 范围识别异常来源 |
| 异常传播等于动作全部撤销 | Python 不自动回滚普通副作用 | 分清完成前缀、失败点与未执行后缀 |

## 14. Python 3.14.5 Version Notes

### 14.1 语言稳定模型

名字绑定到对象、一等函数、参数绑定、默认对象共享、闭包自由变量、`nonlocal`、循环晚绑定、递归独立调用状态，以及普通注解不自动强制类型，均不是为了本章新创造的 3.14 特例。本文以 3.14.5 的可执行代码展示这些长期稳定模型。

### 14.2 Python 3.14 的新增或变化

| 项目 | 本章需要保留的变化 | 位置 |
| --- | --- | --- |
| 默认注解执行模型 | 默认延迟求值，区别于旧的定义期求值 | 10 |
| `annotationlib` | 提供注解内省及不同格式 | 10.8 |
| `inspect.signature` | `annotation_format` 参数；注解内省的时间边界更重要 | 11.5 |
| `map` | 新增 `strict` | 6.8、16.4 |
| `functools.reduce` | initial 可用关键字传递 | 6.8、16.4 |
| CPython tail-call interpreter | 解释器内部实现选项，不是 Python 函数 TCO | 9.7 |

### 14.3 第五版教材的年代边界

《Learning Python, 5th Edition》覆盖的语言年代早于 Python 3.14。本文未取得具体教材页面，因此不把某句话冒充教材原文，也不凭印象给页码。

读旧说明时重点转换：

| 遇到的旧时代说法 | 在本基线下如何处理 |
| --- | --- |
| “注解表达式在执行 def 时求值” | 不能直接套用于 3.14 默认模式；保留第 10 节三种时间 |
| “future annotations 只是让前向引用可用” | 必须同时注明其字符串化模型；不是默认延迟模型的同义语 |
| Python 2 的 map／filter 列表返回 | 本文按 Python 3 的迭代器消费理解 |
| Python 2 的内置 reduce | 现代代码从 functools 导入 |
| “map 一律在最短输入处停止” | 默认仍如此；3.14 另有 strict=True |
| “尾调用优化会让递归不占栈” | 不能作为 Python 程序的通用资源保证 |

### 14.4 不应依赖的实现细节

不要通过对象地址、字符串驻留或小整数缓存解释绑定；不要把某个递归报错层数当规范。closure cells 可帮助观察共享关系，但不要求记住内存布局。函数代码对象可能复用，不能据此认为函数对象或工厂环境就是同一份。

异常信息的文字、签名格式化细节及注解字符串展示，可能随补丁或环境变化；应主要检查异常类型、发生阶段、对象关系与业务结果。

### 14.5 本次核验环境与文档版本

本次规范实验在 **CPython 3.14.5** 中实际执行，宿主为 Linux；未冒充用户本机 Windows／PyCharm 的执行记录。示例不依赖操作系统路径或终端特性。

官方 `/3.14/` 文档为滚动维护页面，本次页面标识为 3.14.7；固定 `/release/3.14.5/` 页面未能读取。因此外部核验仅取明确标注的 3.14 语言／库变化，具体实验输出另在 3.14.5 验证，不把滚动页面称为 3.14.5 固定快照。

## 15. Engineering Decision Tables

### 15.1 `def` vs `lambda`

| 条件 | 倾向 | trade-off |
| --- | --- | --- |
| 一眼能读懂的局部转换 | lambda | 简短；元数据名字和复杂逻辑表达弱 |
| 有业务名字、需复用和独立定位 | def | 多几行，调用意图更清楚 |
| 多步骤、异常处理、注解、文档 | def | 更完整的声明与语句结构 |
| 需要闭包 | 两者均可 | 共享绑定规则不因语法改变 |

### 15.2 default capture vs factory

| 条件 | 倾向 | trade-off |
| --- | --- | --- |
| 只想简洁保存当前对象引用，允许额外可选参数 | 默认参数 | 配置可通过调用覆盖，签名会变化 |
| 要保持外部 callback 的参数表简洁 | 工厂 | 增加一层创建逻辑，环境更明确 |
| 多个回调需共享一组状态 | 同次工厂返回多个函数 | 共享是设计结果，需要文档说明 |
| 不同回调还需配置对象隔离 | 明确新建或合适复制 | 两种捕获技术本身都不保证深度隔离 |

### 15.3 closure state vs explicit object state

| 条件 | 可考虑 | trade-off |
| --- | --- | --- |
| 小状态、少数相关操作 | 闭包 | 轻量，状态关系较隐含 |
| 希望调用方明确拥有与重置状态 | 显式传状态对象 | 可见、可检查，外部也更容易改坏 |
| 多字段、多操作、明确生命周期 | 显式对象 | 接口更组织化，设计成本更高 |

### 15.4 recursion vs iteration

| 条件 | 可考虑 | trade-off |
| --- | --- | --- |
| 深度小且有清晰递归结构 | 递归 | 与定义贴合，需关注调用深度 |
| 线性累计 | 普通循环 | 状态集中，通常无需保存每层调用 |
| 深度不可控、要明确管理待处理节点 | 显式栈 | 需自行维持顺序、路径与状态 |
| 可能有环 | 两者均需环策略 | 改写控制流不能代替数据合同 |

### 15.5 `for` vs comprehension vs `map`／`filter`

| 主要目标 | 倾向 | 关键检查 |
| --- | --- | --- |
| 立即生成简单结果列表 | comprehension | 是否重复计算、是否需要全部结果 |
| 现成函数逐项按需转换 | map | 输入能否重用、何时消费、何时报错 |
| 现成 predicate 保留原元素 | filter | 真值筛选是否符合业务 |
| 多阶段日志、统计、分支与恢复 | for | 状态更新和异常范围是否清楚 |
| 明确的单累计结果 | reduce 或专用聚合 | 初值、空输入和顺序是否直观 |

### 15.6 callable check vs signature check vs actual call

| 目的 | 使用的证据 | 成本与限制 |
| --- | --- | --- |
| 快速拒绝明显不可调用对象 | callable | 低成本，证据很弱 |
| 注册时检查约定传参方式 | signature + bind | 内省可能失败或触发注解；不检查函数体 |
| 确认一次真实输出 | 实际调用及结果检查 | 可能有副作用，只覆盖一个案例 |
| 确认业务正确性 | 业务样例、不变量、边界案例 | 覆盖范围必须公开，不能冒充全证明 |

没有一项可以单独替代全部合同。检查越多也不自动越好：注册时执行带副作用的试调用，可能破坏原本正确的 API 时序。


## 16. Canonical Experiments

### 16.0 使用与来源说明

以下 **10 个实验全部为本次重建**；其中 `c19_05`–`c19_12` 沿用任务附件的主题线索，文件名加 `_rebuilt`，明确区别于未取得的原文件。代码完整保存在本 Markdown 中，每段可单独复制为所列文件运行，无需依赖其他实验。这里记录的是本次 CPython 3.14.5 的实测标准输出。

例如在用户自己的项目终端中，使用 `.venv-py314` 对应解释器运行保存后的脚本。先用 `python --version` 确认当前终端确为 3.14.5；PyCharm 项目解释器与终端激活状态应分别确认。

正文短例用于拆解一个机制；本节用于独立重跑整条时间线。实验不构成新的必答任务，也不影响已有章节收束状态。

### 16.1 一等函数、注册与调用

建议保存名：`c19_01_function_objects_rebuilt.py`。

**实验目的：**同时观察别名、容器、传参、返回函数与 lambda 副作用。

```python
events = []
callbacks = []


def clean(text):
    events.append("clean")
    return text.strip()


def register(callback):
    if not callable(callback):
        raise TypeError("expected a callable")
    callbacks.append(callback)


def apply_once(operation, text):
    return operation(text)


alias = clean
slots = [clean]
register(clean)
print("registered:", events)
print("same function:", alias is slots[0] is callbacks[0])
clean = None


def choose():
    return alias


selected = choose()
print("result:", apply_once(selected, "  START  "))
print("events:", events)
record = lambda text: events.append(text)
print("lambda result:", record("observed"))
print("events:", events)
```

**实测输出：**

```text
registered: []
same function: True
result: START
events: ['clean']
lambda result: None
events: ['clean', 'observed']
```

**关键观察与执行顺序：**注册后 events 为空，说明本例 register 没有执行回调体。三个引用指向同一 F；将 clean 重绑到 None 不改变已有引用。choose 只返回 F，apply_once 才执行 F。最后 lambda 的结果是 append 的返回值 None。

**不应过度推出：**对象引用保存不保证其他注册接口也无试调用；lambda 的一次 None 返回不代表所有 lambda 都返回 None。

### 16.2 闭包 binding 与对象隔离

建议保存名：`c19_04_closure_bindings_rebuilt.py`。

**实验目的：**用两次工厂调用和一个共享列表，区分环境隔离、对象共享及同环境内的 rebinding 可见性。

```python
def make_box(initial):
    state = initial

    def read():
        return state

    def append(item):
        state.append(item)

    def replace(value):
        nonlocal state
        state = value

    return read, append, replace


shared = []
read_a, append_a, replace_a = make_box(shared)
read_b, append_b, replace_b = make_box(shared)
print("same object:", read_a() is read_b())
append_a("x")
print("after mutation:", read_a(), read_b())
replace_a(["private"])
append_b("y")
print("after rebinding:", read_a(), read_b())
print("same object:", read_a() is read_b())
append_a("z")
print("same factory sees replacement:", read_a())
```

**实测输出：**

```text
same object: True
after mutation: ['x'] ['x']
after rebinding: ['private'] ['x', 'y']
same object: False
same factory sees replacement: ['private', 'z']
```

**关键观察与执行顺序：**A、B 的 state binding 独立，但起初都指向 shared。append_a 修改共享列表，因此两边可见。replace_a 只重绑 A 的 state；随后 append_a 通过同一 A 环境读到新列表。B 继续使用旧列表。

**不应过度推出：**两个函数返回的对象 is 相同，仅证明这些返回对象共享，不能据此说两次工厂调用的 binding 相同。

### 16.3 循环晚绑定与两种修复

建议保存名：`c19_05_late_binding_fixes_rebuilt.py`。

**实验目的：**比较结果、最终签名、覆盖默认参数和可变配置边界。

```python
import inspect


def build_bad():
    callbacks = []
    for index in range(3):
        callbacks.append(lambda text: f"{index}:{text}")
    return callbacks


def build_defaults():
    callbacks = []
    for index in range(3):
        def callback(text, index=index):
            return f"{index}:{text}"
        callbacks.append(callback)
    return callbacks


def make_callback(index):
    def callback(text):
        return f"{index}:{text}"
    return callback


bad = build_bad()
defaults = build_defaults()
factories = [make_callback(index) for index in range(3)]
for label, callbacks in (("bad", bad), ("defaults", defaults), ("factory", factories)):
    print(label, [callback("x") for callback in callbacks])

print("signatures:", inspect.signature(defaults[0]), inspect.signature(factories[0]))
print("override:", defaults[0]("x", 99))
try:
    factories[0]("x", 99)
except TypeError:
    print("factory: TypeError before body")

config = {"prefix": "A:"}
captured = lambda text, config=config: config["prefix"] + text
config["prefix"] = "B:"
config = {"prefix": "C:"}
print("mutable default:", captured("x"))
```

**实测输出：**

```text
bad ['2:x', '2:x', '2:x']
defaults ['0:x', '1:x', '2:x']
factory ['0:x', '1:x', '2:x']
signatures: (text, index=0) (text)
override: 99:x
factory: TypeError before body
mutable default: B:x
```

**关键观察与执行顺序：**bad 在循环结束后读取共同 index。默认值方案每次 def 保存当轮引用；工厂方案每次调用建立自己的 index binding。defaults[0] 允许第二实参覆盖，factories[0] 在形参绑定阶段拒绝它。字典实验先修改旧对象再重绑外部名，最终仍读到旧对象的新内容 B:。

**不应过度推出：**两种修复得到同一列表结果不代表全部调用合同相同，也不证明任何一种进行了深复制。

### 16.4 函数式工具的求值时间

建议保存名：`c19_06_functional_tools_rebuilt.py`。

**实验目的：**观察 map/filter 的消费驱动、列表推导式的立即执行、strict 长度检查及 reduce 初值。

```python
from functools import reduce

events = []


def normalize(text):
    events.append("normalize:" + text)
    return text.strip()


def nonempty(text):
    events.append("keep:" + text)
    return bool(text)


pending = filter(nonempty, map(normalize, [" A ", " ", " B "]))
print("created:", events)
print("first:", next(pending))
print("after first:", events)
print("rest:", list(pending))
print("after rest:", events)
print("exhausted:", list(pending))
events.clear()
print("comprehension:", [normalize(text) for text in [" C ", " D "]])
print("eager events:", events)

pairs = []


def combine(left, right):
    pairs.append((left, right))
    return left + right


strict_items = map(combine, [1, 2], [10], strict=True)
print("strict first:", next(strict_items))
try:
    next(strict_items)
except ValueError:
    print("strict: ValueError")
print("completed pairs:", pairs)

fold_events = []


def add(accumulator, item):
    fold_events.append((accumulator, item))
    return accumulator + item


print("reduce:", reduce(add, [2, 3, 4], initial=0))
print("fold steps:", fold_events)
print("empty:", reduce(add, [], initial=0))
```

**实测输出：**

```text
created: []
first: A
after first: ['normalize: A ', 'keep:A']
rest: ['B']
after rest: ['normalize: A ', 'keep:A', 'normalize: ', 'keep:', 'normalize: B ', 'keep:B']
exhausted: []
comprehension: ['C', 'D']
eager events: ['normalize: C ', 'normalize: D ']
strict first: 11
strict: ValueError
completed pairs: [(1, 10)]
reduce: 9
fold steps: [(0, 2), (2, 3), (5, 4)]
empty: 0
```

**关键观察与执行顺序：**创建 pending 时没有转换事件；next 拉动足够上游工作来取得首个保留元素。list 继续消费剩余元素，空文本也经过 normalize 和 predicate。strict 的首组已经完成，下一次取值才发现长度不匹配；不会调用 combine 处理不完整配对。reduce 的日志展示左到右的累计。

**不应过度推出：**未完成的输入组也可能已经从部分上游迭代器取走元素，不能宣称异常后所有输入完全未消费；本例也不证明惰性处理永远更快。

### 16.5 递归的展开、回退和缺失 return

建议保存名：`c19_07_recursion_basics_rebuilt.py`。

**实验目的：**让每层 n 与 child_result 可见，验证父层恢复而不是局部名字被子层覆盖。

```python
def factorial(n, depth=0):
    if type(n) is not int:
        raise TypeError("n must be int, excluding bool")
    if n < 0:
        raise ValueError("n must be nonnegative")
    prefix = "  " * depth
    print(f"{prefix}enter n={n}")
    if n == 0:
        print(f"{prefix}return 1")
        return 1
    child_result = factorial(n - 1, depth + 1)
    result = n * child_result
    print(f"{prefix}resume n={n}, child={child_result}, return={result}")
    return result


def missing_return(n):
    if n == 0:
        return "done"
    missing_return(n - 1)


print("answer:", factorial(3))
print("missing return:", missing_return(2))
try:
    factorial(-1)
except ValueError:
    print("negative rejected before recursive step")
```

**实测输出：**

```text
enter n=3
  enter n=2
    enter n=1
      enter n=0
      return 1
    resume n=1, child=1, return=1
  resume n=2, child=1, return=2
resume n=3, child=2, return=6
answer: 6
missing return: None
negative rejected before recursive step
```

**关键观察与执行顺序：**输出先显示进入 3、2、1、0，再显示回退 1、2、3。每层恢复时仍有自己的 n。负数在打印 enter 和递归调用前被拒绝。missing_return 的最内层返回值被父层丢弃，最外层得到 None。

**不应过度推出：**这条有限轨迹证明的是该输入的执行；对所有输入的终止性仍要依赖输入合同与进展量。

### 16.6 结构递归、共享累加器与环

建议保存名：`c19_08_recursive_structures_rebuilt.py`。

**实验目的：**对比每层创建 result 与共享 result；用对象身份沿当前路径检测环，保留合法的重复路径。

```python
def collect_per_call(node):
    if isinstance(node, str):
        return [node]
    if not isinstance(node, (list, tuple)):
        raise TypeError("unsupported node")
    result = []
    for child in node:
        result.extend(collect_per_call(child))
    return result


def collect_with_path_check(root):
    result = []
    active_path = []

    def visit(node):
        if isinstance(node, str):
            result.append(node)
            return
        if not isinstance(node, (list, tuple)):
            raise TypeError("unsupported node")
        for ancestor in active_path:
            if node is ancestor:
                raise ValueError("cycle")
        active_path.append(node)
        try:
            for child in node:
                visit(child)
        finally:
            active_path.pop()

    visit(root)
    return result


tree = ["start", ("save", ["quit"])]
print("per-call:", collect_per_call(tree))
print("shared accumulator:", collect_with_path_check(tree))
branch = ["shared"]
print("repeated path:", collect_with_path_check([branch, branch]))
cyclic = []
cyclic.append(cyclic)
try:
    collect_with_path_check(cyclic)
except ValueError as error:
    print("cycle:", error)
```

**实测输出：**

```text
per-call: ['start', 'save', 'quit']
shared accumulator: ['start', 'save', 'quit']
repeated path: ['shared', 'shared']
cycle: cycle
```

**关键观察与执行顺序：**两个遍历在有限无环 tree 上得到同样叶子顺序。active_path 只保存当前祖先；离开节点时 finally 弹出。因此第二次到达 branch 不会被错误去重，真正回到当前祖先的 cyclic 则被拒绝。is 检查对象身份，不输出或解释内存地址。

**不应过度推出：**该路径检查每次线性扫描祖先，目标是机制清楚，不声称最优复杂度。检测环也不能消除合法超深结构的递归资源限制。

### 16.7 递归、显式栈与尾递归资源

建议保存名：`c19_09_recursion_vs_iteration_rebuilt.py`。

**实验目的：**比较遍历顺序和线性计数状态，验证尾递归不自动获得循环的调用深度性质。

```python
import sys


def recursive_collect(node):
    if isinstance(node, str):
        return [node]
    if not isinstance(node, (list, tuple)):
        raise TypeError("unsupported node")
    result = []
    for child in node:
        result.extend(recursive_collect(child))
    return result


def iterative_collect(root):
    result = []
    stack = [root]
    while stack:
        node = stack.pop()
        if isinstance(node, str):
            result.append(node)
        elif isinstance(node, (list, tuple)):
            stack.extend(reversed(node))
        else:
            raise TypeError("unsupported node")
    return result


def tail_count(n, total=0):
    if n == 0:
        return total
    return tail_count(n - 1, total + 1)


def loop_count(n):
    total = 0
    while n:
        n -= 1
        total += 1
    return total


tree = ["A", ["B", "C"], "D"]
print("recursive:", recursive_collect(tree))
print("iterative:", iterative_collect(tree))
print("small counts:", tail_count(5), loop_count(5))
depth = sys.getrecursionlimit() + 10
try:
    tail_count(depth)
except RecursionError:
    print("tail recursion: RecursionError")
print("loop completes:", loop_count(depth) == depth)
```

**实测输出：**

```text
recursive: ['A', 'B', 'C', 'D']
iterative: ['A', 'B', 'C', 'D']
small counts: 5 5
tail recursion: RecursionError
loop completes: True
```

**关键观察与执行顺序：**显式栈倒序压入子项，因此与递归保持左到右输出。小规模计数结果一致。实验读取当前递归限制，再请求超过它的 Python 尾递归深度，捕获 RecursionError；对应循环完成，未修改递归限制。

**不应过度推出：**这不是 benchmark；不能用它给出速度比例，也不应记录某个固定失败层数作为 Python 规范。两个遍历均假定无环，不能直接用于循环对象图。

### 16.8 Python 3.14.5 注解时间线

建议保存名：`c19_10_function_annotations_rebuilt.py`。

**实验目的：**分离默认值、函数体、注解求值；观察缓存、前向引用和 STRING 形式签名。

```python
import inspect
from annotationlib import Format

events = []


def mark(label, value):
    events.append(label)
    return value


Tag = str


def sample(value: mark("annotation", Tag) = mark("default", "ok")) -> Tag:
    events.append("body")
    return value


print("after def:", events)
Tag = int
print("call result:", sample())
print("after call:", events)
annotations = sample.__annotations__
print("annotation types:", annotations["value"].__name__, annotations["return"].__name__)
print("after read:", events)
Tag = bytes
print("cached:", sample.__annotations__["value"].__name__)
print("events unchanged:", events)


def forward(value: MissingType) -> MissingType:
    return value


print("ordinary call:", forward("works"))
try:
    forward.__annotations__
except NameError:
    print("VALUE: NameError")
shape = inspect.signature(forward, annotation_format=Format.STRING)
print("STRING signature:", shape)


class MissingType:
    pass


print("resolved:", forward.__annotations__["value"] is MissingType)


def echo(value: int) -> int:
    return value


print("no type enforcement:", echo("text"))
```

**实测输出：**

```text
after def: ['default']
call result: ok
after call: ['default', 'body']
annotation types: int int
after read: ['default', 'body', 'annotation']
cached: int
events unchanged: ['default', 'body', 'annotation']
ordinary call: works
VALUE: NameError
STRING signature: (value: 'MissingType') -> 'MissingType'
resolved: True
no type enforcement: text
```

**关键观察与执行顺序：**sample 定义后只有 default；调用后有 body；读取注解才有 annotation，且此时 Tag 已重绑为 int。再次改变 Tag 不重算已缓存字典。forward 的普通调用成功，VALUE 访问失败；STRING 签名可展示本例尚未定义的名称；定义 MissingType 后 VALUE 解析成功。

**不应过度推出：**STRING 在这个普通函数例子中成功，不能推广为任意自定义注解对象绝不执行代码或报错。这个脚本没有 future import；不要加入后还期待同一输出。

### 16.9 可调用合同的证据分层

建议保存名：`c19_11_callable_contracts_rebuilt.py`。

**实验目的：**分别检查能力、形状、绑定、真实函数体行为和真实返回类型。

```python
import inspect
from collections.abc import Callable
from annotationlib import Format

events = []


def trim(text: str) -> str:
    events.append("trim")
    return text.strip()


def needs_two(left, right):
    return left + right


def wrong_result(text: str) -> str:
    events.append("wrong_result")
    return 123


print("capability:", callable(trim), isinstance(trim, Callable))
signature = inspect.signature(trim, annotation_format=Format.STRING)
print("shape:", signature)
print("bound:", signature.bind(" x ").arguments)
print("not called:", events)
try:
    inspect.signature(needs_two).bind("x")
except TypeError:
    print("two-parameter shape: rejected")

signature.bind(123)
print("int passes bind")
try:
    trim(123)
except AttributeError:
    print("actual call: AttributeError after entering body")
print("body event:", events)
inspect.signature(wrong_result).bind("x")
value = wrong_result("x")
print("real output type:", type(value).__name__)
try:
    isinstance(trim, Callable[[str], str])
except TypeError:
    print("parameterized isinstance: TypeError")
```

**实测输出：**

```text
capability: True True
shape: (text: 'str') -> 'str'
bound: {'text': ' x '}
not called: []
two-parameter shape: rejected
int passes bind
actual call: AttributeError after entering body
body event: ['trim']
real output type: int
parameterized isinstance: TypeError
```

**关键观察与执行顺序：**bind 后 events 仍空；整数也能通过单参数形状检查。trim(123) 先追加事件，随后 .strip 失败，说明函数体已经进入。wrong_result 的注解与真实 int 返回不一致。参数化 Callable 的 isinstance 检查被拒绝。

**不应过度推出：**一个字符串样例通过 bind 不证明接受所有类型，也不证明任意 callable 都能取得可靠签名。抛出 AttributeError 与参数绑定失败的 TypeError 属于不同阶段。

### 16.10 小型高级函数 API

建议保存名：`c19_12_advanced_function_interface_rebuilt.py`。

**实验目的：**把规则注册、pipeline、observer、异常边界和闭包计数整合成可复核接口。

```python
import inspect
from collections.abc import Callable
from annotationlib import Format

Rule = Callable[[str], str]
Observer = Callable[[str, str, str], None]


def check_shape(callback, *sample_args):
    if not callable(callback):
        raise TypeError("callback must be callable")
    signature = inspect.signature(callback, annotation_format=Format.STRING)
    signature.bind(*sample_args)


def make_engine(observer: Observer | None = None):
    rules = {}
    if observer is not None:
        check_shape(observer, "rule", "before", "after")

    def register(name: str, rule: Rule) -> None:
        if not isinstance(name, str):
            raise TypeError("rule name must be str")
        if not name:
            raise ValueError("rule name must not be empty")
        if name in rules:
            raise ValueError("duplicate rule")
        check_shape(rule, "sample")
        rules[name] = rule

    def run(name: str, text: str) -> str:
        if not isinstance(name, str) or not isinstance(text, str):
            raise TypeError("name and text must be str")
        try:
            rule = rules[name]
        except KeyError:
            raise ValueError("unknown rule") from None
        after = rule(text)
        if not isinstance(after, str):
            raise TypeError("rule must return str")
        if observer is not None:
            observer(name, text, after)
        return after

    def pipeline(names, text: str) -> str:
        if not isinstance(text, str):
            raise TypeError("text must be str")
        if isinstance(names, str):
            raise TypeError("names must be a sequence of rule names")
        selected_names = tuple(names)
        current = text
        for name in selected_names:
            current = run(name, current)
        return current

    return register, run, pipeline


def make_prefix_rule(prefix):
    if not isinstance(prefix, str):
        raise TypeError("prefix must be str")
    calls = 0

    def rule(text):
        nonlocal calls
        calls += 1
        return prefix + text

    def read_count():
        return calls

    return rule, read_count


events = []


def observer(name, before, after):
    events.append((name, before, after))


register, run, pipeline = make_engine(observer)
prefix_rule, read_count = make_prefix_rule("ui.")
register("trim", str.strip)
register("prefix", prefix_rule)
register("prefix_alias", prefix_rule)
print("after registration:", read_count(), events)
print("pipeline:", pipeline(["trim", "prefix"], " start "))
print("events:", events)
print("alias:", run("prefix_alias", "save"), "count:", read_count())


def failing_rule(text):
    raise KeyError("inside rule")


register("broken", failing_rule)
try:
    run("missing", "x")
except ValueError:
    print("lookup: ValueError")
try:
    run("broken", "x")
except KeyError as error:
    print("rule:", error.args[0])
register("bad_result", lambda text: None)
before_bad_result = len(events)
try:
    run("bad_result", "x")
except TypeError:
    print("return contract: TypeError")
print("no notification:", len(events) == before_bad_result)

observer_events = []


def failing_observer(name, before, after):
    observer_events.append(after)
    raise KeyError("inside observer")


register2, run2, pipeline2 = make_engine(failing_observer)
rule2, count2 = make_prefix_rule("seen:")
register2("prefix", rule2)
try:
    pipeline2(["prefix", "prefix"], "x")
except KeyError as error:
    print("observer:", error.args[0])
print("retained side effects:", count2(), observer_events)
```

**实测输出：**

```text
after registration: 0 []
pipeline: ui.start
events: [('trim', ' start ', 'start'), ('prefix', 'start', 'ui.start')]
alias: ui.save count: 2
lookup: ValueError
rule: inside rule
return contract: TypeError
no notification: True
observer: inside observer
retained side effects: 1 ['seen:x']
```

**关键观察与执行顺序：**注册不运行 rule，计数仍为 0。成功 pipeline 先 trim 再 prefix，每步在输出验证后通知。prefix 与 prefix_alias 指向同一 rule，因此共享计数。查表失败转为 ValueError，规则内部 KeyError 原样传播。返回 None 被框架拒绝且不通知。观察者先写列表再抛 KeyError，计数和已写项保留，第二步未执行。

**不应过度推出：**本接口主动要求签名可内省；某个合法 callable 无可用签名会被拒绝，这是此 API 的接纳策略，不是证明它不可调用。check_shape 的 sample_args 只交给 bind，未作为试运行输入。接口不提供自动回滚、并发保证或全部业务语义证明。

## 17. Formal Quiz Lessons

### 17.1 可恢复的历史记录及证据等级

历史检索摘要提供了以下记录。时间使用检索返回的 UTC，避免把跨时区日期混为一谈：

| 时间 | 摘要记载 | 本次能够确认到的层级 |
| --- | --- | --- |
| 2026-09-10 22:37:24 UTC | C19 正式卷的 Q1–Q11 主题对应 | 检索摘要，不是原题全文 |
| 2026-09-21 12:00:50 UTC | 用户提交 C19 正式阶段测验 | 历史提交记录摘要，未取得作答文件 |
| 2026-09-21 12:04:14 UTC | 100/100、11/11 满分、无必要补救、章节 CLOSED | 历史助手批改摘要，未进行本次独立重评分 |

本次检索系统的会话分支返回了主题与分数，文件分支则未取得原件。两者不能混成“已读已批改文件”。以下表格保留摘要可以支持的对应关系；“能力解释”是对该主题的复盘解读，不冒充原题的全部小问。

### 17.2 每题的能力定位

| 题号 | 摘要中的主题 | 历史分数摘要 | 该主题实际检验的能力：本次解读 |
| --- | --- | --- | --- |
| Q1 | 一等函数、高阶调用、执行时机 | 8/8 | 在别名、容器、传入／返回之间追踪函数对象；分清对象取得与调用结果 |
| Q2 | callback 注册、执行与异常阶段 | 8/8 | 找出实参求值、保存引用、真正调用的顺序；说明失败前后哪些动作发生 |
| Q3 | lambda 语义与工程边界 | 6/6 | 将 lambda 当普通函数对象；辨认单表达式限制、副作用与可读性取舍 |
| Q4 | closure 共享环境与不同 factory 调用 | 10/10 | 区分同一环境的共享绑定和不同调用环境；避免把环境独立误当对象独立 |
| Q5 | 循环闭包晚绑定与两种修复 | 12/12 | 解释读取时机，分别说明默认引用与工厂绑定，并比较最终 callback 合同 |
| Q6 | map、filter、推导式、reduce | 8/8 | 判断何时调用、是否保留原元素、怎样消费及累计；不只比较结果值 |
| Q7 | 递归调用、局部绑定与返回展开 | 10/10 | 逐层保留自己的局部状态，解释进展、基例、子结果传播与回退 |
| Q8 | 结构递归、共享对象与递归／迭代选择 | 8/8 | 分辨树与对象图、结果列表与共享累加器、终止性与资源限制 |
| Q9 | Python 3.14 惰性注解 | 10/10 | 分开定义期默认值、调用期函数体、注解访问期求值；不把注解当强制检查 |
| Q10 | Callable、callable、signature、bind、证据强度 | 8/8 | 为每种工具给出能证明和不能证明的范围；不以形状匹配代替业务正确 |
| Q11 | 小型高级函数接口、rule／observer 异常边界 | 12/12 | 精确区分查表失败、规则失败和观察者失败；追踪状态、副作用与责任 |
| 合计 | 11 题 | 100/100 | 这是历史批改摘要的合计，不是根据本文实验给用户重新打分 |

### 17.3 摘要明确提到已通过的高风险边界

根据 S1 的批改摘要，下列边界曾被判定通过：

- 循环闭包共享 enclosing binding；默认参数保存对象引用；工厂调用提供独立环境。
- 递归每层自己的局部绑定、进展量，以及实际执行中的资源限制。
- Q9 中 Python 3.14 延迟注解：读取 `__annotations__` 可能触发求值，注解不自动实施运行时类型强制。
- Q11 中查表 `KeyError` 与 rule／observer 内部异常的来源区分。

这些结论可以作为历史状态的摘要记录；没有原答卷，不能进一步宣称每一种变体、小问或边界案例都已被正式测过。本文新增的环检测实现、具体 API 细节和全部重建实验，均不追溯记为用户当时通过的题目。

### 17.4 不能恢复的测验信息

未取得原题完整代码、各小问要求、用户逐字答案、批注全文和备份卷差异。因此不能恢复“某处最初答错，经过哪次追问改正”的个人演化链，也不能用第 13 节常见误区表伪造这种历史。

当前摘要记载的是满分和无必要补救；本文保留这一收束状态，不因归档资料缺失而给用户新增补答义务。重新取得原会话与四份测验文件，才可能把本文件升级为逐项可溯源的完整会话归档。

## 18. Final Mental Model

### 18.1 一张统一模型表

| 层次 | 核心模型 | 与下一层的联系 |
| --- | --- | --- |
| function object | 函数是可被名字和容器引用的对象 | 因此可被交给其他函数组织和选择 |
| higher-order behavior | 接收／返回行为，调用者控制使用时机 | 调用被延后时，环境与状态变化就很重要 |
| closure environment | 函数可访问所需 enclosing bindings | 延后读取会观察这些 binding 当时指向的对象 |
| delayed name lookup | 绑定不是值快照；默认引用与工厂环境有不同路径 | 必须画清创建、修改、调用的时间线 |
| recursive invocation state | 同一函数对象可产生多次独立调用状态 | 局部绑定独立不排除引用对象共享 |
| annotation metadata | 函数还携带可内省、可能延迟求值的信息 | 元数据与真实调用行为需要分别取证 |
| callable contract / evidence | 能力、形状、类型意图、运行结果、业务语义分别判断 | 高级函数 API 才能明确责任、异常与状态归属 |

这些内容同属 Advanced Function Topics，因为函数不再只是“给输入、算输出”的代码块。它同时是**可传递对象、可保留环境的行为入口、每次调用的执行来源、带元数据的接口**。

### 18.2 面对一段新代码的固定推理顺序

1. **标对象。** 哪些语句创建函数／列表／字典？哪些只是保存已有引用？
2. **标 binding。** 名字属于模块、本次调用还是外层环境？容器槽指向谁？
3. **标时间。** 编译、执行 def、调用工厂、注册、真正调用、消费迭代器、访问注解分别发生何时？
4. **标状态变化。** 是改 binding，还是修改已有对象？谁共享了这个状态？
5. **标调用状态。** 递归时每层单列自己的局部绑定和待完成操作。
6. **标退出路径。** 正常返回哪个对象？异常前已发生什么？哪些后续步骤没有执行？
7. **标证据边界。** 当前结论来自语义推理、签名映射、一次实验，还是完整业务验证？

一个可靠的解释应能回答：**谁持有哪个对象，何时读取哪个绑定，这一次调用改变什么状态，以及现有证据到底足以证明什么。**

## 19. Review Checklist

这些勾选项用于日后自查，不是需要现在提交的补测。未勾选只是复习标记，不能据此改变历史章节状态。

### 19.1 对象与高阶行为

- [ ] 能区分 f、f(x)、return f、return f(x) 和 factory(config)(x)。
- [ ] 能画出两个别名及容器 slot 指向同一函数对象的关系。
- [ ] 能解释原函数名重绑后，已保存 callback 为什么仍然可用。
- [ ] 能按实际实现区分注册、工厂执行、回调执行与参数绑定。
- [ ] 能列出 callback 的输入、输出、调用时机、次数、异常和副作用合同。
- [ ] 能说明 dispatch 查表的异常范围为什么应尽量窄。
- [ ] 能说明 pipeline 中 None 返回、空步骤及中途失败的行为。

### 19.2 lambda 与 closure

- [ ] 能说明 lambda 与 def 的共同函数语义，以及单表达式与元数据差异。
- [ ] 能给出 lambda 有副作用的例子。
- [ ] 能区分 free variable、enclosing binding 和被引用对象。
- [ ] 不把 closure 说成值快照、深复制或整个 frame 的复制。
- [ ] 能解释同次工厂调用的共享 binding 和不同调用的独立 binding。
- [ ] 能构造“两个独立 binding 指向同一可变对象”的例子。
- [ ] 能区分 append、槽赋值、普通赋值及增强赋值的作用域要求。
- [ ] 能判断何时需要 nonlocal，以及缺少可用外层绑定为什么是语法错误。
- [ ] 能解释循环晚绑定，也能用 def 重现。
- [ ] 能分别画出默认值修复和工厂修复的引用路径。
- [ ] 能比较两种修复最终参数表与覆盖配置的能力。
- [ ] 能说明默认参数保存对象引用，外部 rebinding 与对象 mutation 的结果不同。

### 19.3 函数式工具与递归

- [ ] 能判断 for、列表推导式、map、filter、reduce 的调用与消费时机。
- [ ] 能区分 filter 的筛选结果与输入元素；能解释 filter(None, ...) 的真值范围。
- [ ] 能指出惰性迭代器已消费前缀和耗尽状态。
- [ ] 能解释 map strict 在消费时失败，不自动回滚已执行部分。
- [ ] 能说明 reduce 的初值、空输入和左到右累计。
- [ ] 能给递归写出输入域、base case、recursive step 和 progress measure。
- [ ] 能逐层记录参数、子结果、返回值，不混合各层局部名字。
- [ ] 能发现漏写 return 导致的隐式 None。
- [ ] 能区分每层 result 和共享 accumulator。
- [ ] 能解释无环结构、共享子结构和循环对象图的差别。
- [ ] 能说明路径内环检测与全局去重的业务差异。
- [ ] 能将简单树遍历改成显式栈，并保持原顺序。
- [ ] 能分开数学终止性、实际递归深度和总工作量。
- [ ] 能区分 Python 尾递归、Python-level TCO 与 3.14 tail-call interpreter。

### 19.4 注解、证据与 API

- [ ] 能区分 default-time、call-time、annotation-introspection-time。
- [ ] 能解释首次读取 __annotations__ 的延迟求值与成功后的缓存。
- [ ] 能说明普通调用为什么不自动检查注解。
- [ ] 能预测前向引用在定义、普通调用、过早 VALUE 访问时的不同表现。
- [ ] 能说明 future annotations 的字符串化与默认延迟模型不同。
- [ ] 只在需要时使用 annotationlib，并知道三种格式不等于三种类型验证。
- [ ] 能解释 Callable[[str], str] 和 Callable[..., T] 没有表达的合同信息。
- [ ] 能列出 callable、signature、bind 和真实调用各自的证据边界。
- [ ] 能指出 signature 可能触发注解求值，eval_str=False 不是全面禁执行开关。
- [ ] 能区分查表失败、rule 内部异常、返回合同失败和 observer 失败。
- [ ] 能逐项说明失败前保留的计数、日志和其他副作用。
- [ ] 能判断状态适合保存在闭包还是显式对象中，而不作绝对排名。

## 20. 版本核验来源

以下均为 Python 官方文档，只核验任务范围内的版本敏感点。它们支持语义结论，不支持“原会话实际讲到了哪一小节”的历史判断。正文中的实验和 API 是本次独立重建，未搬用官方文档整段样例。

| 编号 | 官方来源 | 在本文中的有限用途 |
| --- | --- | --- |
| V1 | [What’s new in Python 3.14][V1] | 延迟注解变更；tail-call interpreter 与 Python 函数 TCO 的区别 |
| V2 | [annotationlib（英文）][V2]；[annotationlib（简体中文）][V2zh] | 默认延迟、future 字符串化、三种观察格式及接口边界 |
| V3 | [Data model：Annotations][V3] | 函数注解元数据、访问求值及成功后保存字典 |
| V4 | [Built-in Functions：map][V4] | Python 3.14 strict 参数与长度不匹配行为 |
| V5 | [functools.reduce][V5] | Python 3.14 的 initial 关键字支持 |
| V6 | [inspect.signature / Signature.bind][V6] | annotation_format、签名可用性、绑定检查与默认参数映射 |
| V7 | [Annotations Best Practices][V7] | 3.14 注解内省入口的现代位置；不展开额外类型工程 |

核验日期：2026-09-23。链接指向持续维护的 3.14 系列页面；固定 3.14.5 文档快照未读取。本文实测输出来自 CPython 3.14.5，不能以当前网页页眉版本替换它。

[V1]: https://docs.python.org/3.14/whatsnew/3.14.html
[V2]: https://docs.python.org/3.14/library/annotationlib.html
[V2zh]: https://docs.python.org/zh-cn/3.14/library/annotationlib.html
[V3]: https://docs.python.org/3.14/reference/datamodel.html#annotations
[V4]: https://docs.python.org/3.14/library/functions.html#map
[V5]: https://docs.python.org/3.14/library/functools.html#functools.reduce
[V6]: https://docs.python.org/3.14/library/inspect.html#introspecting-callables-with-the-signature-object
[V7]: https://docs.python.org/3.14/howto/annotations.html
