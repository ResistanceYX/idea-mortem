# 死因保质期复核清单

> 本文件由 `scripts/generate_review.py` 根据 `nodes/*.yaml` 与 `review_records.yaml` 自动生成，请勿手工编辑表格。
> 节点日期、顺序和新节点由脚本维护；人工复核结论写入 `review_records.yaml`。
> 本清单覆盖全部正式节点，不包含 `non-startup-tech/` 储备区，也不自动修改节点中的判断性内容。

## 复核规则

1. 复核状态使用：待复核｜已复核｜暂缓。没有人工记录的节点自动标为待复核；待复核包括尚未进入复核窗口的节点，不表示已经逾期。
2. 已到期或未来30日内到期的节点优先复核。表格按死因保质期排序，具体是否进入优先窗口以实际检查日期计算。
3. 复核时同时检查：死因是否仍成立，复活状态与置信度是否需要调整，证据是否仍支持原结论，证据链接是否仍可访问，以及本地附件是否仍存在。
4. 自动访问受限、反自动化响应或超时不等于链接失效，应转人工复核；不得仅凭访问结果改判。
5. 完成实际复核后，才更新节点的审核日期与死因保质期，并在 `review_records.yaml` 登记结论；不得只顺延日期。
6. 复核结论可填写：维持原判｜调整死因｜调整置信度｜调整复活状态｜修复证据；同时发生多项时用“、”连接，尚未复核填“—”。
7. 复核后日期是实际完成复核的日期，不是新的死因保质期；新的死因保质期以节点YAML为准。
8. 选择暂缓时，必须在备注中写明原因和下次检查条件。新的死因保质期仍须遵守节点格式规范，所有判断性修改均由人工审核定案。

## 当前复核周期分布

> 每个正式节点按当前死因保质期与统计基准日期的日历间隔只计入一档：有已完成复核记录时取最新复核后日期，否则取节点审核日期；多次复核不累加。
> 三个月内指不足三个月；带“至”的中间区间均不含两端，单独列出的三个月、六个月、一年、两年和三年按日历日期判断；三年至五年不含三年、包含五年。
> 本统计只反映当前复核周期设定，用于发现模板化集中，不表示剩余时间或逾期状态，也不自动修改日期或节点结论。

| 当前复核周期 | 节点数 |
|---|---:|
| 三个月内 | 1 |
| 三个月 | 8 |
| 三至六个月 | 0 |
| 六个月 | 17 |
| 六至十二个月 | 7 |
| 一年 | 31 |
| 一年至两年 | 2 |
| 两年 | 2 |
| 两年至三年 | 0 |
| 三年 | 3 |
| 三年至五年 | 0 |
| **合计** | **71** |

## 复核清单

当前共71个正式节点：待复核66个，已复核5个，暂缓0个。

