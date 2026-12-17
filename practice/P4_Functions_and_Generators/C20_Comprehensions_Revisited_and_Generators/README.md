# C20 生成器函数状态

本目录属于 `P4_Functions_and_Generators / C20_Comprehensions_Revisited_and_Generators`。
唯一课程范围与节奏权威是 [C20 启动模板](../../../docs/C20_COMPREHENSIONS_REVISITED_AND_GENERATORS_STARTUP_TEMPLATE.md)。

## 当前状态

C20 已于 2026-10-30 完成正式主线、测验审批、画像、22.0—22.15 阶段笔记
及最终收束，生命周期为 `closed`；稳定得分 `100 / 100`，能力判断不变。
下方准备记录是历史快照，完成证据与唯一下一章身份以文末账本为准。

## 角色、依据与准备状态（2026-10-02 历史记录）

- 章节角色：`normal`。启动模板、[路线图第 6 节](../../../docs/PYTHON_LEARNING_ROADMAP.md)
  和 [C19 收束账本](../C19_Advanced_Function_Topics/README.md) 一致：
  C16 是 P4 opener，C19 已 closed，C20 承接前置，C21 才是 PART closer。
  本章不打开或关闭 P4；角色不是按编号猜测。
- 校准依据：[学习画像](../../../notes/Python_Learning_Profile.md)、
  [P4 笔记 21.0—21.14](../../../notes/P4_Functions_and_Generators.md)
  和 [C19 最终批改区](../C19_Advanced_Function_Topics/stage_quiz_advanced_function_topics.md)。
  考卷中的 stage_note 游标是批改时的历史快照，C19 最新状态以收束账本为准。
- 2026-10-02：`preparation` 已完成并验证；正式主线尚未开始，等待用户要求进入。
  六个脚本的成功运行只证明学习工件可运行，不构成学习者掌握证据。
- 本轮新增六个独立编号脚本和本 README；没有原有 C20 文件需要覆盖。
- 当前没有已排期 pre-quiz capstone；第 06 组是有限实验，流式管线候选不升级为项目。
- 关卡：`preparation -> mainline -> quiz_authoring -> quiz_answering ->
  quiz_review -> stage_note -> final_closeout -> closed`。

## 有限主线与文件职责

以下六组就是启动模板的必学核心；编号是实验组织方式，不规定每次对话的固定长度。

| 组 | 文件 | 理解目标与观察边界 |
| --- | --- | --- |
| 01 | [函数、对象与启动时点](01_generator_function_object_and_start_timing.py) | 参数求值/匹配、对象创建、首次 next、产出对象身份；无函数体执行不等于无参数效果 |
| 02 | [暂停、恢复与共享](02_yield_resume_local_state_and_shared_objects.py) | yield 后恢复位置、独立局部计数、共享记录、外部重绑；最后一次产出不等于已结束 |
| 03 | [结束、耗尽与重建](03_return_stopiteration_exhaustion_and_recreation.py) | return、自然结束、StopIteration.value、for 的消费、新调用；终止值不是额外产出值 |
| 04 | [表达式与函数对照](04_generator_expression_and_function_semantics.py) | 最左侧 iterable 的即时求值、后续名字读取、参数绑定、作用域、失败时点；相同结果只证明有限等价 |
| 05 | [最小 yield from](05_yield_from_sequential_delegation.py) | 子迭代顺序、空子序列、恢复外层、对象身份和结束；不复制数据、不并发 |
| 06 | [流式与物化管线](06_streaming_materialized_localization_pipeline.py) | 正常、空输入、break 后剩余、共享游标、重新遍历、所有权、异常前效果与赋值边界 |

C14 的 iterable/iterator、推导式和短路消费，以及 C16—C19 的函数/作用域/参数模型
只作短桥接。重点展开本章新增的暂停、恢复、局部状态与跨时点消费。

必要补救仅针对实际暴露的创建/执行混淆、暂停/结束混淆、消费状态误判、
共享引用/深快照混淆，以及异常时点和证据强度问题；目前不预设新的能力缺陷。
可选 `gi_frame`、`send()/throw()/close()`、更深的委托返回值与双向协议
不增加必学分母。异步/并发、完整资源管理和异常专题、性能测量、装饰器系统、
全面静态类型工程与通用流处理框架不在本章必学范围。

## 运行方式

在仓库根目录的 PowerShell 执行；明确使用项目解释器，不依赖裸 `python`。
每个脚本都可以单独运行，不导入其他编号脚本，也不需要第三方依赖。

~~~powershell
$chapterPath = 'practice\P4_Functions_and_Generators\C20_Comprehensions_Revisited_and_Generators'
$taskPython = '.\.venv-py314\Scripts\python.exe'
$chapterScripts = @(
    '01_generator_function_object_and_start_timing.py'
    '02_yield_resume_local_state_and_shared_objects.py'
    '03_return_stopiteration_exhaustion_and_recreation.py'
    '04_generator_expression_and_function_semantics.py'
    '05_yield_from_sequential_delegation.py'
    '06_streaming_materialized_localization_pipeline.py'
)
$chapterFiles = @($chapterScripts | ForEach-Object { Join-Path $chapterPath $_ })
& $taskPython -X utf8 -c "import sys; print(sys.version); print(sys.executable)"
& $taskPython -X utf8 -m py_compile @chapterFiles
if ($LASTEXITCODE -ne 0) { throw 'C20 compile failed' }
foreach ($chapterFile in $chapterFiles) {
    & $taskPython -B -X utf8 $chapterFile
    if ($LASTEXITCODE -ne 0) { throw "C20 run failed: $chapterFile" }
}
~~~

