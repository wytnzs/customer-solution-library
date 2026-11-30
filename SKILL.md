---
name: customer-solution-library
description: 客户解决方案库管理 Skill v4.1。用于建立、维护、查询、分析和协同处理客户信息库，覆盖安装、构建、使用、持续更新四个环节，支持项目级安装到 Claude Code/Codex 项目的 .claude/skills，支持与个人知识库协同使用：知识库保存方法论、模板、产品知识、脱敏案例，私有客户库保存真实客户资料。支持 Markdown 客户档案、结构化索引、统一信息入口、信号价值评分、保险客户与其他客户分类管理、录音转写/聊天记录/口述记录摘录、客户身份匹配与防误并档、分批补全、客户洞察卡、客户深度分析、信息缺口识别、产品/服务反向匹配客户、潜在客户筛选、客户分层、经营看板、跟进复盘、团队协同、分享脱敏、数据质量检查、安装自检、CSV 批量导入、结构化事件记录、生日与回访提醒、名单导出与脱敏、备份恢复、库版本迁移和标准化输出。触发场景包括：装客户库、客户库自检、导入客户名单、CSV 导入客户、批量录入客户、记录一次面谈、记一次客户沟通、本周该找谁、客户生日提醒、回访提醒、导出客户名单、脱敏导出、备份客户库、恢复客户库、升级客户库、录入客户、查询客户、整理客户信息、判断一段客户信息是否值得入档、从聊天记录提取客户情况、把录音文字整理进客户档案、生成客户画像、生成客户分析 brief、生成专属解决方案、筛选某产品潜在客户、根据需求筛客户、找高价值客户、生成本周经营看板、更新客户档案、客户分层、客户跟进、客户复盘、团队协同处理客户、客户库与知识库联动、设计客户管理系统。
---

# 客户解决方案库 v4.1

## 核心定位

把客户库当成“客户长期服务大脑”，不是普通通讯录或销售 CRM。目标是围绕客户持续沉淀事实、判断、方案、沟通、跟进、复盘和团队协作。

v3 的关键升级是：客户库不能只停留在录入和归档，必须进一步支持客户洞察、产品/服务反向筛选、专属方案和经营看板。录入是底座，分析和行动才是价值。

v4 补的是**代理人的完整路径**，四个环节各有一组命令，缺一段都不算能用：

```text
安装：doctor                      装完先确认环境、路径、目录、schema、索引
构建：init / import               建库；把微信、Excel 里的存量名单搬进来
使用：capture / event / remind / export / analyze / filter / product-match
更新：backup / restore / migrate / audit / index
```

判断「能不能用」的标准不是命令多，而是：一个没有技术背景的代理人，只照 `references/first-run.md` 做，不求助，能走完四步。

## 启动检查

处理客户库任务前先判断用户意图：