| 编号 | 节点 | 审核日期 | 死因保质期 | 复核状态 | 复核结论 | 复核后日期 | 备注 |
|---|---|---|---|---|---|---|---|
| `0005` | [AI法律漏洞搜寻与意见提交](nodes/0005-ai-legal-loophole-hunter.yaml) | 2026-10-31 | 2027-01-01 | 待复核 | — | — | — |
| `0056` | [自主数学研究Agent](nodes/0056-autonomous-math-research-agent.yaml) | 2026-12-01 | 2027-03-01 | 待复核 | — | — | — |
| `0057` | [公开资料工农业数学问题需求发现Agent](nodes/0057-industry-agriculture-math-problem-discovery-agent.yaml) | 2026-12-01 | 2027-03-01 | 待复核 | — | — | — |
| `0058` | [工农业应用数学问题求解与反馈Agent](nodes/0058-industry-agriculture-math-problem-solving-feedback-agent.yaml) | 2026-12-01 | 2027-03-01 | 待复核 | — | — | — |
| `0001` | [大肥鱼赛博墓地](nodes/0001-dafeiyu-cyber-cemetery.yaml) | 2026-12-02 | 2027-03-02 | 已复核 | 维持原判 | 2026-12-02 | 第二次提前实质复核。维持预审、死透、四类一级死法及各项置信度；为季节魔咒回填二级死法“热度衰减型”。<br>逐项核对9个唯一证据链接及其支持的命题；直接访问出现的403、503或SSL错误按访问受限记录，不据此判定链接失效。<br>公开材料仍支持活跃期互动、热梗传播机制、平台规范与历史第三方客户端风险，仍未发现赛博墓地实现、停用后悼念行为、持续使用或付费证据。<br>0025的通用评论过滤需求不被挪用为本节点的墓地需求证据；本节点无专用本地附件，不存在附件缺失。<br>二级标签不增加主死法数量，也不单独决定复活状态、置信度或死因保质期；保质期按本次实际复核日起三个月设为2027年3月2日。<br> |
| `0025` | [大肥鱼消除计划](nodes/0025-dafeiyu-cleaner.yaml) | 2026-12-02 | 2027-03-02 | 已复核 | 维持原判 | 2026-12-02 | 第一次提前实质复核。维持预审、限定范围已复活、七类一级死法及各项置信度；为季节魔咒回填二级死法“热度衰减型”。<br>逐项核对13个唯一证据链接及上游main分支当前README、架构、隐私说明和关键源码；<br>直接访问出现的403或SSL错误按访问受限记录，不据此判定链接失效。<br>公开仓库仍支持本地识别、折叠、隐藏和纠错链的有限复活，仍无独立长期留存、通用识别率、商业闭环或社会净收益证据。<br>热度衰减只针对特定热梗对象和角色化包装，不外推为通用过滤需求消失，也不挪用0001的赛博墓地证据。<br>本节点无专用本地附件；二级标签不增加主死法数量，也不单独决定复活状态、置信度或保质期。<br>因热梗话术、B站页面与接口、浏览器权限和模型服务变化较快，保质期由一年缩短为本次实际复核日起三个月，即2027年3月2日。<br> |
| `0059` | [初等数学补完计划](nodes/0059-mathematics-completion_elementary.yaml) | 2026-12-03 | 2027-03-03 | 待复核 | — | — | — |
| `0063` | [网络梗传播调整Agent](nodes/0063-meme-spread-adjustment-agent.yaml) | 2026-12-08 | 2027-03-08 | 待复核 | — | — | — |
| `0068` | [单专业岗位匹配与职业差距分析Agent](nodes/0068-career-job-match-gap-agent_single-major.yaml) | 2026-12-09 | 2027-03-09 | 待复核 | — | — | — |
| `0004` | [AI联合平台](nodes/0004-ai-federation-platform.yaml) | 2026-10-30 | 2027-04-30 | 待复核 | — | — | — |
| `0043` | [俄乌多源战线与战报溯源档案库](nodes/0043-ukraine-multisource-frontline-archive.yaml) | 2026-11-20 | 2027-05-20 | 待复核 | — | — | — |
| `0044` | [可选块可调注释通用代码注释Agent](nodes/0044-code-comment-agent.yaml) | 2026-11-25 | 2027-05-25 | 待复核 | — | — | — |
| `0048` | [专业CI工作流注释与说明Agent](nodes/0048-single-language_fixed_ci.yaml) | 2026-11-25 | 2027-05-25 | 待复核 | — | — | — |
| `0050` | [Agent交流式遗留代码故障知识库](nodes/0050-agent-legacy-code-failure-knowledge-base.yaml) | 2026-11-25 | 2027-05-25 | 待复核 | — | — | — |
| `0051` | [自指式程序修改Agent及其平台](nodes/0051-self-referential-program-modifier-platform.yaml) | 2026-11-25 | 2027-05-25 | 待复核 | — | — | — |
| `0053` | [单游戏专项AI战术指挥](nodes/0053-single-game-ai-tactical-commander.yaml) | 2026-11-28 | 2027-05-28 | 待复核 | — | — | — |
| `0055` | [AI受控仿真反诈教学与授权演练平台](nodes/0055-controlled-anti-scam-simulation-training.yaml) | 2026-11-30 | 2027-05-30 | 待复核 | — | — | — |
| `0060` | [数学补完计划](nodes/0060-mathematics-completion.yaml) | 2026-12-03 | 2027-06-03 | 待复核 | — | — | — |
| `0034` | [开源知网论文全量扫描与科研诚信反馈Agent](nodes/0034-open-source-cnki-paper-integrity-feedback-agent.yaml) | 2026-12-06 | 2027-06-06 | 已复核 | 修复证据 | 2026-12-06 | 第一次提前实质复核。维持预审、复活候选、六类一级死法及各项置信度，未将Formal Papers差异注记占比视为论文错误或科研失信率。<br>逐项核对原有10个唯一证据链接；9个本次直接读取为HTTP 200，Scite页面403按访问受限记录，不据此判失效；本节点无专用本地附件。<br>固定官方主仓库91adefe与2023仓库b3424c，核读README、贡献规则、atlas manifest、样例README和formalization.yaml。<br>官方atlas在2026年12月6日09:29:09 UTC列出24,205个发布条目，本次汇总16个公开目录分片得到相同数量，只作为带时间戳的发布快照。<br>i10x的27,939份、1,109份“Refuted Key Results”及4.0%仅是2026年12月5日旧快照的第三方栏目统计；<br>该来源未构建全部Lean项目或判定个别反驳，本节点不据此计算原论文错误率、人工确认率或科研失信率。<br>新增开放许可数学与计算机科学论文的自动形式化—差异候选—人工语义复核路线，要求固定源版本、语义对应、公理依赖、反例复测和人工验收。<br>未新增与0056、0060的机械关系，未重新构建全部Lean项目，未独立判定样例反例；0035既有双向关系保持不变。<br>当前仍无真实采用、收入或中文全学科验收新增证据，不提升复活状态；保质期由一年缩短为六个月，即2027年6月6日，<br>下次以发布清单、作者反馈、独立语义抽验、有效复核成本和实际采用证据复检。<br> |
| `0061` | [AI论文与学习资料Galgame化互动理解工具](nodes/0061-ai-paper-learning-visual-novel.yaml) | 2026-12-08 | 2027-06-08 | 待复核 | — | — | — |
| `0062` | [基于meme温度计与新闻的网络梗传播预测Agent](nodes/0062-meme-spread-forecast-agent.yaml) | 2026-12-08 | 2027-06-08 | 待复核 | — | — | — |
| `0064` | [开源网络黑灰产风险线索寻路与人工复核Agent](nodes/0064-open-source-cybercrime-risk-pathfinding-review-agent.yaml) | 2026-12-08 | 2027-06-08 | 待复核 | — | — | — |
| `0065` | [招聘需求证据与岗位能力图谱Agent](nodes/0065-job-demand-evidence-skill-graph-agent.yaml) | 2026-12-09 | 2027-06-09 | 待复核 | — | — | — |
| `0066` | [可解释岗位匹配与职业差距分析Agent](nodes/0066-career-job-match-gap-agent.yaml) | 2026-12-09 | 2027-06-09 | 待复核 | — | — | — |
| `0069` | [AI Agent技能寄售与托管工具调用市场](nodes/0069-ai-agent-skill-consignment-tool-marketplace.yaml) | 2026-12-09 | 2027-06-09 | 待复核 | — | — | — |
| `0071` | [多语种公开微博网络](nodes/0071-multilingual-public-microblogging-network.yaml) | 2026-12-28 | 2027-06-28 | 待复核 | — | — | — |
| `0010` | [AI立法意见辅助提交](nodes/0010-ai-legal-loophole-hunter_legislation-feedback.yaml) | 2026-10-30 | 2027-06-30 | 待复核 | — | — | — |
| `0002` | [基于概率学模型的高考志愿填报服务（C端）](nodes/0002-gaokao-zhiyuan-ai.yaml) | 2026-12-02 | 2027-07-15 | 已复核 | 修复证据 | 2026-12-02 | 第一次提前实质复核。维持预审、死透、五类一级死法及各项置信度；为季节魔咒回填二级死法“需求窗口型”。<br>重新核对原有8个唯一证据链接，并补读广东2026年官方填报通知、2026年夸克公开产品说明与澎湃独立报道；<br>直接访问出现的403、503或SSL错误按访问受限记录，不据此判定链接失效。<br>官方时段与行业案例继续支持需求窗口机制；新证据要求删除“协作导出普遍残缺”“零复购”“个人开发者无资质”等过宽表述，<br>但不改变通用收费一键C端产品受免费大厂、短期窗口、信任责任和监管边界共同约束的原判。<br>本地附件仍存在且位于evidence隔离目录，只核对存在与隔离，不读取、复述或扩散个人成绩信息。<br>二级标签不增加主死法数量；保质期继续保持2027年7月15日，以覆盖2027年主要填报与录取观察窗口，而非机械顺延一年。<br> |
| `0045` | [不可选块可调注释通用代码注释Agent](nodes/0045-code-comment-agent_batch.yaml) | 2026-11-25 | 2027-08-25 | 待复核 | — | — | — |
| `0049` | [固定注释策略类比修改与合并Agent](nodes/0049-single-language_fixed_variant-composer.yaml) | 2026-11-25 | 2027-08-25 | 待复核 | — | — | — |
| `0052` | [开源知识库索引库](nodes/0052-open-knowledge-base-project-index.yaml) | 2026-11-28 | 2027-08-28 | 待复核 | — | — | — |
| `0054` | [跨游戏泛用AI战术指挥](nodes/0054-single-game-ai-tactical-commander_cross-game.yaml) | 2026-11-28 | 2027-08-28 | 待复核 | — | — | — |
| `0067` | [职业规划与能力提升路径Agent](nodes/0067-career-skill-development-path-agent.yaml) | 2026-12-09 | 2027-09-09 | 待复核 | — | — | — |
| `0011` | [颈深淋巴管／结—静脉吻合术治疗阿尔茨海默病](nodes/0011-alzheimer-dclva-surgery.yaml) | 2026-11-07 | 2027-11-07 | 待复核 | — | — | — |
| `0012` | [长期伴随学习辅助AI](nodes/0012-long-term-learning-companion-ai.yaml) | 2026-11-07 | 2027-11-07 | 待复核 | — | — | — |
| `0013` | [云端全流程科研自动化Agent](nodes/0013-cloud-research-automation-agent.yaml) | 2026-11-07 | 2027-11-07 | 待复核 | — | — | — |
| `0015` | [AI拦截仿真对话反诈Agent](nodes/0015-ai-scam-interception-agent.yaml) | 2026-11-10 | 2027-11-10 | 待复核 | — | — | — |
| `0016` | [开源哔哩哔哩自主宠物鲸Agent插件](nodes/0016-bilibili-autonomous-pet-whale-agent-plugin.yaml) | 2026-11-11 | 2027-11-11 | 待复核 | — | — | — |
| `0017` | [开源GitHub有趣仓库发现Agent插件](nodes/0017-github-interesting-repository-discovery-agent-plugin.yaml) | 2026-11-12 | 2027-11-12 | 待复核 | — | — | — |
| `0018` | [开源arXiv有趣论文发现及总结Agent插件](nodes/0018-arxiv-interesting-paper-discovery-summary-agent-plugin.yaml) | 2026-11-12 | 2027-11-12 | 待复核 | — | — | — |
| `0019` | [开源理论研究路径生成及记录辅助理解Agent插件](nodes/0019-research-theory-path-generation-comprehension-agent-plugin.yaml) | 2026-11-12 | 2027-11-12 | 待复核 | — | — | — |
| `0020` | [个性化DSH平台自动浏览、内容发现及总结插件生成Agent](nodes/0020-dsh-platform-content-discovery-plugin-generator-agent.yaml) | 2026-11-12 | 2027-11-12 | 待复核 | — | — | — |
| `0021` | [DSH插件产出内容汇总审核与优先级排序Agent](nodes/0021-dsh-plugin-output-review-prioritization-agent.yaml) | 2026-11-12 | 2027-11-12 | 待复核 | — | — | — |
| `0022` | [通用DSH跨平台自主宠物鲸插件](nodes/0022-universal-dsh-cross-platform-autonomous-pet-whale-plugin.yaml) | 2026-11-12 | 2027-11-12 | 待复核 | — | — | — |
| `0023` | [上市企业多源风险定时监测Agent插件](nodes/0023-listed-company-multi-source-risk-monitoring-agent.yaml) | 2026-11-13 | 2027-11-13 | 待复核 | — | — | — |
| `0024` | [政府部门权力滥用与贪腐风险扫描反馈Agent](nodes/0024-government-power-abuse-corruption-risk-scanning-agent.yaml) | 2026-11-13 | 2027-11-13 | 待复核 | — | — | — |
| `0026` | [可插卡使用蜂窝数据的平板设备](nodes/0026-cellular-tablet-device.yaml) | 2026-11-14 | 2027-11-14 | 待复核 | — | — | — |
| `0027` | [防水防油一次性手套](nodes/0027-water-oil-resistant-disposable-gloves.yaml) | 2026-11-14 | 2027-11-14 | 待复核 | — | — | — |
| `0028` | [开源建筑图纸低级风险智能检测Agent](nodes/0028-open-source-building-drawing-risk-checker-agent.yaml) | 2026-11-14 | 2027-11-14 | 待复核 | — | — | — |
| `0030` | [开源家庭网络漏洞检查与修复辅助Agent](nodes/0030-open-source-home-network-vulnerability-repair-agent.yaml) | 2026-11-14 | 2027-11-14 | 待复核 | — | — | — |
| `0031` | [DNA健康信息与就医讨论辅助Agent](nodes/0031-dna-health-information-clinical-discussion-agent.yaml) | 2026-11-14 | 2027-11-14 | 待复核 | — | — | — |
| `0032` | [AI自助生成与使用表情包插件](nodes/0032-ai-generated-chat-sticker-plugin.yaml) | 2026-11-14 | 2027-11-14 | 待复核 | — | — | — |
| `0033` | [开源古籍版本比对与校勘辅助Agent插件](nodes/0033-open-source-guji-collation-agent-plugin.yaml) | 2026-11-14 | 2027-11-14 | 待复核 | — | — | — |
| `0035` | [开源单文献学术评议Agent](nodes/0035-open-source-single-paper-academic-review-agent.yaml) | 2026-11-15 | 2027-11-15 | 待复核 | — | — | — |
| `0036` | [基于多次多模态回传的超深海数据传输系统](nodes/0036-hadal-multimodal-store-forward-data-transfer.yaml) | 2026-11-16 | 2027-11-16 | 待复核 | — | — | — |
| `0037` | [超深海既有数据识别与未知候选搜索反馈Agent](nodes/0037-hadal-data-recognition-unknown-search-agent.yaml) | 2026-11-16 | 2027-11-16 | 待复核 | — | — | — |
| `0029` | [开源裁判文书形式异常检测反馈Agent](nodes/0029-open-source-judgment-formal-error-feedback-agent.yaml) | 2026-11-17 | 2027-11-17 | 已复核 | 调整复活状态、修复证据 | 2026-11-17 | 第一次提前复核。核对三个同作者公开MCP仓库及0029原有证据，确认局部专项软件原型已存在，<br>调整复活状态并补充证据；项目自述、示例与自带测试均未当作独立司法效果或真实需求证明。<br> |
| `0038` | [授权系统攻击模拟与漏洞复核Agent](nodes/0038-authorized-attack-simulation-vulnerability-review-agent.yaml) | 2026-11-17 | 2027-11-17 | 待复核 | — | — | — |
| `0039` | [超深海多模态环境记录与时空对齐离线Agent](nodes/0039-hadal-multimodal-environment-record-alignment-offline-agent.yaml) | 2026-11-17 | 2027-11-17 | 待复核 | — | — | — |
| `0040` | [超深海多模态观测总结与证据回链离线Agent](nodes/0040-hadal-multimodal-observation-summary-evidence-offline-agent.yaml) | 2026-11-17 | 2027-11-17 | 待复核 | — | — | — |
| `0041` | [多传感器识别与激光自动灭蚊器](nodes/0041-multisensor-laser-mosquito-control.yaml) | 2026-11-20 | 2027-11-20 | 待复核 | — | — | — |
| `0042` | [三甲医院诊疗档案区域统一系统](nodes/0042-tertiary-hospital-clinical-record-interoperability.yaml) | 2026-11-20 | 2027-11-20 | 待复核 | — | — | — |
| `0046` | [不可选块可调注释单语言代码注释Agent](nodes/0046-code-comment-agent_batch_single-language.yaml) | 2026-11-25 | 2027-11-25 | 待复核 | — | — | — |
| `0070` | [开源项目虚假信号代刷与开发者营销代发服务](nodes/0070-open-source-fake-signal-marketing-service.yaml) | 2026-12-09 | 2027-12-09 | 待复核 | — | — | — |
| `0003` | [AI电子鼻（通用气味识别硬件创业）](nodes/0003-electronic-nose-ai.yaml) | 2026-10-29 | 2028-01-01 | 待复核 | — | — | — |
| `0047` | [不可选块固定注释单语言代码注释Agent](nodes/0047-batch_single-language_fixed.yaml) | 2026-11-25 | 2028-05-25 | 待复核 | — | — | — |
| `0008` | [AI游戏修改器及其平台](nodes/0008-ai-game-modifier-platform.yaml) | 2026-11-05 | 2028-11-05 | 待复核 | — | — | — |
| `0009` | [AI生成红色题材中小体量视觉小说](nodes/0009-ai-red-visual-novel.yaml) | 2026-11-05 | 2028-11-05 | 待复核 | — | — | — |
| `0006` | [开源仓库AI视频生成器](nodes/0006-oss-video-generator.yaml) | 2026-11-02 | 2029-11-02 | 待复核 | — | — | — |
| `0007` | [周历史简报及档案网站](nodes/0007-internet-weekly-archive.yaml) | 2026-11-04 | 2029-11-04 | 待复核 | — | — | — |
| `0014` | [开源知识库节点AI视频生成器](nodes/0014-knowledge-base-ai-video-generator.yaml) | 2026-11-08 | 2029-11-08 | 待复核 | — | — | — |
