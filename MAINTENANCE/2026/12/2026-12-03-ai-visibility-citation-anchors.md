# AI可见性引用锚点、CITATION与首页结构化数据维护

- 状态：进行中
- 开始日期：2026-12-03
- 完成日期：未完成
- 类型：代码变更、工作流路径维护、引用元数据、站点结构化数据
- 关联 Issue：无；依据主编确认的本地《idea-tree AI可见性引用锚点执行包》审订稿实施
- 起稿云端基线：[7540db6dca9c16ae22cbff8108dffb7307adc965](https://github.com/ResistanceYX/idea-tree/commit/7540db6dca9c16ae22cbff8108dffb7307adc965)
- 最终云端提交：未上传
- 最终验证运行：未运行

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

## 5. 当前结论与边界

- 本地实施、结构检查、完整测试、真实产物检查和浏览器回归均已完成；由于尚未上传，状态保持“进行中”，最终提交、Actions、Pages和公开站结论留待云端证据。
- GitHub About homepage仍未设置，v0.1.0 Tag／Release仍未创建，“Cite this repository”是否出现未验收；这些不得由本地CITATION文件替代。
- 节点判定、复活状态、置信度、死因保质期、主死法统计和既有22个证据警告均未改变。
- 本轮只改善公开发现与引用链路，不保证搜索引擎或大模型收录、排名、引用，也不将Release解释为商业闭环、外部采用或节点质量认证。

## 6. 后续事项

1. 主编将生成器与对应测试作为同一逻辑变更上传，避免新旧代码／测试分次提交造成中间失败；完整文件上传后核对main内容与本篇实际变更范围。
2. 在GitHub仓库About中把homepage设为`https://resistanceyx.github.io/idea-tree/`，再读取仓库API复核字段。
3. 等包含CITATION.cff的最终提交通过validate与Pages后，再创建v0.1.0 Tag和Release；若不在2026-12-03发布，先按真实日期修改CITATION并重新验证。
4. Release正文只写“首个可引用版本”及执行包约定的规模口径、永久编号引用和第三方许可边界，不写未取得的DOI或收录效果。
5. 云端复核首页与节点页JSON-LD、llms.txt现行锚点、外部文档链接、三份公开JSON、sitemap、robots、About homepage、Release／Tag指向及GitHub引用入口；界面延迟时保留文件与API证据，不伪称即时生效。
6. 云端验收完成后补写最终提交、运行编号、完成日期和真实公开站结果，再将本篇状态改为已完成；若只完成部分范围，按实际证据标记部分完成。
