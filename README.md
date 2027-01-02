# 西浦本科专业图鉴 · XJTLU Major Atlas

面向西交利物浦大学（XJTLU）学生的本科专业与硕士申请信息网站：把 2026 年招生专业、AI 与先进技术学院 / 太仓工科培养方案、课程对比以及硕士项目匹配整理成可检索、可筛选的静态网页。

- **线上站点**：<http://114.55.102.209:8000/>
- **技术形态**：纯静态 HTML + CSS + 原生 JavaScript，无需后端或数据库
- **当前数据规模**：59 个本科专业；14 个 AIAT / 太仓工科专业的课程画像；140 个工科硕士目标项目覆盖 40 所高校；11 个商科专业 × 30 所商学院 302 个商科硕士项目（2026-12-30 新增美国 11 所商学院 25 个项目）；14 个理科专业（AoLNS 10 + SMP 4）× 39 所大学 134 个理科硕士项目（英国含 G5、美国、中国香港、新加坡）；2026-12-31 为心理学（UPSY）扩充心理学/心理健康·临床精神科学/认知神经/组织社会/行为科学/人机交互项目；2027-01-01 新增 15 个脑科学 / 神经科学项目（UCL 脑与心智科学、UCL 临床神经科学、牛津神经科学、牛津临床与治疗神经科学、剑桥基础与转化神经科学、剑桥脑健康与疾病、剑桥认知神经科学、KCL 神经科学、帝国理工实验神经科学 MRes、乔治城 MS Neuroscience、JHU MS Neuroscience、哥大 TC 神经科学与教育、BU 解剖与神经生物学、港城大神经科学、NUS 人类潜能与表现·应用神经科学），UPSY 可申 58 个（A 23 / B 33 / C 2），其中 G5 25 个；神经科学方向生物医学科学（UBMS）为最直接对口（A 30 / B 13，共 43 个可申），另有 9 个 BPS 转换课程对 UPSY 标 X

## 页面与功能

| 页面 | 说明 |
| --- | --- |
| `index.html` | 首页：站点入口、核心数据概览与快捷导航 |
| `majors.html` | 专业总览：按学院、学科门类、学位筛选全部本科专业；移动端筛选栏可收起 |
| `major.html` | 专业详情：培养目标、课程结构、升学 / 就业信息、对应培养方案文件；并整合《26-27 全专业导览图》的报考速览（先修课 / 额外录取要求 / 利物浦可选专业 / 往年录取分数）、5 字段专业解读（掌握知识 / 对应行业 / 常见职业 / 申研方向 / 所需特质）与 25-26 学年均分情况 |
| `compare.html` | 工科课程对比：在 14 个工科专业之间并排比较课程覆盖与差异 |
| `masters.html` | 工科硕士匹配：面向 14 个工科专业，按本科专业查看硕士项目匹配度、先修缺口、GRE 口径、项目总结与差距建议 |
| `bmasters.html` | 商科硕士匹配：IBSS 10 个商科专业 + 太仓智能供应链，覆盖 30 所商学院 302 个硕士项目（会计、金融、经济、管理、营销、商业分析、供应链、精算、金融科技、房地产、ESG、人力资源），按学校分组展示，支持地区 / 学校 / 方向 / 关键词筛选 |
| `smasters.html` | 理科硕士匹配：AoLNS 10 个 + SMP 4 个理科专业，覆盖英国（18 校，含 G5）、美国、中国香港、新加坡 39 所大学 134 个理科硕士项目（生物医学、生物信息、化学、材料、环境、统计、数据科学、精算、心理学/心理健康/认知神经/人机交互、脑科学/神经科学、物理、数学）；心理学 UPSY 可申 58 个（G5 25 个） |
| `about.html` | 关于与源文件：数据来源、培养方案 PDF、免责声明与使用说明 |

### 工科硕士匹配页说明

