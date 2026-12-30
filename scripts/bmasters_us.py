# -*- coding: utf-8 -*-
"""商科硕士匹配：美国商学院项目数据（2026-12-30 核对官网）。
筛选口径：仅保留 QS 2026 世界前 100 且 U.S. News 2026 全美前 50 的美国商学院（JHU QS 24 / BU 88 / UIUC 70；USC 为 U.S. News 全美第 28，按「美国前 50」保留）。
已移除：罗切斯特大学 Simon（U.S. News 全美第 46、QS 未进前 200）、马里兰大学 Smith（U.S. News 全美第 42、QS 未进前 100）。
由 scripts/build_bmasters.py 导入调用：add_us(S, TPL)。
每条项目字段：id / name / name_cn / field / tpl / background / prereq / note / url。
background、prereq 均为官网项目页 / 招生页原文要点的中文摘录（保守转述，具体以当年官网为准）。
"""


def add_us(S, TPL):
    # ================================================================ 约翰斯·霍普金斯大学 Carey 商学院（2 个项目）
    JHU_GPA = 'TOEFL 100 / IELTS 7.0 / PTE 70 / DET 130（preferred minimums）；非英文授课学位须提交；官网未公布最低 GPA'
    JHU_GRE = 'GMAT/GRE 可选提交（optional）；不提交不影响申请完整性'
    S('Johns Hopkins University', '约翰斯·霍普金斯大学（Carey 商学院）', '美国', JHU_GPA, JHU_GRE, 'optional', [
        dict(id='JHU-MFIN', name='MS in Finance', name_cn='金融学硕士', field='金融', tpl='FIN',
             background='认可学士学位（不限本科专业）；申请材料：简历、两篇文书、1 封推荐信、录制面试；GMAT/GRE 可选',
             prereq='官网偏好定量背景（微积分、统计等）；不限本科专业，金融/数学/统计/经济课程是加分项',
             note='STEM 指定项目（金融计量方向可获 STEM OPT 延长期）；UECF/UFDA 的金融 + 数学统计组合最对口；UACC 会计背景需补公司金融与定量课程；MBA 式课程含投资、公司金融、衍生品与计量。',
             url='https://carey.jhu.edu/programs/master-science/finance'),
        dict(id='JHU-MBAAI', name='MS in Business Analytics and Artificial Intelligence', name_cn='商业分析与人工智能硕士', field='商业分析', tpl='BA',
             background='认可学士学位（不限专业）；申请材料：简历、两篇文书、1 封推荐信、录制面试；GMAT/GRE 可选；1 年 36 学分、STEM 指定',
             prereq='官网未列硬性先修；必修含 Statistical Analysis、Business Analytics、Data Analytics、Operations Management 与 AI/ML 课程，偏好统计与编程基础',
             note='STEM 指定，华盛顿 DC 校区；UIMS/UFDA/UBAD 的统计 + 数据库/编程课程最匹配；纯会计/管理背景需补统计与编程。',
             url='https://carey.jhu.edu/programs/master-science/business-analytics-artificial-intelligence/full-time'),
    ])

    # ================================================================ 波士顿大学 Questrom 商学院（4 个项目）
    BU_GPA = '国际生须提交 TOEFL / IELTS / PTE（英语授课学位可免）；官网未公布统一最低分'
    BU_GRE = 'MS in Finance、MSBA、MiM、MSMFT 招生页均写明 GMAT/GRE 可选（optional），不提交不影响审理'
    S('Boston University', '波士顿大学（Questrom 商学院）', '美国', BU_GPA, BU_GRE, 'optional', [
        dict(id='BU-MSF', name='MS in Finance', name_cn='金融学硕士', field='金融', tpl='FIN',
             background='认可学士学位（不限本科专业，偏好商科/定量）；GMAT/GRE 可选；需录制视频文书',
             prereq='偏好公司金融、投资学、统计与数学课程',
             note='STEM 指定，CFA 课程体系对齐；UECF/UFDA 最对口；UACC 会计背景需补投资学与衍生品课程。',
             url='https://www.bu.edu/questrom/graduate-programs/specialty-masters-programs/ms-in-finance/'),
        dict(id='BU-MSBA', name='MS in Business Analytics', name_cn='商业分析硕士', field='商业分析', tpl='BA',
             background='认可学士学位（不限本科专业）；GMAT/GRE 可选；需提供编程/统计接触的证据',
             prereq='官网：偏好统计、微积分与编程（Python / R / SQL）基础',
             note='STEM 指定；UIMS/UFDA/UBAD 的数据与统计课程匹配；传统商科背景需补编程与建模课。',
             url='https://www.bu.edu/questrom/graduate-programs/specialty-masters-programs/ms-in-business-analytics/'),
        dict(id='BU-MIM', name='Master in Management (MiM)', name_cn='管理学硕士', field='管理', tpl='MGMT',
             background='官网：任何本科专业均可申（non-business degrees 为主要人群）；GMAT/GRE 可选',
             prereq='无硬性先修；面向非商科背景的设计，量化课程为非商科学生打基础',
             note='转换型管理学项目，与西浦商科背景重叠但可直接申；对 UBAD/UIBL/UMGT 最对口；所有商科专业均可作 A/B 档主申。',
             url='https://www.bu.edu/questrom/graduate-programs/specialty-masters-programs/ms-in-management/'),
        dict(id='BU-MSMFT', name='MS in Mathematical Finance & Financial Technology', name_cn='数学金融与金融科技硕士', field='金融科技', tpl='QFIN',
             background='认可学士学位；招生页：expected deep exposure to undergraduate mathematics, probability theory, statistics（微积分、线性代数、概率论、统计）',
             prereq='高等数学、概率论与数理统计（随机过程/微分方程优先）；GMAT/GRE 可选',
             note='STEM 指定，数学系与 Questrom 合办、录取难度高；仅 UFDA/UECF 的数理 + 金融组合相对接近，其他商科专业不建议作主申。',
             url='https://www.bu.edu/questrom/graduate-programs/specialty-masters-programs/ms-in-mathematical-finance-and-financial-technology/'),
    ])

    # ================================================================ 南加州大学 Marshall 商学院（5 个项目）
    USC_GPA = '国际生须提交 TOEFL 或 IELTS（按 USC English Language Proficiency policy 执行）；英语授课学位可豁免'
    USC_GRE = 'MSBA / MAcc / MS Marketing / MS GSCM 招生页均写明 GMAT/GRE not required；MS in Finance 为 optional'
    S('University of Southern California', '南加州大学（Marshall 商学院）', '美国', USC_GPA, USC_GRE, 'not_required', [
        dict(id='USC-MSF', name='MS in Finance', name_cn='金融学硕士', field='金融', tpl='FIN',
             background='认可学士学位（不限本科专业）；GMAT/GRE optional；Kira 视频面试按邀请',
             prereq='官网：偏好公司金融、投资学、会计、统计与定量课程；无硬性先修',
             note='STEM 指定、洛杉矶区位；UECF/UFDA 最对口；UACC 会计背景需补投资学与衍生品课程。',
             url='https://www.marshall.usc.edu/programs/graduate-programs/specialized-masters/ms-finance'),
        dict(id='USC-MSBA', name='MS in Business Analytics', name_cn='商业分析硕士', field='商业分析', tpl='BA',
             background='认可学士学位；不限本科专业但必须完成至少一门本科统计课程；工作经验 preferred 非必须；GMAT/GRE not required',
             prereq='官网：Prerequisites—至少一门本科统计课，须覆盖基础概率、概率分布等主题（可多门课合并覆盖）',
             note='STEM 指定；UIMS/UFDA/UBAD 的统计 + 编程课程匹配；统计课不达标的申请者需先补统计。',
             url='https://www.marshall.usc.edu/programs/graduate-programs/specialized-masters/ms-business-analytics'),
        dict(id='USC-MACC', name='Master of Accounting (MAcc)', name_cn='会计学硕士', field='会计', tpl='ACC',
             background='Summer Intensive 通道：任意本科专业、无需会计先修；Fall 开学需会计先修（财务会计、管理会计、中级会计 I/II、审计、税务）',
             prereq='Summer 通道无会计先修；Fall 通道要求 6 门会计课程；GMAT/GRE not required',
             note='UACC 全部会计核心课对口、可直接 Fall 入学；其他商科专业可走 Summer Intensive 会计转换通道。',
             url='https://www.marshall.usc.edu/programs/graduate-programs/accounting-masters/master-of-accounting'),
        dict(id='USC-MSMKT', name='MS in Marketing', name_cn='市场营销硕士', field='营销', tpl='MKTAN',
             background='认可学士学位（不限本科专业）；GMAT/GRE not required；Kira 视频面试按邀请',
             prereq='无硬性先修；偏好营销基础与数据分析课程',
             note='营销 + 分析方向；UBAD/UFDA 的营销与统计课程对口；其他商科专业需补营销基础。',
             url='https://www.marshall.usc.edu/programs/graduate-programs/specialized-masters/ms-marketing'),
        dict(id='USC-MSGSCM', name='MS in Global Supply Chain Management', name_cn='全球供应链管理硕士', field='供应链/运营', tpl='SCM',
             background='认可学士学位（不限本科专业）；GMAT/GRE not required',
             prereq='无硬性先修；偏好运营管理、统计/定量课程',
             note='供应链与运营方向：UIMS/UIBL/UFDA 的运营、物流与定量课程对口；纯会计/金融背景差距较大。',
             url='https://www.marshall.usc.edu/programs/graduate-programs/specialized-masters/ms-global-supply-chain-management'),
    ])

    # ================================================================ 伊利诺伊大学厄巴纳-香槟分校 Gies 商学院（1 个项目）
    UIUC_GPA = 'TOEFL / IELTS / Duolingo 须提交（英语授课学位可免）；GPA 由 Graduate College 按四分制计算（通常要求 ≥3.0/4.0）'
    UIUC_GRE = 'MS in Business Analytics 官网：GMAT/GRE optional（可选提交）'
    S('University of Illinois Urbana-Champaign', '伊利诺伊大学厄巴纳-香槟分校（Gies 商学院）', '美国', UIUC_GPA, UIUC_GRE, 'optional', [
        dict(id='UIUC-MSBA', name='MS in Business Analytics', name_cn='商业分析硕士', field='商业分析', tpl='BA',
             background='认可学士学位（不限本科专业）；偏好量化背景（微积分、统计、编程）；GMAT/GRE optional',
             prereq='官网未列硬性先修；偏好统计、微积分与编程（Python / R / SQL）基础',
             note='STEM 指定；UIMS/UFDA/UBAD 的统计 + 编程课程匹配；传统商科背景需补编程与统计建模。',
             url='https://giesbusiness.illinois.edu/graduate-hub/business-analytics/admissions'),
    ])


    # ================================================================ 纽约大学 Stern 商学院（1 个项目）
    NYU_GPA = '非英文授课学位须提交 TOEFL / IELTS / Duolingo（NYU 研究生院口径，官网未设统一最低分）；'
    NYU_GRE = 'MS in Accounting：GMAT/GRE 必须提交；豁免仅限美国四年制本科 GPA≥3.0 且本科为会计/金融/经济/商科等指定专业（境外学位不符合预先豁免）'
    S('New York University', '纽约大学（Stern 商学院）', '美国', NYU_GPA, NYU_GRE, 'required', [
        dict(id='NYU-MSA', name='MS in Accounting', name_cn='会计学硕士', field='会计', tpl='ACC',
             background='认可学士学位；须完成或计划完成 pre-enrollment 先修课（财务会计、管理会计、统计/数据分析、微观与宏观经济学）；GMAT/GRE 必须提交（境外学位不适用 GPA 3.0 预先豁免）；非 STEM',
             prereq='官网 pre-enrollment 先修：财务会计、管理会计、统计/数据分析、微观经济学、宏观经济学',
             note='纽约州 CPA 资格课程（1 年 30 学分，Tax / Financial Accounting & Assurance 两个 track）；UACC 的 ACC 全序列 + 经济/统计直接对口；非会计商科需补会计先修课。',
             url='https://www.stern.nyu.edu/programs-admissions/masters-programs/ms-accounting'),
    ])

    # ================================================================ 乔治城大学 McDonough 商学院（3 个项目）
    GT_GPA = '国际申请人须证明英语能力（TOEFL / IELTS / DET，按 McDonough 要求）；英语授课学位可申请豁免；官网未设最低 GPA'
    GT_GRE = '按项目而异：MSBA 为可选提交（optional）；MiM 在本科 GPA ≥3.2 时自动豁免 GMAT/GRE；MS in Global Real Assets 官网明确 No GMAT/GRE Required'
    S('Georgetown University', '乔治城大学（McDonough 商学院）', '美国', GT_GPA, GT_GRE, 'optional', [
        dict(id='GT-MIM', name='Master of Science in Management (MiM)', name_cn='管理学硕士', field='管理', tpl='MGMT', gre_status='required_for_specific',
             gre='官网：本科 GPA ≥3.2 的 MiM 申请人自动豁免 GMAT/GRE；低于 3.2 须提交',
             background='认可学士学位（不限专业，面向早期职业、非商科背景）；本科 GPA ≥3.2 自动豁免 GMAT/GRE；需视频文书、1 封推荐信',
             prereq='无硬性先修；管理通才课程，面向各专业',
             note='转换型管理硕士（10 个月）；UBAD/UIBL/UMGT 最对口，商科各专业均可作 A/B 档主申。',
             url='https://msb.georgetown.edu/masters-in-management/'),
        dict(id='GT-MSBA', name='Master of Science in Business Analytics', name_cn='商业分析硕士', field='商业分析', tpl='BA',
             gre='官网 FAQ：GRE/GMAT scores are optional，提交可增强申请；无最低 GPA 要求',
             background='认可学士学位（不限专业）；GMAT/GRE 可选；需简历、成绩单与英语能力证明；无官方最低 GPA',
             prereq='官网未列硬性先修；偏好统计与编程基础（SQL / Python / R）',
             note='华盛顿 DC，STEM 指定；UIMS/UFDA/UBAD 的统计 + 编程课最匹配；传统商科背景需补统计与编程。',
             url='https://msb.georgetown.edu/msba/'),
        dict(id='GT-GRA', name='Master of Science in Global Real Assets', name_cn='全球不动产与基础设施硕士', field='房地产', tpl='REST', gre_status='not_required',
             gre='官网：No GMAT/GRE Required',
             background='认可学士学位（不限专业）；官网：No GMAT/GRE Required；10 个月、含 3 个 Real Estate Clinic 实践项目（McDonough 与 Steers 中心合办）',
             prereq='无硬性先修；偏好房地产、金融、经济或工程/基础设施相关背景',
             note='房地产 + 基础设施投资方向：UECF/UFDA 的金融课程最对口；UACC/UBAD 需补金融与投资课程。',
             url='https://msb.georgetown.edu/masters-global-real-assets/'),
    ])

    # ================================================================ 加州大学洛杉矶分校 Anderson 商学院（2 个项目）
    UCLA_GPA = '国际生须 TOEFL 100（单项 Writing 25 / Speaking 24 / Reading 21 / Listening 17）或 IELTS 7.5'
    UCLA_GRE = 'MSBA 与 MFE 均要求 GMAT 或 GRE（MSBA 仅在特殊情况可申请豁免）'
    S('University of California, Los Angeles', '加利福尼亚大学洛杉矶分校（UCLA Anderson 商学院）', '美国', UCLA_GPA, UCLA_GRE, 'required', [
        dict(id='UCLA-MSBA', name='Master of Science in Business Analytics', name_cn='商业分析硕士', field='商业分析', tpl='BA',
             background='认可学士学位；须提交 GMAT/GRE（特殊情况可申请 waiver）；官网：expected a strong quantitative background；需 2 封推荐信',
             prereq='官网：至少线性代数、多元微积分与统计；有编程、微分方程、数值方法、高等统计与概率论者优先',
             note='STEM 指定，洛杉矶 + 硅谷就业圈；仅数学统计与编程都强的专业（UFDA/UIMS）相对接近；纯会计/管理背景不建议作主申。',
             url='https://www.anderson.ucla.edu/degrees/master-of-science-in-business-analytics'),
        dict(id='UCLA-MFE', name='Master of Financial Engineering', name_cn='金融工程硕士', field='金融', tpl='QFIN',
             background='认可学士学位；须提交 GMAT/GRE；官网与 MSBA 相同的定量先修预期；夏季入学、2 封推荐信',
             prereq='至少线性代数、多元微积分、统计；偏好编程、微分方程、数值方法与概率论',
             note='偏量化金融工程：仅 UFDA/UECF 的数理 + 金融组合相对接近；其他商科专业跨度大，不建议作主申。',
             url='https://www.anderson.ucla.edu/degrees/master-of-financial-engineering'),
    ])

    # ================================================================ 加州大学伯克利分校 Haas 商学院（1 个项目）
    UCB_GPA = 'TOEFL iBT ≥90 或 IELTS ≥7.0（英语授课学位可豁免）'
    UCB_GRE = '官网：MBA/PhD 之外，MFE 须提交 GMAT、GMAT Focus、GRE 或 GRE General Test at home'
    S('University of California, Berkeley', '加利福尼亚大学伯克利分校（Haas 商学院）', '美国', UCB_GPA, UCB_GRE, 'required', [
        dict(id='UCB-MFE', name='Master of Financial Engineering', name_cn='金融工程硕士', field='金融', tpl='QFIN',
             background='认可学士学位；须提交 GMAT/GRE；英语 TOEFL≥90 或 IELTS≥7.0；1 年制 STEM 项目',
             prereq='官网 Prerequisites：微积分（2 门）+ 线性代数 + 偏微分方程 + 数值分析 + 高等概率统计 + 编程（C++/Python）+ 金融基础课（成绩 B 以上）',
             note='Bay Area 量化金融强项项目，先修清单最硬：仅数学/统计/编程深度足够者（UFDA 等）可评估；其他商科专业跨度大，不建议作主申。',
             url='https://mfe.haas.berkeley.edu/admissions/requirements'),
    ])

    # ================================================================ 杜克大学 Fuqua 商学院（2 个项目）
    DUKE_GPA = '非英文母语者须提交 Duolingo（preferred）/ TOEFL iBT / IELTS Academic（官网未设统一最低分，建议 Duolingo 125 / IELTS 7.0 / TOEFL 95+）'
    DUKE_GRE = 'MQM 与 MMS 均要求 GMAT/GRE/SAT/ACT 之一；仅 4.0 制本科 GPA≥3.4 且修过量化课程者可申请豁免（须提交课程证据）'
    S('Duke University', '杜克大学（Fuqua 商学院）', '美国', DUKE_GPA, DUKE_GRE, 'required_for_specific', [
        dict(id='DUKE-MQM', name='MQM: Business Analytics', name_cn='量化管理硕士（商业分析方向）', field='商业分析', tpl='BA',
             gre='官网：接受 GMAT/GRE/SAT/ACT；4.0 制 GPA≥3.4 且修过统计/经济/金融/会计/微积分/数据分析/工科等量化课程者可申请 waiver',
             background='4 年制认可本科学位（不限专业，官网：all academic majors welcome）；偏好 STEM/商科/经济等定量专业；重视数学、统计、CS 课程成绩；10 个月、4 个 track（Finance / Marketing / Risk / Strategy）',
             prereq='官网：evidence of quantitative rigor——本科统计或微积分等量化课程成绩',
             note='STEM 指定、10 个月；UIMS/UFDA/UBAD 的统计 + 编程课匹配；纯会计背景需补统计与编程。',
             url='https://www.fuqua.duke.edu/programs/mqm-business-analytics'),
        dict(id='DUKE-MMS', name='MMS: Master of Management Studies', name_cn='管理学硕士', field='管理', tpl='MGMT',
             gre='官网：接受 GMAT/GRE/SAT/ACT，须提交其一；4.0 制 GPA≥3.4 可申请 waiver',
             background='认可学士学位（不限专业，pre-professional，建议全职工作经验不超过 2 年）；须提交 GMAT/GRE/SAT/ACT 之一（GPA≥3.4 可申请豁免）',
             prereq='官网：不设预修课程（建议有统计、微积分、金融等数理课程以增强量化能力证明）',
             note='转换型管理硕士（10 个月，10 个 track）；UBAD/UIBL/UMGT 最对口；其他商科专业均为可申的 A/B 档。',
             url='https://www.fuqua.duke.edu/programs/duke-mms'),
    ])

    # ================================================================ 德克萨斯大学奥斯汀分校 McCombs 商学院（3 个项目）
    UT_GPA = '国际生须提交 TOEFL / IELTS / Duolingo（官网未设统一最低分；常见参考 TOEFL 100 / IELTS 7.0）；英语授课学位可申请豁免'
    UT_GRE = '官网 FAQ：GMAT/GRE 对所有 Texas McCombs MS 项目均为 optional（不提交不不利）；GRE/GMAT 分数达 50–60 百分位以上者有竞争力'
    S('The University of Texas at Austin', '德克萨斯大学奥斯汀分校（McCombs 商学院）', '美国', UT_GPA, UT_GRE, 'optional', [
        dict(id='UT-MSBAAI', name='MS in Business Analytics and AI (On-Campus)', name_cn='商业分析与人工智能硕士', field='商业分析', tpl='BA',
             background='认可学士学位；GMAT/GRE optional；国际生须 TOEFL/IELTS/DET；10 个月、STEM 指定；该项目竞争最高（GRE/GMAT 建议 60 百分位以上）',
             prereq='官网：mathematical aptitude；偏好数学、统计与编程课程',
             note='STEM 指定、10 个月；UIMS/UFDA/UBAD 的统计 + 编程课匹配；商科其他背景需补统计与编程。',
             url='https://www.mccombs.utexas.edu/graduate/specialized-masters/ms-business-analytics-and-artificial-intelligence/on-campus/'),
        dict(id='UT-MSF', name='MS in Finance', name_cn='金融学硕士', field='金融', tpl='FIN',
             background='认可学士学位；GMAT/GRE optional；国际生须 TOEFL/IELTS/DET；10 个月、STEM 指定',
             prereq='偏好定量课程（微积分、统计）与金融/经济基础；官网会逐门核对成绩单上的定量与技术类课程',
             note='STEM 指定；UECF/UFDA 的金融 + 定量组合最对口；UACC 会计背景需补公司金融与投资学。',
             url='https://www.mccombs.utexas.edu/graduate/specialized-masters/ms-finance/'),
        dict(id='UT-MSMKT', name='MS in Marketing', name_cn='市场营销硕士', field='营销', tpl='MKTAN',
             background='认可学士学位；GMAT/GRE optional；国际生须 TOEFL/IELTS/DET；10 个月、STEM 指定',
             prereq='偏好营销基础、统计与数据分析课程',
             note='营销 + 分析方向：UBAD/UECF 的营销与统计课程对口；其他商科专业需补营销基础。',
             url='https://www.mccombs.utexas.edu/graduate/specialized-masters/ms-marketing/'),
    ])

    # ================================================================ 西北大学 Kellogg 商学院（1 个项目）
    NU_GPA = '国际申请人须提交 TOEFL / IELTS / Duolingo（按 Kellogg MiM 要求，英语授课学位可申请豁免）'
    NU_GRE = '官网：MiM 须提交 GMAT/GRE；仅西北大学本科生或 4.0 制本科 GPA≥3.4 者豁免'
    S('Northwestern University', '西北大学（Kellogg 商学院）', '美国', NU_GPA, NU_GRE, 'required_for_specific', [
        dict(id='NU-MIM', name='Master in Management (MiM)', name_cn='管理学硕士', field='管理', tpl='MGMT',
             background='官网：面向在职经验 <2 年的应届生或近期毕业生（2025 年 1 月前毕业者不适用）；任何本科专业（官网：STEM、文理等非商科背景最理想，也欢迎所有背景）；须提交 GMAT/GRE（仅西北本科生或 4.0 制 GPA≥3.4 豁免）',
             prereq='无硬性先修；核心商科基础课 + 量化训练，面向各专业',
             note='Kellogg 的 pre-experience 管理硕士（10 周 + 暑期 + 秋季）；UBAD/UIBL/UMGT 最对口；商科各专业均可作 A/B 档主申。',
             url='https://www.kellogg.northwestern.edu/programs/master-in-management/'),
    ])
