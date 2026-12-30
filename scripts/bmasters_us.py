# -*- coding: utf-8 -*-
"""商科硕士匹配：美国商学院项目数据（2026-12-30 核对官网）。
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

    # ================================================================ 罗切斯特大学 Simon 商学院（4 个项目）
    ROC_GPA = 'TOEFL 100 / IELTS 7.5（建议，小分 7+）；英语授课学位可免；官网未公布最低 GPA'
    ROC_GRE = '官网 FAQ：No GMAT/GRE score required（全日制 MS 不要求 GMAT/GRE）；可自愿提交作为加分'
    S('University of Rochester', '罗切斯特大学（Simon 商学院）', '美国', ROC_GPA, ROC_GRE, 'not_required', [
        dict(id='ROC-MSF', name='MS in Finance', name_cn='金融学硕士', field='金融', tpl='FIN',
             background='认可学士学位（不限本科专业）；不要求 GMAT/GRE；需提交文书与视频面试',
             prereq='无硬性先修；偏好数学/定量课程（微积分、统计）与金融基础课',
             note='STEM 指定、以量化金融见长；UECF/UFDA 的金融 + 统计最对口；UACC/UECO 需补公司金融与投资学。',
             url='https://simon.rochester.edu/programs/full-time-ms-in-finance'),
        dict(id='ROC-MSBA', name='MS in Business Analytics', name_cn='商业分析硕士', field='商业分析', tpl='BA',
             background='认可学士学位（不限本科专业）；不要求 GMAT/GRE；需提交文书与视频面试',
             prereq='无硬性先修；偏好统计与编程基础（Python / R / SQL）',
             note='STEM 指定；UIMS/UFDA/UBAD 的统计 + 编程课匹配；商科其他专业需补编程与统计建模。',
             url='https://simon.rochester.edu/programs/full-time-ms-in-business-analytics'),
        dict(id='ROC-MSAC', name='MS in Accountancy', name_cn='会计学硕士', field='会计', tpl='ACC',
             background='认可学士学位；会计背景本科生可申、也接受少量非会计背景；不要求 GMAT/GRE',
             prereq='官网：需完成财务会计原理、管理会计原理等基础会计课程（非会计背景可先修或选 extended track）',
             note='UACC 的财务会计、管理会计、审计、税务全序列直接对口；UECF/UFDA 金融背景需补会计核心课。',
             url='https://simon.rochester.edu/programs/full-time-ms-in-accountancy'),
        dict(id='ROC-MSMA', name='MS in Marketing Analytics', name_cn='市场营销分析硕士', field='营销', tpl='MKTAN',
             background='认可学士学位（不限本科专业）；不要求 GMAT/GRE',
             prereq='无硬性先修；偏好统计/数据分析与营销基础（STP、消费者行为、定价）',
             note='STEM 指定，营销 + 定量分析组合；UBAD/UFDA 的营销与统计课程对口；UACC 等纯会计/金融背景需补营销基础。',
             url='https://simon.rochester.edu/programs/full-time-ms-in-marketing-analytics'),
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

    # ================================================================ 马里兰大学帕克分校 Smith 商学院（4 个项目）
    UMD_GPA = '非美国/非英语授课学位须提交 TOEFL 或 IELTS（研究生院口径，官网未列统一最低分）'
    UMD_GRE = '官网：所有商科硕士要求 GMAT/GRE，会计（MSA）与管理学研究（MiM）除外；BA&AI/金融等可申请豁免（量化学位 GPA 3.2/4 或 24 个月相关工作经验）'
    S('University of Maryland, College Park', '马里兰大学帕克分校（Smith 商学院）', '美国', UMD_GPA, UMD_GRE, 'required_for_specific', [
        dict(id='UMD-MSBA', name='MS in Business Analytics & AI', name_cn='商业分析与人工智能硕士', field='商业分析', tpl='BA',
             background='认可学士学位（不限专业，官网：regardless of your undergraduate major，文理背景均可）；需修过项目相关课程；GMAT/GRE 可申请豁免（量化学位 GPA 3.2/4 或 24 个月相关工作经验）',
             prereq='官网未列硬性先修（提供 Analytics Bridge 数理与编程衔接课）；偏好统计、微积分与编程接触',
             note='STEM 指定、华盛顿特区就业圈；UIMS/UFDA/UBAD 的统计 + 编程课程匹配；非量化背景需补统计与编程。',
             url='https://www.rhsmith.umd.edu/programs/business-masters/academics/business-analytics-ai-person'),
        dict(id='UMD-MSF', name='MS in Finance', name_cn='金融学硕士', field='金融', tpl='FIN',
             background='认可学士学位（偏好定量背景）；GMAT/GRE required，可申请豁免（量化学位 GPA 3.2/4 + 或 24 个月相关工作经验）',
             prereq='官网：偏好定量课程（微积分、统计、会计与金融基础）',
             note='STEM 指定；UECF/UFDA 最对口；UACC 会计背景需补公司金融与定量课程。',
             url='https://www.rhsmith.umd.edu/programs/business-masters/academics/finance'),
        dict(id='UMD-MSA', name='MS in Accounting', name_cn='会计学硕士', field='会计', tpl='ACC',
             background='认可学士学位；官网：会计硕士（MSA）不要求 GMAT/GRE；会计背景本科生可直接申',
             prereq='需完成会计核心先修（财务会计、管理会计、审计、税务等，官网列有先修清单）',
             note='UACC 的会计核心课全序列对口；其他商科专业需补 4–6 门会计先修。',
             url='https://www.rhsmith.umd.edu/programs/business-masters/academics/accounting'),
        dict(id='UMD-MIM', name='MS in Management Studies (MiM)', name_cn='管理学研究硕士', field='管理', tpl='MGMT',
             background='认可学士学位（不限专业，面向早期职业/转换型申请者）；官网：MiM 不要求 GMAT/GRE',
             prereq='无硬性先修；管理通才课程',
             note='转换型管理项目：UBAD/UIBL/UMGT 最对口；商科各专业均为 A/B 档可申。',
             url='https://www.rhsmith.umd.edu/programs/business-masters/academics/management-studies'),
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