只跑第一组时：

~~~powershell
& '.\.venv-py314\Scripts\python.exe' -B -X utf8 'practice\P4_Functions_and_Generators\C20_Comprehensions_Revisited_and_Generators\01_generator_function_object_and_start_timing.py'
~~~

每组显示分段轨迹与 `OK:` 结尾，断言核对身份、结果或关键事件。
预期异常必须实际发生，否则显式失败；不依赖对象地址、完整错误文本或手动输入。
请保留正常断言模式，不用 `-O` 跳过实验核验。
`py_compile` 会在本章生成忽略的 `__pycache__`；运行脚本本身只使用内存和 stdout。

## 第 06 组的有限合同

- 输入是有限可迭代对象，其元素为普通字典，含字符串 key/text 和列表 tags；
  不做通用模式验证，缺字段等合同外输入不在本实验保证范围。
- 按输入顺序规范化 key、去除 text 两端空白并过滤空 text；不去重、不排序。
  key/text 错型在消费该记录时显式抛 TypeError，异常向调用者传播。
- 每个成功转换产出新字典，tags 刻意保留源列表引用；调用者拥有源数据，
  可以修改共享 tags，但不能把物化误称深复制或独占所有权。
- 流式版本逐项传递，物化版本先收集所有规范化记录，再执行过滤。
  合法输入的最终内容相等；事件顺序、失败前交付与部分效果分别检查。
- 重放时明确选择重新遍历源列表或复用已保存结果；重复消费同一耗尽对象
  不会重放。新管线若仍接收同一上游迭代器，也不会重置上游游标。
- break 留下可继续消费的流；未处理异常传播出生成器后，该次执行终止。
  外部另有引用的上游游标可能仍有尾部，不能与失败生成器混为一谈。
- `result = list(stream)` 失败时不完成该次赋值，但此前消费与事件不会回滚。
  手动收集的 delivered 列表则保留异常前已经交付的项。

## 验证记录与未证明事项

验证环境：2026-10-02，项目 `.venv-py314\Scripts\python.exe`，CPython 3.14.5。

- 六个编号文件均通过 `py_compile`。
- 六个文件均完成代表性运行，退出码为 0，实验断言及预期异常分支通过。
- README 核验 UTF-8、标题、围栏配对、相对链接、六文件映射和有限范围标记；
  新增文件检查结尾换行及行末空白。
- 检查限定在本章及明确列出的只读权威材料，没有操作 `tests/`。

这些证据只覆盖已写明的合成输入与当前解释器，不证明任意业务数据、
第三方迭代器或真实工程的完整合同。未做速度或内存基准；惰性不等于零工作、
一定更快或无条件常量内存，保留的事件日志本身也随消费增长。
用 return 结束生成器，不手工 raise StopIteration 冒充 return。

## 工程背景与准备阶段下一动作（历史记录）

`projects/P3_Statements_and_Syntax/prompt_template_manager/` 可以在后续有需要时
作静态背景。本轮的六组目标由合成记录覆盖，不要求真实项目使用生成器；
没有导入或执行该项目，没有运行 GUI/CLI/self-check 或连接 SQLite/CRUD。
不创建项目、测验、C21 工件或新阶段笔记，不预写能力判断，不更新全局记忆。

下一原子动作：用户要求进入主线后，先呈现上述有限地图，再直接讲授
“生成器函数、生成器对象、产出对象，以及调用创建与首次推进”的第一个实质步骤，
以 01 为运行锚点。当前没有待回答或待收束的选答题。

核心与必要补救完成后，默认 `mainline 100% -> stage quiz`；
只有后续明确授权并持久协调关卡，才插入 capstone。测验审批与稳定评分后
才更新画像，再追加 P4 阶段笔记和执行最终收束。本轮停在准备完成。

## Final Closeout Ledger

- 审计日期：2026-10-30；当前角色：`normal`，P4 仍在进行。
- Lifecycle phase: `closed`（2026-10-30）；逐文件与唯一模板验证完成后进入终态。
  可选 follow-up 不重新打开生命周期，后续只按明确新请求补充。
