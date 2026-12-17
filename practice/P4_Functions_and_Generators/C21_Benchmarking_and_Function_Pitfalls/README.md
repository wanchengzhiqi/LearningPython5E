# C21 可重复基准、函数陷阱与 P4 收束

本目录属于 `P4_Functions_and_Generators / C21_Benchmarking_and_Function_Pitfalls`。
唯一课程范围与节奏权威是 [C21 启动模板](../../../docs/C21_BENCHMARKING_AND_FUNCTION_PITFALLS_STARTUP_TEMPLATE.md)。

## 角色、依据与准备状态

- 章节角色：**PART closer**。启动模板、[路线图第 6 节及 6.6](../../../docs/PYTHON_LEARNING_ROADMAP.md)
  与 [C20 收束账本](../C20_Comprehensions_Revisited_and_Generators/README.md) 一致：
  C16 是 opener，C17—C20 是 normal，C21 承担基准、函数陷阱、P4 综合复核和下一 PART 交接。
- 校准材料：[学习画像](../../../notes/Python_Learning_Profile.md)、
  [P4 笔记第 22 节](../../../notes/P4_Functions_and_Generators.md)、
  [C20 最终批改区](../C20_Comprehensions_Revisited_and_Generators/stage_quiz_comprehensions_revisited_and_generators.md)。
  C20 保持 closed、100/100；没有活跃主干误解，基准测量是新目标。
- 2026-11-02 当前游标：preparation 已完成并验证；正式主线尚未开始，等待用户要求进入。
- 本次入场时 C21 目录不存在；只新增本 README 与五个独立正式编号脚本。
  工件成功运行不是学习者掌握证据，不提前更新画像或写阶段末结论。
- 当前没有已排期 pre-quiz capstone；05 是有限综合实验，不追认为项目。
  路线图中的“可组合函数管线 + 可复现实验/基准报告”仍为候选。
- 关卡：`preparation -> mainline -> quiz_authoring -> quiz_answering ->
  quiz_review -> stage_note -> final_closeout -> closed`。P4 尚未关闭。
  全局画像/路线的 C21 冷启动文字是 2026-10-30 交接快照；本次准备游标以本 README 为准。

## 有限主线地图与文件职责

以下是模板必学核心的工件映射；五个编号不限定主线必须讲五次。
正式教学时先给出有限地图，再从第一个实质步骤推进。

| 文件 | 目标与证据 |
| --- | --- |
| [01 工作负载与消费合同](01_workload_contract_and_consumption.py) | 完整导出、创建/首项/完整消费、结果与所有权、失败前交付；先确认任务等价 |
| [02 计时、次数与单位](02_timers_number_repeat_and_units.py) | perf_counter、timeit/timeit.repeat、number/repeat、原始秒数、每完整调用微秒、代表值和环境 |
| [03 可重复状态与测量边界](03_repeatable_state_and_measurement_boundaries.py) | 每批 setup 与每调用新状态、耗尽上游、累积状态、热身、输入复制与日志的额外合同 |
| [04 函数陷阱语义复核](04_function_pitfalls_semantic_regressions.py) | 可变默认值、晚绑定、递归限制、生成器复用、注解与显式检查、抽象的配置成本 |
| [05 P4 合同复核与报告](05_p4_contract_review_and_benchmark_report.py) | 三种完整列表方案、先验证再计时、独立字面预期、所有权/失败边界、结构化 JSON 实验报告 |

必学核心依次是：合同先于计时 → 测量边界 → 状态、次数与单位 →
有限函数陷阱复核 → 有条件的小型比较 → P4 综合证据整理。
C16—C20 已稳定的桥接内容压缩，新增的测量边界与状态污染充分展开。
P4 closer 的综合测验、笔记、成果审计和下一 PART 交接属于后续关卡。