- 覆盖 14 个 AIAT / 太仓工科专业：AI 两个方向、数字媒体技术、数据科学与大数据技术、机械电子工程、电子科学与技术、电气工程及其自动化、计算机科学与技术、通信工程、信息与计算科学、机器人工程、智能制造工程、物联网工程、微电子科学与工程。
- 146 个目标项目来自 41 所高校（含 2026-12-30 新增的 9 个过程/能源方向项目：化工过程、过程安全、能源系统与电力系统；以及 8 个嵌入式方向项目：Leeds、UCL IoT、Leicester、Coventry、KTH、TU/e、TU Delft、NUS），全部要求均尽量依据官网 degree background / prerequisite / admission requirements 整理。
- 用 10 类先修能力（数学、编程、CS 核心、AI、电子、信号、机械机器人控制、集成电路、化学/化工过程、嵌入式/微处理器/实时系统）做 0–2 级课程覆盖匹配，输出 **A 直接匹配 / B 基本匹配 / C 有条件匹配 / D 跨度较大 / X 不适用**；分数是课程匹配度，不是录取概率。
- GRE 按官网口径细分为：`必须提交`、`部分申请人必须`、`推荐但不强制`、`可选提交`、`明确不要求`、`官网未列 GRE`。
- 每个专业页顶部自动生成“这个专业大概可以申请哪些硕士项目”的 A/B/C 代表项目，并保留手写方向总结。

### 商科硕士匹配页说明

- 覆盖 11 个商科专业：会计学、国际商务（含语言）、工商管理、市场营销、数字与智能营销、人力资源管理（人力与人才分析）、经济学、经济与金融、金融学（金融与数据分析）、信息管理与信息系统（以上 IBSS），以及太仓智能金融与商业学院的供应链管理（智能供应链）。
- 30 所商学院 302 个项目（原澳大利亚新南威尔士大学已移除；仅保留 QS 2026 世界前 100 与非美院校 / U.S. News 2026 全美前 50 的美国院校）：
  - 中国香港 3 所：香港大学（12）、香港科技大学（11）、香港中文大学（11）；
  - 新加坡 2 所：新加坡国立大学（9）、南洋理工大学（7）；
  - 英国 14 所：伦敦政治经济学院 LSE（21）、帝国理工学院（12）、伦敦大学学院 UCL（10）、爱丁堡大学（14）、伦敦国王学院 KCL（13）、布里斯托大学（25）、格拉斯哥大学（19）、伯明翰大学（17）、利兹大学（22）、杜伦大学（12）、南安普顿大学（18）、诺丁汉大学（14）、华威大学（17）、曼彻斯特大学（13）。
  - 美国 11 所（25 个项目）：约翰斯·霍普金斯大学 Carey（2，QS 24）、伊利诺伊大学厄巴纳-香槟分校 Gies（1，QS 70）、波士顿大学 Questrom（4，QS 88）、南加州大学 Marshall（5，全美 28）、纽约大学 Stern（1，QS 55）、乔治城大学 McDonough（3，全美 24）、加州大学洛杉矶分校 Anderson（2，QS 46）、加州大学伯克利分校 Haas（1，QS 17）、杜克大学 Fuqua（2，QS 62）、德克萨斯大学奥斯汀分校 McCombs（3，QS 68）、西北大学 Kellogg（1，QS 42）。已移除：罗切斯特大学 Simon、马里兰大学 Smith（按用户要求）。
  - 新增的 12 所英国院校依据西交利物浦 AI-X Career 平台 2024+2025 两届 offer 数（11 个商科专业合计）挑选，均为西浦录取较多的商学院。
- 用 8 类先修能力（数学与统计 Q、经济学原理 E、金融与财务 F、会计与审计 A、管理/战略/运营 M、市场营销 K、数据分析与编程 D、研究方法与论文 R）做 0–2 级课程覆盖匹配，评分与等级规则和工科页一致。
- 转换型项目（Warwick Business with X、Edinburgh / Glasgow / Birmingham MSc Management、Southampton MSc Management 等官网写明不限本科专业或用 CONV 模板）用 CONV 模板，只要求管理类基础，因此所有商科专业判 A —— 语义是“可直接申”，不代表录取。

### 理科硕士匹配页说明

