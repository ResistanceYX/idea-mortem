# AI可见性引用锚点、CITATION与首页结构化数据维护

- 状态：已完成
- 开始日期：2026-12-03
- 完成日期：2026-12-03
- 类型：代码变更、工作流路径维护、引用元数据、站点结构化数据
- 关联 Issue：无；依据主编确认的本地《idea-tree AI可见性引用锚点执行包》审订稿实施
- 起稿云端基线：[7540db6dca9c16ae22cbff8108dffb7307adc965](https://github.com/ResistanceYX/idea-tree/commit/7540db6dca9c16ae22cbff8108dffb7307adc965)
- 最终云端提交：[77019d5b3207203af2a55c4b0405595279183015](https://github.com/ResistanceYX/idea-tree/commit/77019d5b3207203af2a55c4b0405595279183015)
- 最终验证运行：[validate 47082837503](https://github.com/ResistanceYX/idea-tree/actions/runs/47082837503)成功；[Pages 47082094937](https://github.com/ResistanceYX/idea-tree/actions/runs/47082094937)构建与部署均成功
- 可引用版本：[v0.1.0](https://github.com/ResistanceYX/idea-tree/releases/tag/v0.1.0)

## 1. 背景与目标

本轮把仓库、公开站与可引用版本之间的发现链路补齐，范围对应执行包任务0、2、3、4：修复llms.txt中硬编码的分类法v1.2旧锚点；在README增加AI／检索器入口与单节点引用格式；新增根目录CITATION.cff及最小自动校验；为首页生成整站级CollectionPage JSON-LD。GitHub About homepage与v0.1.0 Release必须在主编上传后另行设置和复核，不在本地预写完成。

起稿时云端已存在`EXTERNAL_IMPORT.md`和`EXTERNAL_KNOWLEDGE_BASES/README.md`，因此README与llms.txt可以保留这两个真实入口。链接只指向本项目自制规则、元数据与摘要，不把第三方证据、外部知识库数据或全文重新授权为CC BY-SA 4.0。

本轮不改动任何正式节点的判断性内容，不保证搜索收录、排名或AI引用，也不虚构DOI、外部采用或Release状态。

## 2. 变更范围

- 修改[根README](../../../README.md)：新增“对 AI／检索器”完整块，列出canonical、全量节点数据、sitemap、llms.txt、科技树、维护日志、外部文档和仓库入口，并加入永久编号引用示例及第三方许可边界。
- 新增[CITATION.cff](../../../CITATION.cff)：登记v0.1.0、ResistanceYX、仓库与公开站URL、CC-BY-SA-4.0及发布日期；未填写DOI或机构affiliation。
- 新增[引用元数据校验器](../../../scripts/validate_citation.py)：只依赖现有PyYAML，检查YAML解析、必填字段、作者、关键词、v0.1.0版本约定、真实ISO日期、许可证及两个公开URL。
- 修改[静态站生成器](../../../scripts/generate_site.py)：从README实际二级标题动态推导分类法锚点，无法唯一识别时退化为README链接；按外部文档实际存在性生成对应llms.txt入口；首页新增CollectionPage＋mainEntity ItemList。
- 修改[静态站测试](../../../tests/test_generate_site.py)并新增[引用校验测试](../../../tests/test_validate_citation.py)：覆盖标题版本变化、外部文档增删、首页与节点页JSON-LD数量、永久编号排序、真实日期、私有／储备／外部内容排除、脚本闭合与Unicode转义，以及CITATION错误日期、版本、URL和YAML异常。
- 修改[validate工作流](../../../.github/workflows/validate.yml)：push与pull request paths均加入CITATION.cff和校验器，并增加独立校验步骤。
- 修改[Pages工作流](../../../.github/workflows/pages.yml)：两处paths均加入`EXTERNAL_IMPORT.md`与`EXTERNAL_KNOWLEDGE_BASES/README.md`。这是因为llms.txt链接现在取决于两个入口文档是否存在；文档增删必须触发重建，仍不把其正文复制进公开站。
- 新增本篇维护日志。
- 未修改`nodes/`、`evidence/`、`non-startup-tech/`、`review_records.yaml`、站点CSS／JavaScript、INDEX或REVIEW的实质内容；`_site/`只作为本地生成物，不进入上传包。

首页ItemList仅来自正式`nodes/*.yaml`，按永久编号稳定排序并连续生成position。`dateModified`取全部正式节点审核日期与最新复核后日期中的最晚者，不使用构建日；没有真实日期时省略。节点页既有Article JSON-LD保持独立，不使用FAQPage或hasPart ItemList。

## 3. 实施与本地验证流程

1. 从上述云端main固定ZIP起稿，确认当前为58个正式节点；GitHub仓库homepage仍为空，Release与Tag均无，根目录尚无CITATION.cff，外部知识库两个入口文档已真实入库。
2. 完成生成器、README、CITATION、校验器、两个工作流和测试改造。标准节点校验结果为58个节点、317条主死法、437个不同原始链接、994次链接出现、0个错误和22个既有警告；未为清零警告改动证据。
3. 全部108项单元测试通过。INDEX与REVIEW生成及`--check`均通过，内容与起稿云端固定基线逐字节一致；正式节点YAML和`review_records.yaml`也与基线逐字节一致。
4. CITATION独立校验通过；静态站成功生成58个节点。实际产物检查确认：首页有且仅有1个CollectionPage JSON-LD，ItemList为58项、position为1—58；58个节点页仍各有1个Article JSON-LD，其他公开HTML没有额外JSON-LD。
5. 首页`dateModified`为2026-12-02，来自真实审核／复核日期而非本次构建日。首项为大肥鱼赛博墓地，末项为工农业应用数学问题求解与反馈Agent；储备区、外部知识库、维护日志和私有附件未进入ItemList。
6. 生成后的llms.txt指向`README.md#死法分类法-v13`，不再保留v1.2旧片段，并包含外部知识库目录与外部候选导入规则；三份公开JSON、sitemap.xml、robots.txt、canonical、OG和describedby均未回归。
7. 浏览器回归覆盖1440px桌面与390px手机：两端无横向溢出；“高考”搜索只显示0002；四种排序均与数据规则一致；科技树完整列表为58项且画布存在；节点打印样式隐藏顶部导航并退化为单栏；浏览器控制台与页面错误均为0。手机端更多筛选保持默认折叠。

## 4. 问题、根因与处理

### 4.1 分类法锚点硬编码导致版本升级后失效

- 现象：原生成器把`README.md#死法分类法-v12`写死，README现行标题已为v1.3。
- 根因：公开发现文件没有从内容源读取标题，单靠人工记住版本升级时同步修改。
- 修复：生成时读取唯一的`## 死法分类法 …`标题，按当前标题推导锚点；无法可靠识别时退化为README本身。测试使用v9.4验证版本变化，而不是只断言当前v1.3。
- 验证：真实产物使用v1.3锚点，版本变化与旧锚点消失均有自动测试。

### 4.2 外部文档存在性成为Pages重建依赖

- 现象：llms.txt新增“文件存在才生成链接”的规则后，如果只修改validate paths，外部入口文档增删不会触发Pages重建。
- 根因：文档不直接进入公开站，但其存在性已经影响公开llms.txt。
- 修复：Pages两处paths仅加入两个实际入口文件，不监听或复制整个第三方资料集合；新增、删除入口时重新生成，避免留下旧链接。
- 验证：测试分别构建有、无外部文档的仓库，确认链接随真实文件增删；本地输出不含外部文档正文或数据库副本。

### 4.3 新增排序测试的示例实现登记仍指向旧节点

- 现象：定向测试首次运行时，测试仓库的IMPLEMENTATIONS.md仍指向`0001-alpha`，而新用例为验证编号排序把0001设为zeta，构建按既有规则拒绝不存在的实现对应节点。
- 处理：只修正测试夹具中的实现登记为`0001-zeta`，不放宽生产校验。修正后定向测试、完整108项测试和真实58节点构建均通过。

### 4.4 Release日期与Tag不能脱离真实发布

- `CITATION.cff`当前写入`date-released: 2026-12-03`，只适用于本日实际创建v0.1.0 Release。若发布推迟，必须在发布前把该字段改为真实日期，重新运行校验，并让Tag指向包含该最终CITATION的已验证提交。
- 本地校验只能保证文件符合本批v0.1.0约定，不能证明Release已经存在。最终还须比对Release、Tag、提交和CITATION版本／日期。

## 5. 云端验收结论与边界

- 主编已完成本批文件上传、GitHub About homepage设置和v0.1.0 Release创建。九个实施文件与本地已验证版本逐字节一致；最终main为`77019d5b3207203af2a55c4b0405595279183015`，根目录CITATION.cff已真实存在。
- 最终validate运行成功，最后一个会触发Pages的提交已完成构建与部署，公开站抽样结果符合本地产物。分批上传的中间失败保留下节，不用最终成功覆盖历史。
- 节点判定、复活状态、置信度、死因保质期、58个正式节点、317条主死法和既有22个证据警告均未因本轮改变。
- 本轮只改善公开发现与引用链路，不保证搜索引擎或大模型收录、排名、引用，也不将Release解释为商业闭环、外部采用或节点质量认证。

## 6. 实际上传、中间失败与恢复

| 顺序 | 云端提交 | 实际内容 | Actions结果与处理 |
|---|---|---|---|
| 1 | [2ae808ed5949e1030dfa9ea0a6cc4a5caee6b5f1](https://github.com/ResistanceYX/idea-tree/commit/2ae808ed5949e1030dfa9ea0a6cc4a5caee6b5f1) | README的AI／检索器引用块 | [validate 47081522164](https://github.com/ResistanceYX/idea-tree/actions/runs/47081522164)与[Pages 47081522205](https://github.com/ResistanceYX/idea-tree/actions/runs/47081522205)均成功。 |
| 2 | [c2d5b3774aa33109de768d00810707ac9596adbc](https://github.com/ResistanceYX/idea-tree/commit/c2d5b3774aa33109de768d00810707ac9596adbc) | validate与Pages工作流路径及CITATION校验步骤 | [validate 47081814570](https://github.com/ResistanceYX/idea-tree/actions/runs/47081814570)在“校验引用元数据”失败，因为校验器与CITATION尚未全部到位；[Pages 47081814823](https://github.com/ResistanceYX/idea-tree/actions/runs/47081814823)成功。没有通过删除校验步骤掩盖中间状态。 |
| 3 | [61b2313f41041183cdc5c25f34eec38831c380ab](https://github.com/ResistanceYX/idea-tree/commit/61b2313f41041183cdc5c25f34eec38831c380ab) | 静态站生成器与引用元数据校验器 | [validate 47081923516](https://github.com/ResistanceYX/idea-tree/actions/runs/47081923516)和[Pages 47081923594](https://github.com/ResistanceYX/idea-tree/actions/runs/47081923594)均在“运行自动化测试”失败，Pages部署为skipped。根因是新生成器已上传而对应测试尚未上传，并非放宽测试即可解决的节点数据问题。 |
| 4 | [e12a0b0557335ccf2b8742b3fef166d774bb197f](https://github.com/ResistanceYX/idea-tree/commit/e12a0b0557335ccf2b8742b3fef166d774bb197f) | 与生成器匹配的站点测试及引用校验测试 | [Pages 47081991689](https://github.com/ResistanceYX/idea-tree/actions/runs/47081991689)恢复成功；[validate 47081992107](https://github.com/ResistanceYX/idea-tree/actions/runs/47081992107)仍在“校验引用元数据”失败，因为CITATION.cff尚未上传。该失败与上一步测试不匹配是不同原因。 |
| 5 | [9bdd10740b7526b3c3b926718621678e92f74ce8](https://github.com/ResistanceYX/idea-tree/commit/9bdd10740b7526b3c3b926718621678e92f74ce8) | 本篇起稿维护日志 | [Pages 47082094937](https://github.com/ResistanceYX/idea-tree/actions/runs/47082094937)的“校验并生成静态站”和“部署到GitHub Pages”均成功，公开站由此获得本批生成器与外部入口改动。 |
| 6 | [77019d5b3207203af2a55c4b0405595279183015](https://github.com/ResistanceYX/idea-tree/commit/77019d5b3207203af2a55c4b0405595279183015) | CITATION.cff | [validate 47082837503](https://github.com/ResistanceYX/idea-tree/actions/runs/47082837503)成功，自动化测试、当前仓库校验和引用元数据校验全部通过；本提交只新增CFF，不在Pages paths中，因此未触发Pages属于既定路径行为，不是漏跑或部署失败。 |

恢复过程是补齐同一生成器对应的测试，再上传CITATION.cff，让既有检查在完整文件集合上通过。中间失败没有被改写成成功，最终validate成功也不反向证明中间提交当时可用。

## 7. Release、仓库入口与公开站最终验收

1. GitHub仓库API的homepage已为`https://resistanceyx.github.io/idea-tree/`，仓库页面已检测到“Cite this repository”。
2. [v0.1.0 Release](https://github.com/ResistanceYX/idea-tree/releases/tag/v0.1.0)发布时间为2026-12-03T10:11:22Z；Tag `v0.1.0`指向`77019d5b3207203af2a55c4b0405595279183015`，与CITATION中的版本及`date-released: 2026-12-03`一致。Release正文明确其只是引用锚点，不代表商业闭环、外部采用、搜索收录或节点质量认证。
3. 公开首页有且仅有一个CollectionPage JSON-LD，`mainEntity` ItemList为58项，position连续，`dateModified`为2026-12-02；`data/nodes.json`同为58项。抽样0001与0058节点页均各有一个Article JSON-LD，未被首页改造回归影响。
4. 公开llms.txt使用`README.md#死法分类法-v13`，包含外部知识库目录与外部候选导入规则；graph.json、search-index.json、sitemap.xml与robots.txt均可获取。公开维护页已包含本篇和外部知识库目录两篇12月起稿日志。
5. 云端与本地逐文件比对覆盖README、CITATION、生成器、引用校验器、两类测试、两个工作流和本篇起稿日志，共九项，全部一致。
6. 复核期间部分GitHub API请求出现未认证限流403；这没有被当作Actions失败、Release不存在或仓库异常。仓库HTML未直接检出`v0.1.0`文本时，以已成功读取的Release与Tag API为证据，没有据此否认真实Release。
7. 上述公开站结果对应最后一个会触发Pages的提交`9bdd1074…`及其成功部署；CITATION与Release位于其后的`77019d5b…`，二者属于仓库与版本引用层，不要求公开站为CFF-only提交重新部署。

## 8. 后续事项

1. 本篇第5—8节是云端验收后的收尾记录；其自身及本轮特别鸣谢追加文本仍须由主编上传，再复核公开维护页与鸣谢页，不把本地收尾文件写成已经上线。
2. 后续修改分类法标题、外部入口文档或正式节点时，继续依赖生成器和既有工作流更新发现文件；若改变CITATION版本或发布日期，必须同步校验器约定并核对新的Tag／Release。
3. Failed Startups India的后续候选审议由[Issue #20](https://github.com/ResistanceYX/idea-tree/issues/20)独立跟踪，Issue开启、Release发布和本轮技术验收均不代表候选已入库。