- 稳定验收：C20 A1—F1 共 `11 / 11` 题审批，`100 / 100`；画像已按最终结论同步。
- 阶段笔记：`notes/P4_Functions_and_Generators.md` 的 22.0—22.15，2026-10-30 已验证。
- 能力判断不变：中级入门前段已经稳固；生成器函数状态与有限流式接口主干达到优秀，能够独立审查、实现和验证小型同步流式数据流程。本次收束不增加学习证据、不重新评分。
- Active-gate：C20 模板未排期 pre-quiz capstone；06、F1 和路线图候选均不追认为项目。可选实体书问答/专题不阻塞关闭。
- 下一章：`P4_Functions_and_Generators / C21_Benchmarking_and_Function_Pitfalls`。
- 正式标题：可重复基准、函数陷阱与 P4 收束；角色：`PART closer`。
- 身份依据：路线图第 6 节的角色表及 6.6 的既定基准/陷阱/P4 综合定位；本轮先补齐正式标题和唯一目标字段，再生成模板。
- 依赖：C14 的迭代/消费与 C16—C20 的函数、作用域、参数、闭包、递归、注解和流式合同。
- 唯一目标：`D:\MySoftwareDownload\PythonPractice\LearningPython5E\docs\C21_BENCHMARKING_AND_FUNCTION_PITFALLS_STARTUP_TEMPLATE.md`。
- Next-template status: `validated`；入场时目标不存在，现有且仅有一份身份一致的模板，结构、范围和协议已通过验证。
- 下一原子动作：另开新会话，使用[唯一 C21 启动模板](../../../docs/C21_BENCHMARKING_AND_FUNCTION_PITFALLS_STARTUP_TEMPLATE.md)执行 preparation。
  本会话没有创建 C21 实验或开始教学；P4 尚未关闭。

下列路径均相对仓库根目录；状态依次使用 pending / audited-unchanged / changed / validated。

| 持久记录 | 状态 | 职责、证据或剩余动作 |
| --- | --- | --- |
| `README.md` | audited-unchanged | P4 仍进行中；仓库级索引不镜像章级状态 |
| `AGENTS.md` | audited-unchanged | 安全、目录、环境与长期工作流均未变化 |
| `docs/README.md` | validated | 唯一 C21 索引、目标存在、链接与 Markdown 通过 |
| `docs/PYTHON_LEARNING_ROADMAP.md` | validated | C20 完成证据与 C21 唯一身份/标题/角色/路径一致；候选未排期 |
| `notes/Python_Learning_Profile.md` | validated | 只同步状态/交接；旧历史、能力判断、矩阵和精修保留检查通过 |
| `notes/P4_Functions_and_Generators.md` | validated | 仅两处状态/交接变化；22.0—22.15 知识与 8 个示例保持原样 |
| `practice/P4_Functions_and_Generators/C20_Comprehensions_Revisited_and_Generators/README.md` | validated | 当前状态、历史标记、账本、链接和围栏均已核验 |
| `docs/C21_BENCHMARKING_AND_FUNCTION_PITFALLS_STARTUP_TEMPLATE.md` | validated | 唯一目标、必需字段、有限五组实验、PART closer 与最新教学协议通过 |
| `docs/C20_COMPREHENSIONS_REVISITED_AND_GENERATORS_STARTUP_TEMPLATE.md` | audited-unchanged | 保留本章历史课程与关卡权威 |
| `docs/PYTHON_ENVIRONMENT_MIGRATION_PLAN.md` | audited-unchanged | 无解释器、IDE、PATH 或启动钩子变更 |
| `projects/P3_Statements_and_Syntax/prompt_template_manager/README.md` | audited-unchanged | 仅静态背景；用法、依赖、架构和限制未变化 |
| `practice/P4_Functions_and_Generators/C20_Comprehensions_Revisited_and_Generators/stage_quiz_comprehensions_revisited_and_generators.md` | audited-unchanged | 原作答、完整批改、稳定 100/100 与画像块保留 |
| 本章六个正式编号 Python 脚本 | audited-unchanged | 无实现变更；已有准备验证和批改运行证据 |

验证证据（2026-10-30，项目 CPython 3.14.5）：

- 六份变更/新增 Markdown 的 UTF-8、标题、结尾换行、行末空白和围栏配对通过；
  索引/章节链接及 scoped git diff --check 通过。
- C21 身份、正式标题、PART closer、唯一目标、必需模板字段和五组有限实验计划
  通过结构检查与独立内容审查；没有创建 C21 practice 目录或启动教学。
- C20 严格考卷验证通过：6 区、11 题、28 个 Python 块编译；逐题及分区分值
  12 + 18 + 16 + 16 + 20 + 18 = 100，所有题 approved，无重新评分。
- 12 个保护文件哈希与入场基线一致，包括原考卷、六脚本、历史 C20 模板、
  根 README、AGENTS、环境计划及相关项目 README。
- 画像只更新局部状态并追加本次收束历史；去掉新增历史、回推授权状态修改后，
  与入场原文一致，旧历史、判断、矩阵与精度表完整保留。
  P4 笔记只有两处状态/交接变化，知识内容和已验证的 8 个 Python 示例未改。
- 模板的一条字面关键词断言与既有同义措辞不符；修正检查器匹配后全部通过，
  未因此改课程、评分、安全规则或绕过编辑链路。

入场 dirty-worktree：P4 笔记、学习画像和 C20 已作答/批改考卷均有未暂存修改。
本轮保留这些内容，只对授权的状态字段做局部更新；不操作索引、不提交、
不清理无关文件、不操作 tests/，不更新用户级 Codex memory。