- 覆盖 14 个理科专业：生命与自然科学学院（AoLNS）10 个（生物医学科学、药学、材料科学与工程、环境科学、生物制药、应用化学、应用统计、心理学、生物信息学、生物科学）与数学与物理学院（SMP）4 个（应用物理、数学与应用数学、精算学、金融数学）。
- 134 个目标项目来自 39 所大学：英国 94 个（谢菲尔德 14、曼彻斯特 8、南安普顿 7、KCL 8、利兹 3、华威 2、UCL 15、帝国理工 5、LSE 8、牛津 6、剑桥 5、爱丁堡 5、诺丁汉 2、伯明翰 1、格拉斯哥 2、布里斯托 1、圣安德鲁斯 1、约克 1）；美国 20 个（卡内基梅隆、佐治亚理工、纽约大学、哥伦比亚大学（TC）、波士顿大学各 1 + 斯坦福 2、JHU 3、华盛顿大学 2、UC Berkeley、杜克、埃默里、乔治城 2、UIUC、UCSD、UCLA 各 1）；中国香港 13 个（港大 7、港科大 2、港中文 3、香港城市大学 1）；新加坡 7 个（NUS 4、NTU 3）。全部要求依据 2026-12-30 至 2027-01-01 可访问的官网项目页 / 入学要求页整理。
- 2027-01-01 新增 15 个脑科学 / 神经科学项目；2027-01-02 复核官网认可背景后修正准入：不再只限 UPSY，生物医学科学（UBMS）可申 41 个（A 30 / B 11，15 个神经项目全部可申）、生物科学 UBIO 35 个、生物信息 UBIF 37 个（全 A）。同日第二轮复核（2027-01-02）再修正 HCI/行为科学准入：CMU MHCI、UW MHCID 官网明确不限本科专业 → 开放全部 14 专业；华威 BES（Science Track）面向定量取向学科 → 开放 UAST/UAMA/UASC/UFMA/UMTS/UAPH/UPSY；爱丁堡设计信息学加 UMTS、佐治亚理工 MS-HCI 加 UBIF；并把 23 条仅以 UPSY 口吻书写的备注改为专业中性表述（STA-HCI、NOT-HCI、YORK-HCIT、ED-DI、WAR-BES、CMU-MHCI、UW-MHCID、GT-MS-HCI 及 15 个神经项目）。修正后可申组合 455→489（A 259 / B 134 / C 60 / D 36）：UBMS 43（A 30 / B 13）、UBIO 37（A 32 / B 5）、UBIF 40（全 A）、UPSY 58 不变；UCL 认知神经、帝国理工转化神经按官网“any scientific/medical discipline”开放给全部 14 个理科专业，牛津两个神经 MSc 同；其中仅属生命科学/心理方向可申的（UCL 脑与心智、UCL 临床神经、KCL 神经科学、剑桥基础与转化神经、帝国理工实验神经、UCL 认知神经、NUS HPP、港城大神经等）开放给 UBMS/UBIO/UBIP/UBIF/UPHS/UPSY。新增项目明细：UCL 脑与心智科学（2 年制，官网列 psychology，未修细胞神经须补入门模块）、UCL 临床神经科学、牛津 MSc Neuroscience（c.16 名额 / 234 申请）、牛津临床与治疗神经科学、剑桥基础与转化神经科学（认可学科明列 psychology）、剑桥脑健康与疾病（不限本科背景）、剑桥认知神经科学（2:1 不限专业，2027 入学已截止）、KCL 神经科学（生物学科 2:1，非生物学位个案考虑）、帝国理工实验神经科学 MRes、乔治城 MS Neuroscience、JHU MS Neuroscience（建议生物+化学+物理+微积分，判 C）、哥大 TC 神经科学与教育、BU 解剖与神经生物学（Vesalius）、港城大神经科学（Psychology 明列认可）、NUS 人类潜能与表现（应用神经科学方向）。新增模板 `neuro_bio`（B2/S1/R2，UPSY 76→B，单缺口为神经生物学深度）、`neuro_bio_chem`（+C1，UPSY 65→C）、`neuro_open`（不限背景，B1/S1/R1，UPSY 100→A）。UPSY 画像按 2026–27 培养方案重写（四学期研究方法与统计 S=2、心理/行为层面神经科学 B=1、无化学 C=0）。
  - 心理学（UPSY）扩充（2026-12-31）：新增 41 个可申项目 + 9 个转换型（共 50 个新目标，含 G5 补充 7 个：帝国理工 Translational Neuroscience MSc、UCL Language Sciences (Neuroscience of Language and Speech)、UCL Developmental and Educational Psychology、UCL Educational Neuroscience、UCL Psychological Science of Mental Health and Wellbeing in Education、牛津 MSc in Psychological Research、UCL Psychological Sciences 转换课程）——UCL（HCI 硕士接受心理学本科、临床精神健康科学、精神健康科学研究、认知神经科学）、KCL（精神健康研究、发展心理学与精神病理学、组织精神病学与心理学、儿童与青少年精神健康、临床神经科学）、爱丁堡（心理学研究、认知科学、人类认知神经心理学）、曼彻斯特（司法心理学与精神健康）、LSE 5 个心理与行为科学系项目、华威行为与经济科学（科学方向）、牛津实验心理学（研究型）、剑桥 MPhil Psychology、南安健康心理学、港大 3 个（心理学/临床心理学/应用心理学）、NTU 2 个（MSc Psychology、MA Applied Psychology）、CMU MHCI、UW MHCI+D、佐治亚理工 MS-HCI、NYU MA Psychology；英国 HCI 新增 4 个（圣安德鲁斯 Human Computer Interaction MSc、诺丁汉 Human Computer Interaction MSc、约克 MSc Human-Centred Interactive Technologies、爱丁堡 Design Informatics MSc），并把 UCL HCI 更正为 UCLIC 1 年制、英语 Level 4（IELTS 7.5/7.0）；新增模板 psych_clinical / psych_cogneuro / psych_org / psych_behav / psych_hci / psych_hci_design / psych_di / psych_prof / cogsci；BPS 转换课程（谢菲尔德、爱丁堡、诺丁汉、利兹、伯明翰、格拉斯哥 ×2、布里斯托）面向非心理学背景，对 UPSY 在页面上显示 X「不需申请」。