| 用户意图 | 动作 |
|---|---|
| 初始化客户库 | 使用 `scripts/customer_library.py init --base <路径>` 创建目录骨架 |
| 安装后自检 / 不知道能不能跑 | 使用 `scripts/customer_library.py doctor --base <路径> [--json]`；检查 Python 版本、路径可写、27 个目录、`库信息.json` 版本、索引新鲜度；失败项按提示处理 |
| 批量导入已有客户名单 | 使用 `scripts/customer_library.py import --base <路径> --file <CSV> [--map 原列名=name] [--apply] [--json]`；自动识别 UTF-8/GBK，常见列名自动映射，姓名+手机去重，默认只预览 |
| 记录一次面谈/电话/微信 | 使用 `scripts/customer_library.py event --base <路径> --customer <姓名> --kind 面谈 --text "<发生了什么>" [--next-action <动作>] [--followup-date YYYY-MM-DD] [--apply]`；默认预览，`--apply` 才写事件和档案 |
| 本周该找谁 / 客户生日 / 回访提醒 | 使用 `scripts/customer_library.py remind --base <路径> [--days 30] [--json]`；分已逾期、未来 N 天、生日三组，生日按今年下一次计算 |
| 导出客户名单 / 给客户或团队看 | 使用 `scripts/customer_library.py export --base <路径> --format csv/md --out <文件> [--mask]`；CSV 带 BOM 可直接 Excel 打开，`--mask` 脱敏姓名和手机号 |
| 备份 / 换电脑恢复 | 使用 `scripts/customer_library.py backup --base <路径> --out <备份目录>`；恢复用 `restore --from <zip> --base <空目录>`，先校验 sha256，非空目录需 `--force` |
| 老库升级 / 缺字段 | 使用 `scripts/customer_library.py migrate --base <路径> [--apply]`；幂等补目录、`库信息.json` 和 `birthday` 字段，不改正文 |
| 判断信息是否值得入库 | 读取 `references/intake-routing.md`，按 100 分制评分并给出路由 |
| 批量处理入口池积压 | 使用 `scripts/customer_library.py intake-pool --base <路径>` 一次评分全部待处理/待匹配/待确认入口并生成汇总 |
| 给一段客户描述抓取入档 | 使用 `scripts/customer_library.py capture --base <路径> --text "<描述>"`；无匹配生成新建档案草稿（含画像字段），有匹配生成更新建议；「可补充项」引导补全高价值缺项（非必填）；疑似命中但证据不足时提示确认而非静默新建；`--apply` 落盘，`--json` 输出机器可读结果 |
| 客户群体分析 | 使用 `scripts/customer_library.py segment --base <路径>`；按客户类型/业务线/阶段/完整度/优先级/需求标签聚合，并输出「主要客户画像」（年龄/收入/职业/城市/家庭结构众数 + 覆盖率）与「保险类型 × 客户画像」（反推经营侧重）；`--by age/income/occupation/city/family/stage/priority/customer_type/business_line/status/info_completeness` 按单维度钻取，逐取值看客户与典型画像 |
| 从录音转写/聊天记录摘录客户信息 | 读取 `references/conversation-ingestion.md`，先摘录，再身份匹配 |
| 查询客户 | 先查索引/文件名/YAML，再按用户指定格式输出 |
| 生成客户分析/方案 | 读取 `references/customer-insights.md`，读取客户档案、事件流、业务模块，区分事实/推断/待确认 |
| 识别信息缺口 | 使用 `scripts/customer_library.py gaps --base <路径> --customer-id <ID>`，再人工补充判断 |
| 归档/唤醒/转入沉睡客户 | 使用 `scripts/customer_library.py set-status --base <路径> --customer-id <ID> --status active/dormant/archived [--reason <原因>]`；预览先行、`--apply` 才落盘，改动写进档案变更记录；`filter --status archived` 可单独查看归档客户 |
| 确认同一人后合并档案 | 使用 `scripts/customer_library.py merge --base <路径> --keep <保留ID> --absorb <并入ID>`；字段并集、事件流迁入保留档案、并入档案转 archived；预览先行、`--apply` 才落盘 |
| 筛选某产品潜在客户 | 读取 `references/product-matching.md`，使用产品画像和 `product-match` 命令 |
| 生成经营看板 | 使用 `scripts/customer_library.py dashboard --base <路径>`；看板含「逾期未跟进」清单，`--json` 可输出机器可读汇总 |
| 与知识库协同使用 | 读取 `references/knowledge-base-integration.md`，区分知识库方法论层和私有客户数据层 |
| 分批补全客户信息 | 追加事件记录，更新主档案摘要，不覆盖历史 |
| 团队协同/分享 | 读取 `references/team-collaboration.md`，按权限与分享类型输出 |
| 数据质量检查 | 读取 `references/data-quality-audit.md`，扫描逾期跟进、缺口、重复、过期、隐私风险；`--json` 可输出机器可读汇总 |

## 客户库路径规则

不要假设任何用户的电脑路径。不得把 `D:\...`、`C:\...`、`~/...` 或本作者机器路径作为默认客户库路径。

当任务需要读取或写入真实客户库时，必须按顺序确定路径：

