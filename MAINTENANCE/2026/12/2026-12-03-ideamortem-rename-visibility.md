# IdeaMortem改名、README与公开可见性元数据维护

- 状态：已完成
- 云端状态：已完成；最终仓库与公开站均使用idea-mortem，最终main及验收记录见第8节
- 开始日期：2026-12-03
- 完成日期：2026-12-03
- 类型：品牌改名、仓库README、静态站元数据、引用元数据、备份默认值与回归测试
- 起稿云端基线：[ba281fa49b658a374c41e28edd72a66f6fdd8047](https://github.com/ResistanceYX/idea-tree/commit/ba281fa49b658a374c41e28edd72a66f6fdd8047)
- 本次slug修正云端基线：[096af81f9f07f0a911eb3fcf01f94dc0afb0d9b7](https://github.com/ResistanceYX/ideamortem/commit/096af81f9f07f0a911eb3fcf01f94dc0afb0d9b7)
- 目标仓库：[ResistanceYX/idea-mortem](https://github.com/ResistanceYX/idea-mortem)
- 目标公开站：https://resistanceyx.github.io/idea-mortem/

## 1. 根因与实施边界

主编于2026-12-02确定使用IdeaMortem。旧名idea-tree较通用，项目名、仓库slug和公开站路径需要形成稳定且一致的引用身份。本轮按“简单实现”执行：统一现行品牌与URL，修改库README和既有生成器，不新增营销字段、关键词门页、FAQPage、复杂SEO配置或排名承诺。

起稿副本直接来自上述固定main，已经包含0059与0060，因此真实基线为60个正式节点、328条主死法，而非此前58节点状态。本轮不改分类法、节点格式、编辑规范或既有Release版本。

## 2. 占用复核与旧名搜索基线

| 日期 | 渠道与条件 | 查询／对象 | 结果与可用边界 |
|---|---|---|---|
| 2026-12-02 | 主编在另一对话中的实测；搜索引擎、地区、设备、是否登录及完整查询词未保留 | 旧名idea-tree；是否使用连字符精确检索未完整记录 | 主编反馈旧名结果进入第六位。因条件不全，只保留为历史线索，不作为可复现排名基线 |
| 2026-12-03 | 本轮公开网页检索接口；具体搜索引擎未披露，未使用主编登录态 | `IdeaMortem`、`IdeaMortem startup`、`IdeaMortem 创业`等 | 未发现同名项目；只支持本轮公开占用复核，不证明商标、域名或全平台可用 |
| 2026-12-03 | GitHub公开仓库检索及公开资源读取；未据此检查私有仓库 | `IdeaMortem`与`ResistanceYX/ideamortem` | 公开仓库检索未见同名结果，目标仓库当时为resource not found；不等于上传后仍然可用或已完成改名 |
| 2026-12-03 | 首次上传后再次读取GitHub公开资源；未据此检查私有仓库 | `ResistanceYX/idea-mortem`与`ResistanceYX/ideamortem` | 最终目标`idea-mortem`为resource not found；`ideamortem`已因主编首次改名与上传而存在，不能把前者的不存在误写成后者也不存在 |

以上只记录名称占用和旧名测试条件，不把名次、收录或AI引用当成本轮验收指标。后续若重测，必须同时记录搜索引擎、完整查询词、日期、地区、设备与登录状态。

## 3. 变更范围

- [根README](../../../README.md)：标题改为IdeaMortem，保留一次曾用名说明；仓库、Pages、数据、sitemap、llms、关系图、维护日志、引用示例和0000元节点条款改用现行名称与新URL。自然补入“创业死法、失败死因”检索语义，不设置关键词清单。
- [静态站生成器](../../../scripts/generate_site.py)：新增单一站名常量并更新仓库／公开站根URL；首页标题固定为`IdeaMortem — 创业点子的死法档案与科技树 | ResistanceYX`，节点及其他公开页使用`页面标题 | IdeaMortem`；`og:title`与文档标题一致。
- 节点description继续直接来自YAML“一句话”，只合并软换行并以110字符为上限截断；普通meta description、`og:description`与Article description同源，正文仍保留完整原文。未新增YAML字段。
- 保留最小Article JSON-LD，`headline`继续取节点标题；真实节点author与publisher均为ResistanceYX。首页CollectionPage／WebSite同步新站名及ResistanceYX署名，不引入FAQPage。
- `llms.txt`、`sitemap.xml`和`robots.txt`仍由原生成器生成，只随站名和base URL更新；sitemap继续精确覆盖全部公开HTML，不复制私有附件、储备正文或外部知识库内容。
- 同步[CITATION.cff](../../../CITATION.cff)、[独立校验器](../../../scripts/validate_citation.py)及测试夹具。版本仍为真实已发布的v0.1.0，日期仍为2026-12-03；未擅自创建新Release或改写旧Tag。
- 同步实现仓登记、外部知识库目录说明、维护目录说明、SVG无障碍名称、相关脚本描述与0004中的现行项目自指。0004的判断、证据、状态和其他字段不变。
- [备份说明](../../../BACKUP.md)与[备份脚本](../../../scripts/backup_repository.py)只把默认远程仓库改为`ResistanceYX/idea-mortem`并更新显示性名称；既有`IDEA_TREE_BACKUP`卷标、`idea-tree-backups/`目录、ZIP内部旧前缀、历史快照路径和恢复示例继续保留，避免改名拆断既有恢复链。
- 新增本篇日志，并在[澄樾鸣谢](../../../ACKNOWLEDGEMENTS/003-澄樾.md)追加第94项，明确上传尚未确认。

## 4. 有意保留的历史事实

既有MAINTENANCE日志、历史鸣谢文字及其当时链接不按新名重写；0059／0060中“起稿时复核idea-tree最新云端main”的备注继续保留。README仅保留一处曾用名说明，0004仅保留“原idea-tree”作为名称沿革。上述旧名不等于现行链接漏改。

`_site/`只作为本地生成和浏览器验收产物，不进入上传包；GitHub Pages继续由既有工作流从源文件生成。旧仓库、旧Pages及历史Issue／Release链接是否重定向，必须在实际改名后验证，本日志不提前宣称。

## 5. 本地验证结果

1. 标准校验：60个正式节点、328条主死法、450个不同原始链接／归并后来源、1029次链接出现、0错误、23条既有警告；未为清零警告改证据。
2. 全部109项单元测试通过；新增断言覆盖标题、description同源、长摘要截断、publisher、新URL及旧备份ZIP前缀兼容。CITATION独立校验通过。
3. INDEX与REVIEW生成及`--check`通过，60节点统计一致；两次完整静态站构建逐文件一致。
4. 实际产物审计覆盖67个公开HTML、60个节点Article和67条sitemap URL。首页、全部节点及普通公开页的title、description、canonical、OG和JSON-LD均符合上述规则；公开节点JSON仍为60项，evidence目录仅有既有公开白名单HTML。
5. 真实Chromium桌面1440px与手机390px回归：两端无横向溢出、控制台错误、页面脚本错误或本地404；“高考”只筛出0002，“初等数学”只筛出0059；编号正倒序分别定位0001／0060；0059与0060分别显示6／5条主死法，展开／折叠正常；关系图含0059／0060，手机更多筛选默认收起且可展开。
6. 本地通过不等于云端已经改名、上传、部署或被搜索引擎／AI引用。最终结论须以主编上传后的Actions、Pages和公开站复核为准。

## 6. 主编后续操作与云端验收

1. 在GitHub仓库Settings将仓库名改为`idea-mortem`，再把About中的名称／简介和Website更新为IdeaMortem及`https://resistanceyx.github.io/idea-mortem/`。
2. 尽量以一次完整提交上传本批源文件，避免生成器、测试和CITATION约定在中途互相错位；不要上传本地`_site/`、浏览器截图或备份材料。
3. 分别确认validate和Pages成功，再检查新Pages首页、至少0001／0059／0060节点、llms.txt、sitemap.xml、robots.txt及data/nodes.json。旧URL重定向只按实测记录，不作为改名成功的替代证据。
4. v0.1.0仍是历史真实Release；本轮不要求另发版本。若未来新建Release，必须另行确定真实版本、日期、Tag目标及CITATION一致性。
5. 新公开站确认后，才可向搜索引擎站长工具提交新sitemap或开展人工外联；这些动作均不保证收录、排名或AI引用。

## 7. 首次上传后的最终slug修正

- 首次19文件改名包已由主编上传，仓库暂时改为`ideamortem`，本次起稿云端main为`096af81f9f07f0a911eb3fcf01f94dc0afb0d9b7`。云端副本与本地首次验证版的源文件逐字节一致。
- 主编随后提出`idea-mortem`。经评议，展示品牌继续保持`IdeaMortem`，仓库slug、Pages路径、备份默认远程和技术标识统一改为`idea-mortem`；这样可以保留`idea-tree → idea-mortem`的结构连续性，又不把正文品牌改成全小写连字符。
- 本次只修改README、CITATION、站点生成器、备份脚本、CITATION校验器、三类测试、本篇日志及澄樾鸣谢，共10个文件。节点、INDEX、REVIEW、页面样式、关系图和其他现行文档不变。
- 第2节原`ideamortem`占用记录与第94项鸣谢继续描述首次真实方案；新增本条与第95项鸣谢记录最终slug，不改写历史。日志文件名也保持首次入库名称，避免制造无意义的旧文件删除和重命名。
- 修正后109项单元测试、60节点／328主死法校验、CITATION校验、INDEX／REVIEW检查和确定性静态站构建均重新通过；云端复核结果见第8节。

## 8. 最终slug云端验收收尾

- 主编已完成仓库再次改名、About更新与10文件slug修正包上传。最终云端main为[0933a5c5257f72e8dccd20c62857d731e1f53cef](https://github.com/ResistanceYX/idea-mortem/commit/0933a5c5257f72e8dccd20c62857d731e1f53cef)，其源文件与本地最终slug验证版逐字节一致，无新增缺失或内容漂移。
- 最终[validate 47141268861](https://github.com/ResistanceYX/idea-mortem/actions/runs/47141268861)与[Pages 47141268631](https://github.com/ResistanceYX/idea-mortem/actions/runs/47141268631)均成功。
- 新公开首页返回200，标题为`IdeaMortem — 创业点子的死法档案与科技树 | ResistanceYX`，canonical使用新根地址；llms.txt首行为`# IdeaMortem`；sitemap含67条且全部使用`/idea-mortem/`；公开data/nodes.json为60项。
- 分批上传的中间状态不被最终成功抹掉：[validate 47140811737](https://github.com/ResistanceYX/idea-mortem/actions/runs/47140811737)在校验引用元数据失败；[validate 47140906199](https://github.com/ResistanceYX/idea-mortem/actions/runs/47140906199)与[Pages 47140905998](https://github.com/ResistanceYX/idea-mortem/actions/runs/47140905998)在自动化测试失败，后者部署为skipped。最终成功只证明最终提交状态，不回写这些历史结果。
- v0.1.0 Tag仍指向`77019d5b3207203af2a55c4b0405595279183015`，保持idea-tree历史快照；新v0.2.0由[单独发布日志](2026-12-03-v020-release.md)记录，不与本节既有事实混写。

## 9. 旧Pages实测与明确退役决定（2026-12-05）

- `https://github.com/ResistanceYX/idea-tree`实测以HTTP 301重定向到`ResistanceYX/idea-mortem`；该重定向属于GitHub仓库改名行为，不能推导出旧Pages也会跳转。
- `https://resistanceyx.github.io/idea-tree/`实测返回404，`https://resistanceyx.github.io/`也返回404；新站`https://resistanceyx.github.io/idea-mortem/`返回200。旧Pages没有自动跳转到新站。
- 本轮明确退役旧Pages，不新建同名`idea-tree`仓库来承载跳转页，以免占用旧名并破坏现有GitHub仓库改名重定向。首发材料只使用新仓库与新站地址。
- 该决定不宣称旧深链已经恢复可达。若以后确认确有旧深链传播，再单独立项评估兼容方案；不在首发前仓促新增仓库、跳转脚本或第二套站点。