- GRE 政策按项目官网逐条写入「成绩/语言门槛提示」：斯坦福统计要求 General GRE、杜克统计 GRE 推荐不强制（不接受 GMAT）、JHU 生统/Emory 生统/JHU 生技不要求 GRE、斯坦福 MSE/MRes 不接受 GRE、UIUC/UCSD/UCLA MSE GRE 可选。
- 用 8 类理科能力（生物/医学 B、化学 C、物理 P、数学 M、统计/数据 S、编程/计算 D、环境/地球 E、研究/实验 R）做 0–2 级课程覆盖匹配；先按官网列出的「认可本科背景」划定可申范围（不在范围内判 X），再在可申范围内打分。
- 2026-12-30 商科页 GMAT/GRE 已按各校官网逐条复核：`required` 2、`required_for_specific` 16、`recommended` 32、`optional` 50、`not_required` 177。

## 目录结构

```text
.
├── index.html / majors.html / major.html / compare.html / masters.html / bmasters.html / smasters.html / about.html
├── assets/
│   ├── css/                 # 全站样式
│   ├── js/                  # 页面交互与渲染脚本
│   └── img/                 # 校徽、favicon 等图片
├── data/
│   ├── programmes.json      # 本科专业结构化数据（59 个专业）
│   ├── programmes.js        # programmes.json 的 window 导出，供页面直接加载
│   ├── masters.json         # 14 个工科专业 + 146 个硕士项目匹配数据
│   ├── bmasters.json        # 11 个商科专业 + 302 个商科硕士项目匹配数据
│   ├── smasters.json        # 14 个理科专业 + 134 个理科硕士项目匹配数据
│   ├── masters.js           # masters.json 的 window.MASTERS_DATA 导出
│   ├── bmasters.js          # bmasters.json 的 window.BMASTERS_DATA 导出
│   ├── smasters.js          # smasters.json 的 window.SMASTERS_DATA 导出
│   └── match_audit.md       # 匹配质量审计报告（audit_matches.py 生成）
├── scripts/
│   ├── build_masters.py     # 生成 masters.json / masters.js 的数据构建脚本
│   ├── build_bmasters.py    # 生成 bmasters.json / bmasters.js 的数据构建脚本
│   ├── bmasters_uk.py       # 商科英国 14 校 197 个项目数据模块
│   ├── build_smasters.py    # 生成 smasters.json / smasters.js 的数据构建脚本
│   ├── p1_enrich.py         # P1 数据增强：画像学分证据 evidence + 成绩门槛结构化 grade
│   └── audit_matches.py     # 匹配质量审计：复算三页等级/分数、输出矛盾/饱和/画像漂移清单
├── files/                   # 培养方案（Programme Specification）与就业报告 PDF
└── README.md
```

## 匹配数据字段说明（2026-12-30 起）