**必要补救**只针对实际出现的核心误解，目前不预设新的补考。
**可选拓展**包括 cProfile 入口；完整统计推断、专用基准框架、解释器深层优化、
系统内存分析、并发/异步、装饰器系统、通用性能平台与完整模块/包教学均不增加完成分母。
不提前开始 P5，也不在 preparation 生成考卷或下一章模板。

## 运行方式

在仓库根目录 PowerShell 执行。明确调用项目解释器，不依赖裸 `python`。
脚本均自包含、只依赖标准库，不导入相邻编号脚本；无网络、文件数据、GUI 或数据库依赖。

~~~powershell
$chapterPath = 'practice\P4_Functions_and_Generators\C21_Benchmarking_and_Function_Pitfalls'
$taskPython = '.\.venv-py314\Scripts\python.exe'
$chapterScripts = @(
    '01_workload_contract_and_consumption.py'
    '02_timers_number_repeat_and_units.py'
    '03_repeatable_state_and_measurement_boundaries.py'
    '04_function_pitfalls_semantic_regressions.py'
    '05_p4_contract_review_and_benchmark_report.py'
)
$chapterFiles = @($chapterScripts | ForEach-Object { Join-Path $chapterPath $_ })
& $taskPython -X utf8 -c "import sys; print(sys.version); print(sys.executable)"
& $taskPython -X utf8 -m py_compile @chapterFiles
if ($LASTEXITCODE -ne 0) { throw 'C21 compile failed' }
foreach ($chapterFile in $chapterFiles) {
    & $taskPython -B -X utf8 $chapterFile
    if ($LASTEXITCODE -ne 0) { throw "C21 run failed: $chapterFile" }
}
~~~

只跑第一组时：

~~~powershell
& '.\.venv-py314\Scripts\python.exe' -B -X utf8 'practice\P4_Functions_and_Generators\C21_Benchmarking_and_Function_Pitfalls\01_workload_contract_and_consumption.py'
~~~

01—04 以 `OK:` 行结束；05 的 stdout 是单个 JSON，其 `status` 为 OK，
可以直接查看或由调用方解析。脚本不会自动创建报告文件。
请保留正常断言模式，不使用 `-O`。py_compile 会生成本章忽略的
`__pycache__`；实验运行本身只使用合成内存数据与 stdout。

## 测量合同与阅读结果

| 组 | 输入和固定次数 | 计入与排除 |
| --- | --- | --- |
| 01 / 04 | 小型语义示例，无性能测量 | 事件、身份与异常用于正确性；不从轨迹得出速度结论 |
| 02 | 200 条；number=200、repeat=5、热身3次；另有一次 timeit(number) | 计入遍历、strip、创建/丢弃输出、调用与循环；源 tuple、核验、热身、打印在外 |
| 03 | 160 条；number=100、repeat=4、每方案热身2次 | 每调用新建输出；复制版另计输入浅拷贝，日志版另计内存事件；两者承担额外任务 |
| 05 | 256 条输入/204 条输出；number=100、repeat=5、每方案热身2次 | 计入逐行检查、规范化、过滤、tags 浅拷贝、完整消费、输出创建/丢弃和调用；源构建、基线复制、核验、热身、JSON/打印在外 |

- 02/03/05 输出 sys.version、sys.executable、平台、输入规模、次数、原始重复秒数
  和每完整调用微秒。每批总秒数除以 number，不能再除以 repeat；一次调用处理整份输入。
- 最小值是这批观测的低端，median 是各批平均调用耗时的中位数；
  二者均不表示逐次延迟分布、统计显著性或普遍性能保证。保留全部原始重复值。
- 02 的手动 perf_counter 循环保留进入时 GC 策略；timeit 默认暂时关闭循环垃圾收集，
  计时后恢复。二者的测量框架不同，不据此比较“哪个计时器更快”。
- 03 的 setup 反例只保存消费数量，计时值刻意不用作性能证据；
  setup 每批一次，新包装也不会重置同一耗尽上游。语义日志与正式计时分开。
- 热身使用独立调用所需的新状态；源数据只读复用。少量热身不保证达到稳态，
  固定测量顺序、短批次、系统负载和环境变化仍可能影响结果。