1. 如果用户明确提供客户库路径，使用该路径。
2. 如果环境变量 `CUSTOMER_LIBRARY_BASE` 已设置，可使用该路径。
3. 如果当前项目中有用户明确指定的配置文件或说明，可按该配置使用。
4. 如果仍无法确定，先询问用户：“你希望把私有客户库存放在哪里？”

初始化客户库时，可以建议用户选择：

- 当前项目外的私有目录；
- 用户主目录下的私有文件夹；
- 已受控的云盘/同步盘私有目录；
- 团队共享目录，但必须确认权限和隐私边界。

不要把真实客户库默认创建在知识库项目内，除非用户明确要求。

## 系统分层

采用“Markdown 长期档案 + 结构化索引 + Skill 操作系统”的模式：

```text
Markdown：保存客户事实、沟通记录、方案、复盘
索引/JSON/表格：负责快速查询、筛选、分层、跟进、统计
Skill：负责入口判断、信息摘录、身份匹配、输出和质检
洞察层：负责需求、风险、机会、顾虑、信息缺口和下一步动作
经营层：负责产品匹配、客户筛选、跟进看板和复盘
```

规模化规则：

- 100-500 客户：Markdown + 搜索基本可用。
- 1000-5000 客户：必须维护客户总索引、待跟进索引、待匹配池。
- 10000+ 客户：Markdown 作为长期档案层，查询必须优先走结构化索引。

## 库与知识库的关系

采用“方法论合并，真实数据隔离”的原则。

推荐把本 Skill 安装到知识库项目内：

```text
知识库项目/.claude/skills/customer-solution-library/
```

不要只依赖全局安装。项目级安装能让当前项目中的 Claude Code / Agent 更稳定地读取客户管理规则。

- 客户管理 Skill、模板、字段规范：可以项目级安装在当前知识库项目。
- 真实客户资料：放私有客户库，不要推送公开仓库。
- 脱敏案例：可进入知识库，用 `ANON-` 编号，不保留可识别个人信息。
- 可公开方法论：沉淀为知识卡片、团队手册或培训材料。
- 生成客户方案时：可以参考知识库中的产品知识、话术、方法论，但客户事实必须来自私有客户库。

完整规则见 `references/knowledge-base-integration.md`。

## 统一信息入口

所有客户相关信息先进入入口池，不要一开始就强行匹配客户。

入口池推荐结构：

```text
00-入口池/
  01-待处理/
  02-待匹配/
  03-待确认/
  04-已入档/
  05-低价值归档/
```

入口处理顺序：

```text
接收信息
→ 生成 intake_id
→ 判断来源和敏感级别
→ 按信号评分制评估价值
→ 提取身份锚点
→ 路由到：立即入档 / 待匹配 / 待确认 / 低价值归档 / 丢弃
```

价值判断必须使用 `references/intake-routing.md` 的 100 分制，不要只凭直觉。

## 多类型客户处理

客户类型用数组，不互斥：

```yaml
customer_type:
  - insurance_client
  - consulting_client
business_line:
  - insurance
  - knowledge_service
```

规则：

1. 一个客户可以同时是保险客户、咨询客户、合作客户、内容受众。
2. 主档案只保存跨类型通用事实。
3. 类型专属信息放入对应业务模块。
4. 输出时按任务选择视角：保险分析、咨询分析、合作推进、综合画像。
5. 不要把某一业务线的判断强行套到所有客户。

详细字段见 `references/data-model.md`。

## 对话入库机制

录音转写、微信聊天、面谈纪要、用户口述聊天经过，都可以作为客户信息补充来源。

三段式处理：

1. 原始记录层：保存来源、时间、参与人、转写质量。
2. 摘录层：提取事实、需求、顾虑、承诺、待办、疑点。
3. 入档层：完成身份匹配后，才更新客户主档案、业务模块或方案。

完整规则见 `references/conversation-ingestion.md`。

## 同名客户防误并档

同名客户不能自动合并。至少需要满足两个身份锚点，才可以建议并入已有客户：