- `targets[].checked`：该项目的官网核对日期（2026-12-30），页面卡片底部显示；每个申请季全量复核后统一更新。
- `targets[].credit_gate`：工科项目中官网设 ECTS / 学分组别硬门槛者（9 个：ED-DS、TUM-ROBO、KTH 5 个、DTU 2 个）为 true；前端不显示百分比、显示「学分门槛未量化」并提示按官网逐项核算。
- `targets[].is_conv`：转换型 / 不限背景项目（工科 8 个 conversion_cs/align、商科 14 个 CONV）为 true；前端显示「不限背景 · 可申」，不显示 100%。
- `targets[].grade`：由 `gpa_lang` 抽取的结构化门槛 `{cls, ielts, toefl, gpa}`（仅摘录原文出现的数字），卡片显示为「成绩门槛」徽章；原文仍保留在 `gpa_lang`。
- `majors[].evidence`：按页内能力类别（工科 10 类 / 商科 8 类 / 理科 8 类）给出 `{r: 必修关联学分, o: 选修池上限学分, c: [[模块代码, 中文名, 学分, 'C'|'O'], ...]}`；由 `scripts/p1_enrich.py` 对 `data/programmes.json` 模块名做关键词归类（同一门课可计入多类），在专业画像面板「查看能力学分的课程支撑」展开查看。它是画像的课程级证据与选修池上限提示，画像 0–2 级仍以人工复核为准。关键词表含负关键词排除（NEGKEYS）；已知盲区：`programmes.json` 的 stages 仅含 Stage 2–4，Stage 1（大一）数学/物理等基础课不在扫描范围。
- `data/match_audit.md`：`scripts/audit_matches.py` 生成，含三页等级分布、A/100 分饱和、note 与等级矛盾候选（句级指向判定：同句=真矛盾候选，同段/泛述多为误伤）、画像等级 vs 必修关联学分漂移候选。已人工复核的漂移与句级矛盾分别在脚本 `DRIFT_ACK` / `CONFLICT_ACK` 中登记理由，审计时自动豁免。

## 画像口径与 2026-12-30 复核记录

- 画像语义：0–2 级按「必修口径 + 常见选修路径」综合判断；**单门课（含单门必修 2.5 学分）一般判 1，两门/≥5 学分才判 2**。
- 依据官方培养方案 PDF 修正的事实错误：ISA104（AI 应用设计，5 学分）在全部 8 个开设专业中均为 **必修**（原 note 误写为选修）→ UEST/UTEL/UEEA 的 A 画像 0→1；ADS203（信号与图像处理，5 学分）为 UAIT-TC **必修** → S 画像 0→1；嵌入式单门课的 UAIT-SIP/UINT/UMSE 的 B 画像 2→1（与 UAIT-TC 同证据对齐）。
- 关键词误命中修正：电磁/电磁学从 S（信号）移到 E（电子）；`analysis` 收窄为具体数学分析课（避免 Pharmaceutical Analysis 计入数学）；物理化学/药代动力学/bridging 通识课加负关键词不计入 P（物理）；高分子/生物材料不计入生物类；FYP（含 BUS303/MTH301 二选一）按必修计且只计一次；商科 Q 类补充 analytical/forecasting/modelling/optimisation/运筹/预测/建模。
- 理科 SHF-HMG（人类与分子遗传学）：官网认可学科不含药学，且要求修过遗传学——已将 SHF-HMG 从 UPHS 的 ALLOW 准入名单移除（准入由 `ALLOW` 统一生成 exclude，add() 里的 exclude 参数会被覆盖），UPHS/UCHM 判 X。

## 本地预览

在仓库根目录启动任意静态文件服务器即可（不要直接双击 HTML，部分页面需要加载本地数据脚本）：

```bash
python3 -m http.server 8123
# 打开 http://127.0.0.1:8123/index.html
```

## 更新硕士匹配数据

绝大多数硕士匹配内容都维护在 `scripts/build_masters.py` 中：

- `MAJORS`：14 个工科专业的课程画像与说明；
- `add(...)`：各目标项目，含学校、官网链接、背景、先修要求、均分 / 语言、选校提示、匹配模板与 `restrict`；
- `GRE` / `DEFAULT_GRE`：按项目 ID 维护 GRE 状态与细则；
- `SUMMARIES`：每个本科专业的手写方向总结。

商科硕士匹配数据维护在 `scripts/build_bmasters.py`：`CATS` 8 类商科能力、`TPL` 匹配模板（FIN / AF / ACC / ACCAN / ECON / FINEC / QFIN / FINTECH / BA / MKT / MKTAN / SCM / HRM / MGMT / IB / ESG / DIGI / ENT / REST / ACTU / ISM / WM / ACCS / CONV）、`MAJORS` 11 个商科专业画像、`S(...)` 按学校批量添加项目；新增英国 12 校的 197 个项目放在 `scripts/bmasters_uk.py`（由 `build_bmasters.py` 导入并调用 `add_uk(S, TPL)`）；美国 11 校 25 个项目放在 `scripts/bmasters_us.py`（由 `build_bmasters.py` 导入并调用 `add_us(S, TPL)`）。三张硕士匹配页（masters / bmasters / smasters）的 Step 2 卡片按学校分组，提供地区、学校、方向、关键词四个筛选条件与 A+B / C / 全部 / D+X 等级切换。

