# 外部知识库来源目录与校验触发路径维护

- 状态：已完成
- 开始日期：2026-12-03
- 完成日期：2026-12-03
- 类型：规则改造、工作流路径维护、外部来源登记
- 关联 Issue：来源登记批次无；后续候选审议另见[Issue #20](https://github.com/ResistanceYX/idea-tree/issues/20)，G21复核记录拆分另见[Issue #18](https://github.com/ResistanceYX/idea-tree/issues/18)
- 起稿云端基线：[8490d99bf6b7f287cca36151761353e67898e4b2](https://github.com/ResistanceYX/idea-tree/commit/8490d99bf6b7f287cca36151761353e67898e4b2)
- 最终云端提交：[7540db6dca9c16ae22cbff8108dffb7307adc965](https://github.com/ResistanceYX/idea-tree/commit/7540db6dca9c16ae22cbff8108dffb7307adc965)
- 最终验证运行：[validate 47068875522](https://github.com/ResistanceYX/idea-tree/actions/runs/47068875522)成功；[Pages 47069097691](https://github.com/ResistanceYX/idea-tree/actions/runs/47069097691)构建与部署均成功

## 1. 背景与目标

仓库已有`EXTERNAL_IMPORT.md`规定外部验尸类、预审类和混合型知识库的候选审议流程，但缺少统一回答“已经发现哪些外部知识库、每个库是什么、许可和质量边界如何”的来源目录。本轮新增根目录`EXTERNAL_KNOWLEDGE_BASES/`，采用一个总索引加一库一文档的结构，首份档案登记Failed Startups India。

本轮只保存来源链接、必要元数据、自制摘要、固定快照和使用边界，不批量导入候选，不复制第三方XLSX、PDF、图表或案例全文，不新增正式节点或占用永久编号。主README增加目录入口，并区分来源登记与候选审议两项职责。

同时修复既有自动流缺口：根目录`EXTERNAL_IMPORT.md`此前未纳入validate工作流paths；若新增目录也不登记，后续只修改这些文档时不会触发校验。本轮把两者加入push与pull request监听，不把根文档误加入Pages公开站数据源。

## 2. 变更范围

- 新增[外部知识库总索引](../../../EXTERNAL_KNOWLEDGE_BASES/README.md)：登记全部已记录知识库，规定一库一文档、最低字段、状态、许可与复制纪律。
- 新增[Failed Startups India来源档案](../../../EXTERNAL_KNOWLEDGE_BASES/failed-startups-india.md)：记录主页、维护方、固定提交、原库自述范围、公开文件形态、来源分层、数据质量限制和后续真实事件重建流。
- 修改[根README](../../../README.md)：在项目运行与维护中增加目录入口，在投稿与外部候选导入小节区分“有哪些来源”与“如何审议候选”。
- 修改[validate工作流](../../../.github/workflows/validate.yml)：push与pull request paths均增加`EXTERNAL_IMPORT.md`和`EXTERNAL_KNOWLEDGE_BASES/**`。
- 新增本篇维护日志。
- `EXTERNAL_IMPORT.md`正文不变，只新纳入工作流监听；Pages工作流不变，外部来源目录不进入公开静态站。
- 未修改`nodes/`、`evidence/`、`non-startup-tech/`、`review_records.yaml`、生成器、测试、站点静态资源、公开JSON或正式节点判断性内容。
- `INDEX.md`与`REVIEW.md`只执行生成和一致性检查，内容应保持基线不变；`_site/`是本地验证产物，不进入上传包。

另对本地《idea-tree AI可见性引用锚点执行包》形成独立审订稿。该文件不进入本次仓库更新包：homepage、README AI引用块、Release、CITATION.cff、llms.txt陈旧锚点和首页JSON-LD均属于后续独立工作，不在本篇冒充已实施。

## 3. 首份来源档案的实际核验

首份档案选择GitHub仓库`Ojas-04Panse/failed-startups-india`，原README自称“Startup Postmortem: India Edition”，分析印度2011—2024年失败创业公司。登记时固定到`main`提交`091803c58763b3a0ae529b6b0fa744de19156161`，提交时间为2025-07-06。

公开根目录包含README、`failed_startup_db.xlsx`和`GRAPHS.pdf`。仓库元数据未声明许可证，根目录文件列表未见LICENSE，因此档案只允许保留链接、必要元数据和自制摘要，明确禁止把公开可读取误写成可按本项目CC BY-SA 4.0批量复制或再发布。

原README列举StartupTalky、Inc42、Crunchbase、YourStory和Tracxn。登记稿没有把这些名字当作逐条独立证据，也没有继承原库的死因、数量或比例。原README中的行业、年份和死因百分比看起来使用不同分母，已作为数据质量风险记录；后续如实际审议，必须回到固定快照和原始条目重新计算、补证。

本次没有创建候选清单Issue。只有主编以后决定实际处理该库时，才按`EXTERNAL_IMPORT.md`建立验尸候选清单，逐条核对真实实施、停止、失败或转向事件，并记录查重、补证、人工结论和去向。

## 4. 实施与本地验证流程

1. 从上述云端main固定ZIP建立工作副本，确认正式区为58个节点、317条主死法，外部导入制度和维护日志结构以云端为准。
2. 新增总索引和首份单库档案；根README增加一个维护入口，并改写外部候选导入段落的职责说明。
3. validate工作流两处paths均加入外部导入文档与来源目录，YAML解析通过，两个新增路径各出现两次，没有只改push而漏掉PR。
4. 标准节点校验为58个节点、317条主死法、437个不同原始链接、994次链接出现、0个错误和22个既有警告；100项单元测试全部通过。
5. INDEX与REVIEW生成及`--check`通过，静态站成功生成58个节点。正式节点、主死法和既有警告数量均未因文档登记改变。
6. 对根README、总索引和首份档案的所有相对Markdown链接执行本地存在性与路径安全检查，结果无缺失、无越界。
7. 检查本地公开站输出，不含外部知识库目录、首份档案或第三方XLSX／PDF。来源目录仍会在GitHub仓库公开，但不成为静态站节点数据或搜索内容。

## 5. 问题、根因与处理

### 5.1 原库工作簿读取出现SSL连接错误

- 现象：尝试只读核对工作簿结构时，`raw.githubusercontent.com`连接出现SSL EOF。
- 处理：不关闭SSL验证，不据此判仓库、文件或链接失效，也不为了补全档案复制数据库。首份档案只记录已通过GitHub元数据确认的文件名称、固定快照和未逐条核验边界。
- 验证：仓库元数据、README和固定提交仍可核对；工作簿内容未被当作已审查事实。

### 5.2 原库汇总比例不能直接继承

- 现象：README不同分组的样本比例看起来对应不同总分母。
- 根因：当前只有原库汇总文本，未完成逐条数据审计，不能确定是分母口径不同、数据版本变化还是文本错误。
- 处理：档案只标记风险，不擅自给出“正确总数”或修正比例；任何后续统计须从固定快照重算并说明口径。

### 5.3 README先上传会造成短暂缺文件

- 现象：根README新增目录链接后，如果先单独上传README，校验会在新目录尚未存在时报告本地链接不存在。
- 处理：交付时把新目录两份文档列为第一批，再上传README、工作流和维护日志；不通过删除有效链接规避校验。
- 验证：最终完整工作副本的全部相对链接通过检查；实际云端运行结果见第7节，本地检查没有替代云端验收。

## 6. 云端验收结论与边界

- 主编已完成来源目录、首份档案、README入口、validate路径和本篇起稿日志上传，两个Web上传占位文件均已删除；最终目录收尾提交为`7540db6dca9c16ae22cbff8108dffb7307adc965`。
- 两份外部知识库文档及本篇起稿日志与本地已验证版本逐字节一致。当前根README与validate工作流还包含后续AI可见性批次的改动，这是同一文件的合理后续演进，不是本批上传差异。
- 首份档案是来源登记，不是对原库质量、许可证或死因结论的认可，也不是任何案例已经进入正式节点。本轮没有修改节点判断，没有复制第三方数据库、XLSX、PDF或案例全文。
- 第3节“本次没有创建候选清单Issue”是来源登记批次的历史陈述；后续已另行创建[Issue #20](https://github.com/ResistanceYX/idea-tree/issues/20)，登记固定快照45条候选。Issue开启只启动审议，不代表45条候选已入库或已完成逐条核验。
- 22个证据警告均为既有独立工作，本轮没有为清零警告换链、删证据或调整置信度。
- 外部知识库目录不进入正式节点统计、INDEX、REVIEW、公开JSON、科技树或公开站搜索；GitHub仓库中的登记文档本身仍属公开内容，不能写入私人材料。

## 7. 实际上传、占位清理与运行记录

| 顺序 | 云端提交 | 实际操作与验收 |
|---|---|---|
| 1 | [142b4f94ad9bc9d86b64947e75c21beb818e08ff](https://github.com/ResistanceYX/idea-tree/commit/142b4f94ad9bc9d86b64947e75c21beb818e08ff) | 通过GitHub Web创建`EXTERNAL_KNOWLEDGE_BASES/001`占位文件，以建立新目录；该文件不是来源档案，也不属于最终内容。 |
| 2 | [45dedc33accc34e0e1023394b5ac9a735ebe0e5c](https://github.com/ResistanceYX/idea-tree/commit/45dedc33accc34e0e1023394b5ac9a735ebe0e5c) | 上传外部知识库总索引和Failed Startups India来源档案。 |
| 3 | [3369917f2279be6d0bc52d7662abb6835fb1d455](https://github.com/ResistanceYX/idea-tree/commit/3369917f2279be6d0bc52d7662abb6835fb1d455) | 删除`EXTERNAL_KNOWLEDGE_BASES/001`，目录只保留两份真实文档。 |
| 4 | [09fa8b573b1024cce6da82359487c81547601919](https://github.com/ResistanceYX/idea-tree/commit/09fa8b573b1024cce6da82359487c81547601919) | 上传根README入口与职责说明；[validate 47068788395](https://github.com/ResistanceYX/idea-tree/actions/runs/47068788395)和[Pages 47068788347](https://github.com/ResistanceYX/idea-tree/actions/runs/47068788347)均成功，第5.3节预先担心的缺文件失败没有在完整上传后的该次运行中发生。 |
| 5 | [ed8006197352da952e577e4743a3c336d9507393](https://github.com/ResistanceYX/idea-tree/commit/ed8006197352da952e577e4743a3c336d9507393) | 上传validate工作流路径维护；[validate 47068875522](https://github.com/ResistanceYX/idea-tree/actions/runs/47068875522)成功，结构校验、测试、索引与复核清单同步作业通过。 |
| 6 | [2398669f333b49e99880a9527f7ed87d753b337e](https://github.com/ResistanceYX/idea-tree/commit/2398669f333b49e99880a9527f7ed87d753b337e) | 通过GitHub Web创建`MAINTENANCE/2026/12/001`占位文件，以建立12月维护目录；[Pages 47068999702](https://github.com/ResistanceYX/idea-tree/actions/runs/47068999702)成功。 |
| 7 | [58e912b271fc3b13d412961103f03e50b09b00b9](https://github.com/ResistanceYX/idea-tree/commit/58e912b271fc3b13d412961103f03e50b09b00b9) | 上传本篇起稿维护日志；[Pages 47069043340](https://github.com/ResistanceYX/idea-tree/actions/runs/47069043340)成功。 |
| 8 | [7540db6dca9c16ae22cbff8108dffb7307adc965](https://github.com/ResistanceYX/idea-tree/commit/7540db6dca9c16ae22cbff8108dffb7307adc965) | 删除`MAINTENANCE/2026/12/001`；[Pages 47069097691](https://github.com/ResistanceYX/idea-tree/actions/runs/47069097691)的“校验并生成静态站”和“部署到GitHub Pages”均成功，完成本批公开维护页部署。 |

本批已保存的上述Actions运行均为成功，没有可据实补写的失败运行。两组`001`只是Web界面建目录的临时占位及清理历史，不能写成正式文档、维护事件或节点，也不能因最终删除而从提交历史中抹去。

## 8. 最终云端与公开产物复核

1. 云端总索引、Failed Startups India来源档案和本篇起稿日志均与本地一致；最终树中不存在两个`001`占位文件。
2. validate工作流已在push与pull request paths中监听`EXTERNAL_IMPORT.md`和`EXTERNAL_KNOWLEDGE_BASES/**`，本批实际运行成功。后续AI可见性批次又在Pages paths中加入两个会影响llms.txt的具体入口文件，属于后续独立维护，不改写本批“Pages工作流不变”的历史范围。
3. 公开维护页已出现“外部知识库来源目录与校验触发路径维护”事件；外部知识库正文、第三方XLSX／PDF和数据库副本未进入公开静态站节点数据或搜索内容。
4. 后续[Issue #20](https://github.com/ResistanceYX/idea-tree/issues/20)使用固定提交`091803c58763b3a0ae529b6b0fa744de19156161`、工作簿`failed_startup_db.xlsx`及工作表`fail_startup -1`登记45条候选，保留查重、真实事件重建、独立补证、人工结论与最终去向字段；不得把原库分类、标题或汇总比例直接继承为本项目结论。
5. 本篇第6—9节是云端验收后的收尾记录，其自身仍须由主编上传后再复核公开维护页；当前“已完成”指来源目录原定的实施、部署和验收范围，不指候选审议已经完成。

## 9. 后续事项

1. 后续新增外部知识库时，总索引与单库文档同批更新，动态状态标明核查日期；实际处理候选前另建或沿用边界清楚的固定范围清单Issue。
2. Issue #20的45条候选须逐条记录查重、证据、许可／隐私、人工结论与去向；未入库项写明理由，已入库项在云端及公开站验收后回填正式节点链接，不为关闭清单而批量取号。
3. AI可见性引用锚点任务已在后续独立批次实施并验收，详见[AI可见性维护日志](2026-12-03-ai-visibility-citation-anchors.md)；该后续事实不追溯性地扩大本批原始变更范围。