- `customer_id`
- 脱敏联系方式
- 来源人/来源渠道
- 城市/公司/职业
- 家庭结构
- 业务线和关键需求
- 历史事件
- 用户明确指定

只有姓名相同：不得并档。进入候选确认或待匹配。

## 输出格式选择

| 场景 | 默认输出 |
|---|---|
| 查客户 | 客户速览 |
| 分析客户 | 客户分析 brief |
| 给方案 | 专属解决方案草稿 |
| 下一步怎么跟进 | 跟进建议 |
| 整理成发客户的话 | 客户可读版话术 |
| 从聊天记录摘录 | 对话摘录报告 + 入档建议 |
| 判断信息有没有价值 | 信号评分表 + 路由建议 |
| 做深度分析 | 客户深度分析 + 洞察卡 + 信息缺口 |
| 某产品找客户 | 产品潜在客户清单 |
| 本周经营安排 | 本周经营看板 |
| 团队协同 | 协同任务卡/脱敏摘要/复核清单 |

输出模板见 `references/output-formats.md`。

## 分批更新机制

字段状态：

| 标记 | 含义 |
|---|---|
| `known` | 已确认 |
| `unknown` | 未知 |
| `pending` | 待客户补充 |
| `assumed` | 暂时推断，必须标注依据 |
| `conflict` | 信息冲突，需核实 |
| `not_applicable` | 不适用 |

完整度等级：

| 等级 | 含义 |
|---|---|
| `L0` | 只有线索或称呼 |
| `L1` | 有基础联系方式/来源/初步需求 |
| `L2` | 有家庭、职业、预算或业务背景之一 |
| `L3` | 有关键业务资料，如保单、健康、项目需求 |
| `L4` | 能形成阶段性分析 |
| `L5` | 能形成完整方案并进入持续服务 |

更新原则：

1. 新信息先写事件记录。
2. 主档案只更新稳定摘要。
3. 不确定信息不得写成事实。
4. 关键变更追加变更记录。
5. 每次更新刷新 `updated`、`info_completeness`、`next_action`。

## 洞察与经营能力

客户信息入库后，优先判断是否需要进一步生成洞察：

```text
客户信息事件
→ 客户洞察卡
→ 信息缺口
→ 客户深度分析
→ 产品/服务匹配
→ 跟进动作或专属方案
```

规则：

1. 客户洞察卡回答“这意味着什么”，不要替代原始记录。
2. 深度分析必须区分事实、推断、待确认。
3. 信息缺口要服务于“能否形成方案/行动”，不是无限补资料。
4. 产品匹配必须说明匹配原因、风险点、缺口和建议动作。
5. 高匹配不等于直接推荐；涉及保险、健康、理赔、法律、财务承诺时必须人工复核。

详细规则见：

- `references/customer-insights.md`
- `references/product-matching.md`

## 隐私与合规边界

硬规则：

1. **私有客户库保存真实数据**：真实姓名、真实称呼、真实联系方式、真实情况——判断和跟进都建立在真实数据上，不用编号、化名或模糊描述替代。
2. **编号只是内部稳定键**：`customer_id`（CUST-0001）用于合并、引用和对账；档案文件名、事件流目录和一切展示都用真实姓名，同名客户自动加 `-2`、`-3` 后缀。
3. **真实客户数据只存在私有客户库**：绝不进入公开仓库、知识库、团队分享或任何对外内容。
4. **对外分享前先脱敏**：真实姓名换成化名或 `ANON-` 编号，去掉手机号、身份证号、银行卡号、完整保单号和病历原件。
5. 涉及保险、健康、法律、财务结论时，用“建议核实/可能/初步判断”，不要承诺承保、赔付或收益。
6. 给客户看的内容要和内部判断分开。

## 可复用资源