修改后执行：

```bash
python3 scripts/build_masters.py
python3 scripts/build_bmasters.py
```

脚本会依据自身位置定位 `data/`，同时重写 `data/masters.json` 与 `data/masters.js`（无需硬编码本机路径）。如果更新了静态资源，记得同步调整页面里的 `?v=YYYYMMDDx` 缓存版本号。

## 部署

站点目录为 `/var/www/xjtlu-major-atlas`，内容与仓库根目录一致（属主 `501:staff`）。由 systemd 单元 `xjtlu-major-atlas.service` 运行 `/usr/local/bin/xjtlu-atlas-server.py`——一个自定义 Python 静态文件服务器，监听 8000 端口，并为所有响应加 `Cache-Control: no-store, no-cache, must-revalidate`。因此**同步文件后无需重启服务**，页面也不会残留旧缓存；HTML 里的 `?v=YYYYMMDDx` 版本号只是多一层保险（本次已统一为 `20261230a`）。

常规更新流程：

1. 本地修改并自测页面；
2. 将变更文件同步到服务器站点目录，必要时刷新页面里的 `?v=YYYYMMDDx` 缓存版本号；
3. 用 `curl` 抽查线上文件 md5 与本地一致、关键页面返回 200；
4. 提交并推送到 GitHub `main` 分支。

2026-12-30 已同步三审修复后的 15 个文件（3 个页面 + 8 个 data 文件 + 4 个脚本/README）；更新前的站点备份在服务器 `/var/www/xjtlu-major-atlas.bak.20261230`。

## 数据来源与免责声明

- 本科专业信息、课程与培养目标整理自西交利物浦大学官网、培养方案（Programme Specification）及就业质量报告，原始文件见 `files/`。
- 硕士项目要求整理自各高校官网公开的 admission requirements / degree background / fee & English 页面；申请季政策可能变化，**最终以目标项目官网当年申请页为准**。
- 匹配分数只反映课程覆盖度，不构成录取预测或申请建议。

## 许可

本项目采用仓库根目录 `LICENSE` 中的许可协议。

## 26-27 全专业导览图数据（2027-01-01）

- 来源：用户提供的《26-27 全专业导览图.pdf》（2 页巨幅海报，已存入 `files/26-27全专业导览图.pdf`）。
- 提取方式：`scripts/build_guide.py` 读取 `scripts/guide_raw/` 下三份中间数据，输出 `data/guide.json` 与 `data/guide.js`（`window.GUIDE_DATA`）：
  - `stats_tables_all.json`：52 张「25-26 学年均分情况」表，PDF 文本层精确解析（各分数段人数之和 = 在读人数已全量校验，0 处不一致）；
  - `cards_final.json`：52 张专业卡片的先修课 / 额外录取要求 / 2+利物浦可选专业 / 往年录取分数（OCR 后人工校对，个别截断文本已在脚本 `CARD_PATCH` 中按原图修订）；
  - `mm_blocks4.json`：53 个思维导图块的 5 个字段（同一格式；原图本就没有的字段不补写，如高级工业人工智能块缺「常见职业」「申研方向」，土木、翻译块缺「申研方向」）。
- 覆盖：`guide.json` 共 54 个专业（51 个有卡片与统计表 + 心理学 / 影视制作等仅有导览图解读）；《26-27 全专业导览图》本身未收录 5 个专业：UEBS、UENB、UENG、UMKT、UTVP，其页面显示未收录提示。
- 土木两个方向（UCEN-CEE / UCEN-IAEM）共用同一张思维导图块，统计表「大三 / 大四」取自土木整体表、大一 / 大二取自各自方向表。
- `major.html` 板块顺序调整为：01 专业概览（含报考速览）→ 02 专业解读 · 26-27 全专业导览图 → 03 在读学生数据 · 25-26 学年均分情况 → 04 升学情况 → 05 课程结构 → 06 Stage 1 → 07 源文件（含导览图 PDF）→ 08 培养目标。