- 03 的内存事件不等于真实控制台/磁盘日志；没有把打印混入算法计时。
  复制、状态重建与日志是否属于需求，要先写合同，再解释其成本。

05 的具体合同：普通字典含字符串 key/text 和字符串列表 tags；
先检查所有字段，key 去边缘空白并 casefold，text 去边缘空白，过滤空 text，
保序且保留重复 key。缺字段 KeyError、错类型 TypeError，包括空 text 行的错 tags。
三种公开方案均完整消费后才返回新 list、新 dict 和新 tags 列表，输入不变。
tags 元素为不可变字符串，浅拷贝足以支持这里的隔离边界，不泛化为任意深快照。
共同规范化函数计入全部方案，比较的是三种组装方式的整体调用，不是纯语法耗时。
内部生成器与公开 list API 的启动/失败交付不同；外部迭代器的副作用不承诺回滚。

04 的递归实验使用小输入和显式预算8，观测但不修改解释器 recursionlimit。
它触发的 ValueError 是自定义预算合同，不冒充实际 RecursionError 测量；
终止性、解释器深度限制与工程输入预算保持区分，不做深递归压测。

接口依据：[Python 3.14 timeit](https://docs.python.org/3.14/library/timeit.html)
与 [perf_counter](https://docs.python.org/3.14/library/time.html#time.perf_counter)；
实际验证以本机解释器输出为准。

## 验证记录与未证明事项

验证日期：2026-11-02；项目解释器实际为 CPython 3.14.5，
路径为仓库内的 .venv-py314/Scripts/python.exe。

- 五个编号脚本全部通过 py_compile，并各完成一次统一代表运行，退出码均为 0。
- 01—04 的结果、状态、身份和预期异常断言通过；没有速度排名断言。
- 02/03 的原始批次个数、有限非负秒数与每完整调用微秒换算通过核验。
- 05 输出可解析的单个 JSON：3 个方案，各 5 个原始重复值；
  256 条输入得到 204 条输出，报告结构、正确性状态及单位换算检查通过。
- README 的标题、围栏配对、所有本地链接、五文件映射，以及六文件的 UTF-8、
  结尾换行和行末空白检查通过；01—04 另经独立静态语义审查。
- 验证仅使用这些正式脚本和明确列出的只读权威材料；不操作 tests/，
  不运行真实项目，不做长压测、不安装依赖。

不证明任意输入/第三方迭代器的完整合同、生产吞吐、真实数据库或 GUI 性能、
内存占用、统计显著性、冷启动表现或不同机器上的速度排序。
没有性能排名断言；准备成功不证明学习者掌握，也不关闭 C21 或 P4。

## 工程背景与下一原子动作

`projects/P3_Statements_and_Syntax/prompt_template_manager/` 只保留为后续可用的静态背景；
本轮五组目标由合成数据覆盖，没有导入或执行它，没有运行 GUI/CLI/self-check、
连接 SQLite/CRUD、读取或计时真实业务数据，不要求改造项目。

下一原子动作：用户要求进入正式主线后，先呈现必学核心/必要补救/可选拓展有限地图，
随即讲授“先固定工作负载合同与消费范围”的第一个实质步骤，以 01 为运行锚点。
当前没有待回答或待收束的选答题；本轮在 preparation 验证后停止，不开始教学。

核心与必要补救完成后，默认进入阶段测验；只有后续明确授权并持久协调关卡，
才插入 capstone。评分稳定后更新画像、整理 P4 阶段笔记并执行最终收束；
届时核对 P4 成果和项目实际排期，再确认下一 PART 的直接入口与唯一模板。

本轮编辑仅限本目录六份学习文件，保留既有学习记录和无关 dirty worktree，
不操作 tests/ 或 Git 索引，不修改全局配置，不更新用户级 Codex memory。
编辑使用 Base64 → 项目 .venv-py314 Python subprocess → 官方本地 patch engine。