- `references/intake-routing.md`：统一信息入口、信号价值评分、路由规则。
- `references/data-model.md`：目录结构、字段规范、客户类型设计。
- `references/workflows.md`：录入、更新、查询、分析、方案、复盘工作流。
- `references/storage-location-policy.md`：跨平台客户库保存位置选择、路径确认和环境变量规则。
- `references/knowledge-base-integration.md`：与知识库协同使用、真实数据隔离、脱敏案例回流规则。
- `references/customer-insights.md`：客户洞察卡、深度分析、信息缺口识别。
- `references/product-matching.md`：产品/服务画像、潜在客户筛选、产品机会清单。
- `references/conversation-ingestion.md`：录音转写、聊天记录、口述记录的摘录与入档规则。
- `references/team-collaboration.md`：团队协同、分享、复核、权限边界。
- `references/data-quality-audit.md`：数据质量检查、重复客户、过期跟进、隐私风险。
- `references/output-formats.md`：客户速览、分析 brief、方案、跟进、客户可读话术模板。
- `references/first-run.md`：代理人首次使用路线（安装 → 建库 → 导入 → 每天用 → 备份），30 分钟走完。
- `scripts/customer_library.py`：初始化目录、刷新索引、关键词查询、入口评分、数据质量检查。

常用命令：

```powershell
python .claude/skills/customer-solution-library/scripts/customer_library.py init --base <客户库路径>
python .claude/skills/customer-solution-library/scripts/customer_library.py index --base <客户库路径>
python .claude/skills/customer-solution-library/scripts/customer_library.py audit --base <客户库路径> [--json]
python .claude/skills/customer-solution-library/scripts/customer_library.py score-intake --text "<客户信息片段>"
python .claude/skills/customer-solution-library/scripts/customer_library.py analyze-customer --base <客户库路径> --customer-id 张伟
python .claude/skills/customer-solution-library/scripts/customer_library.py gaps --base <客户库路径> --customer-id 张伟
python .claude/skills/customer-solution-library/scripts/customer_library.py filter --base <客户库路径> --age 41-50 --family 已婚有孩 [--no-product 重疾] [--detail] [--json]
python .claude/skills/customer-solution-library/scripts/customer_library.py product-match --base <客户库路径> --product-id PROD-001 [--detail]
python .claude/skills/customer-solution-library/scripts/customer_library.py dashboard --base <客户库路径> [--json]
python .claude/skills/customer-solution-library/scripts/customer_library.py intake-pool --base <客户库路径> [--json]
python .claude/skills/customer-solution-library/scripts/customer_library.py capture --base <客户库路径> --text "<客户描述>" [--apply] [--json]
python .claude/skills/customer-solution-library/scripts/customer_library.py segment --base <客户库路径> [--by age] [--json]
python .claude/skills/customer-solution-library/scripts/customer_library.py set-status --base <客户库路径> --customer-id 张伟 --status archived [--reason 成交结束] [--apply] [--json]
python .claude/skills/customer-solution-library/scripts/customer_library.py merge --base <客户库路径> --keep 张伟 --absorb 张先生 [--apply] [--json]
python .claude/skills/customer-solution-library/scripts/customer_library.py doctor --base <客户库路径> [--json]
python .claude/skills/customer-solution-library/scripts/customer_library.py import --base <客户库路径> --file <CSV> [--map 原列名=name] [--apply] [--json]
python .claude/skills/customer-solution-library/scripts/customer_library.py event --base <客户库路径> --customer 张伟 --kind 面谈 --text "<记录>" [--next-action <动作>] [--followup-date 2026-12-03] [--apply] [--json]
python .claude/skills/customer-solution-library/scripts/customer_library.py remind --base <客户库路径> [--days 30] [--json]
python .claude/skills/customer-solution-library/scripts/customer_library.py export --base <客户库路径> --format csv/md --out <文件> [--mask] [--json]
python .claude/skills/customer-solution-library/scripts/customer_library.py backup --base <客户库路径> --out <备份目录> [--json]
python .claude/skills/customer-solution-library/scripts/customer_library.py restore --from <备份.zip> --base <目标目录> [--manifest <清单>] [--force] [--json]
python .claude/skills/customer-solution-library/scripts/customer_library.py migrate --base <客户库路径> [--apply] [--json]
```

`doctor` 是安装后的第一道检查：Python 版本、路径可写、目录结构、`库信息.json` 的 `schema_version`、索引是否新鲜；`--json` 输出 `ok/initialized/checks/issues/next`，`ok=false` 时退出码为 1。`import` 默认只预览，报告识别到的列、将新建人数、重复行和跳过行；`--apply` 才写档案并刷新索引，重复行进 `00-入口池/03-待确认/`。`event` 生成 `02-客户事件流/<姓名>/<日期>-<类型>.md`，同日同类自动加 `-2`，并同步档案的 `updated`/`next_action`/`next_followup_date`。`remind` 读 `birthday` 和 `next_followup_date`，按已逾期、未来 N 天、生日分组。`export` 缺省排除 archived 客户，CSV 用 UTF-8-BOM。`backup` 排除 `.git`、`__pycache__`、`.obsidian`，清单记录文件数、sha256 和文件列表；`restore` 先校验再解压，拒绝越界路径。`migrate` 幂等，第二次运行报「无需迁移」。

客户标识用真实姓名：`--customer-id` 接受真实姓名（如 `张伟`）或内部编号（如 `CUST-0001`），两者等价；档案、事件流与输出目录都按姓名命名，同名自动加 `-2` 后缀。

`find` 按相关度排序（客户ID > 显示名 > 别名 > 来源 > 正文），多词查询按 token 匹配。`filter` 按画像/生命周期/保险类型结构化筛客户：`--age`/`--income` 可传区间（41-50）或数字（45 自动归桶），`--occupation`/`--city`/`--family` 文本子串匹配，`--status`/`--stage`/`--priority` 按生命周期过滤，`--has-product`/`--no-product` 用类型标签或关键词（如"重疾"命中"重疾险"，识别不代表投保确认），`--missing` 筛缺省某字段的客户；条件之间为 AND，`--detail` 打印一句话画像，`--json` 输出纯 JSON。回归验证：

```powershell
python .claude/skills/customer-solution-library/scripts/test_customer_library.py
python .claude/skills/customer-solution-library/scripts/test_agent_journeys.py
```

`product-match --detail` 额外生成每个命中客户的完整详情文件（一句话画像、阶段/完整度/优先级、匹配原因、画像匹配/偏离、风险点、缺口、建议动作、档案正文节选），实现「名单 → 详情」联动；产品画像可声明「适配画像」字段（`age_fit`/`income_fit`/`occupation_fit`/`city_fit`/`family_fit`，空 = 不约束），客户画像命中适配列表加分、偏离减分（软信号，缺省不奖不罚），把「客户群体 → 产品」反推接进筛选。`capture` 输出新建草稿或更新建议，`--apply` 才落盘；新建草稿会把画像字段（年龄/收入/职业/城市/家庭结构）写入 frontmatter，并输出「可补充项」引导补全高价值缺项（非必填）；只提到称呼、缺第二锚点时会提示「疑似命中」确认，而非静默新建。`segment` 输出按客户类型/业务线/阶段/完整度/优先级/需求标签聚合的群体画像，另含「主要客户画像」众数统计（容忍缺省、标注覆盖率）与「保险类型 × 客户画像」经营侧重反推（基于档案文本识别，需人工复核）；`--by` 按单维度钻取，逐取值输出客户数/覆盖率/客户清单/该取值典型画像（剔除被钻取维度），用于回答「客户群体集中在哪里」。

档案生命周期两个命令都是**预览先行、`--apply` 才落盘**：`set-status` 归档/唤醒/转入沉睡（改 `status` 并写档案变更记录，`filter --status archived` 可单独看归档客户）；`merge` 在确认两份档案是同一人后合并（字段并集、keep 缺省标量用 absorb 补、完整度与优先级取较高者、事件流文件迁入 keep、absorb 转 archived 并标 `merged_into`、absorb 全文追加进 keep 不丢内容；业务模块/分析等目录中带 absorb 编号的文件保留原编号、仍可被 `find` 检索）。
