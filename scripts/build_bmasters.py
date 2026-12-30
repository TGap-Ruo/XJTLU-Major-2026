#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""构建商科硕士申请匹配数据（data/bmasters.json / bmasters.js）。
数据来源：各商学院官网硕士项目页（2026-12-30 核对）+ 西浦 11 个商科专业培养方案模块表。
评估逻辑与 masters.html 相同：匹配度 = Σ(权重 × min(本科等级/要求等级, 1)) / Σ权重。
"""
import json, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(ROOT, 'data')

CATS = {
    'Q': '数学与统计',
    'E': '经济学原理',
    'F': '金融与财务',
    'A': '会计与审计',
    'M': '管理/战略/运营',
    'K': '市场营销',
    'D': '数据分析与编程',
    'R': '研究方法与论文',
}

# ---------------------------------------------------------------- 模板（官网先修要求 -> 8 类能力）
# req: 该方向硕士典型要求的覆盖等级（2 强 / 1 基础）；weights: 相对重要性，同一模板内合计 100
TPL = {
    'FIN':     ({'Q': 2, 'F': 2}, {'Q': 40, 'F': 60}),
    'AF':      ({'A': 2, 'F': 2, 'Q': 1}, {'A': 35, 'F': 35, 'Q': 30}),
    'ACC':     ({'A': 2, 'F': 1}, {'A': 70, 'F': 30}),
    'ACCAN':   ({'A': 2, 'D': 1, 'Q': 1}, {'A': 50, 'D': 30, 'Q': 20}),
    'ECON':    ({'E': 2, 'Q': 2}, {'E': 50, 'Q': 50}),
    'ECONA':   ({'E': 1, 'Q': 1}, {'E': 55, 'Q': 45}),
    'FINEC':   ({'E': 1, 'F': 2, 'Q': 2}, {'E': 20, 'F': 45, 'Q': 35}),
    'QFIN':    ({'Q': 2, 'F': 2}, {'Q': 65, 'F': 35}),
    'FINTECH': ({'D': 2, 'F': 1, 'Q': 1}, {'D': 55, 'F': 25, 'Q': 20}),
    'BA':      ({'D': 2, 'Q': 1, 'M': 1}, {'D': 50, 'Q': 30, 'M': 20}),
    'MKT':     ({'K': 1, 'M': 1}, {'K': 60, 'M': 40}),
    'MKTAN':   ({'K': 1, 'D': 2, 'Q': 1}, {'K': 35, 'D': 45, 'Q': 20}),
    'SCM':     ({'M': 2, 'Q': 1, 'D': 1}, {'M': 50, 'Q': 30, 'D': 20}),
    'HRM':     ({'M': 2, 'D': 1}, {'M': 70, 'D': 30}),
    'MGMT':    ({'M': 1, 'K': 1, 'E': 1, 'F': 1, 'Q': 1}, {'M': 52, 'K': 12, 'E': 12, 'F': 12, 'Q': 12}),
    'IB':      ({'M': 1, 'E': 1, 'K': 1, 'F': 1}, {'M': 40, 'E': 20, 'K': 20, 'F': 20}),
    'ESG':     ({'M': 1, 'F': 1, 'E': 1}, {'M': 45, 'F': 30, 'E': 25}),
    'DIGI':    ({'M': 1, 'D': 2}, {'M': 50, 'D': 50}),
    'ENT':     ({'M': 1, 'K': 1}, {'M': 70, 'K': 30}),
    'REST':    ({'E': 1, 'F': 1, 'Q': 1}, {'E': 30, 'F': 45, 'Q': 25}),
    'ACTU':    ({'Q': 2, 'F': 1, 'E': 1}, {'Q': 65, 'F': 20, 'E': 15}),
    'ISM':     ({'D': 2, 'M': 1}, {'D': 55, 'M': 45}),
}

GRE_LABELS = {
    'required': '必须提交 GRE',
    'required_for_specific': '部分申请人必须 GRE',
    'recommended': '推荐但不强制',
    'optional': '可选提交',
    'not_required': '明确不要求',
    'not_seen': '官网未列 GRE',
}

# ---------------------------------------------------------------- 11 个商科专业画像（0-2 级）
MAJORS = [
    {
        'code': 'UACC', 'cn': '会计学', 'school': '西浦国际商学院（IBSS）', 'campus': '苏州', 'degree': 'BMan',
        'profile': {'Q': 1, 'E': 1, 'F': 1, 'A': 2, 'M': 1, 'K': 0, 'D': 1, 'R': 1},
        'note': '会计课程覆盖最完整：财务会计、管理会计、审计、税务、财务报告、公司报告与分析、会计舞弊等 15 门以上 ACC 课，会计与审计直接对外部报表与鉴证（A=2）；财务管理/企业金融（FIN301）只构成金融基础（F=1），没有投资学、衍生品与风险管理课；定量只有“定量方法”与“会计与金融计量经济学”两门（Q=1）；ACC102 人工智能驱动的数据分析 + 会计数据分析 + 会计高级信息系统属于数据分析应用，无编程/数据库课（D=1）；整个培养方案没有市场营销课程（K=0）。',
        'summary': '主申 MSc Accounting / Accounting & Finance / Accounting Analytics（HKU、HKUST、CUHK、NUS、NTU、Warwick、Manchester、LSE、Imperial、UCL、Edinburgh、Bristol、Glasgow 都有对口项目）。MSc Finance 只到有条件：Warwick 的 Finance 明确列出数学/统计/物理/计算机等定量学位，会计学位需另补定量证明；纯数据/Business Analytics 类项目需要补编程与统计。市场营销类项目跨度大，不建议主申。',
    },
    {
        'code': 'UIBL', 'cn': '国际商务（含语言）', 'school': '西浦国际商学院（IBSS）', 'campus': '苏州', 'degree': 'BMan',
        'profile': {'Q': 1, 'E': 1, 'F': 1, 'A': 0, 'M': 2, 'K': 1, 'D': 1, 'R': 1},
        'note': '管理类课程覆盖最广：跨国管理、人力资源管理、国际劳资关系、企业社会责任、战略管理与商业政策、国际人力资源管理、亚太商业，且配套 8 级日语/西班牙语（M=2，只有 UIBL 有真正的语言序列）；仍无一门会计课（A=0）；量化只有“管理研究中的定量研究方法”（Q=1）；金融只有 FIN102 金融学基础一门（F=1）；数据分析只有 IOM105 管理决策中的人工智能一门入门课（D=1）。',
        'summary': '主申 MSc International Business / International Management / Management（Warwick、Manchester、UCL、KCL、Edinburgh、Bristol、Glasgow、HKU、CUHK、NUS、NTU 都有对口项目），多语言背景在港新项目与 CEMS 方向有辨识度。会计金融类项目只能到有条件：无会计课、金融仅一门导论。金融硕士与商业分析硕士基本不在射程内。',
    },
    {
        'code': 'UBAD', 'cn': '工商管理', 'school': '西浦国际商学院（IBSS）', 'campus': '苏州', 'degree': 'BMan',
        'profile': {'Q': 1, 'E': 1, 'F': 1, 'A': 1, 'M': 2, 'K': 2, 'D': 1, 'R': 1},
        'note': '典型的通才结构：管理/组织/战略/运营/项目管理/创业 10 门以上（M=2），市场营销 5 门（基础、市场调研、服务营销、营销战略、企业传播，K=2）；会计只有 ACC105、金融只有 FIN102 两门导论（A=1、F=1）；定量仅 IOM121 商业统计（Q=1）；数据只有 IOM105 一门 AI 决策导论（D=1）。',
        'summary': '走 MSc Management / Marketing / Marketing & Strategy / Entrepreneurship / Digital Transformation 这类通才项目最合适（Warwick、Manchester、UCL、KCL、Edinburgh、Bristol、Leeds、Birmingham、HKU、CUHK、NUS 都有）。会计金融、经济、商业分析类项目属于有条件或跨度大：缺中级会计/金融/计量课程。',
    },
    {
        'code': 'UMKT', 'cn': '市场营销（2025/26 版）', 'school': '西浦国际商学院（IBSS）', 'campus': '苏州', 'degree': 'BMan',
        'profile': {'Q': 1, 'E': 1, 'F': 1, 'A': 1, 'M': 2, 'K': 2, 'D': 1, 'R': 1},
        'note': '营销课程纵深最完整：消费者行为、整合营销传播、零售营销、网络营销、服务营销、市场调研、国际营销、关系营销、营销战略、企业传播等（K=2）；管理基础课与 UBAD 共用（M=2）；无任何数据/编程课，仅 IOM105 一门 AI 决策导论（D=1）；定量只有 IOM121 商业统计（Q=1）。',
        'summary': '主申 MSc Marketing / Marketing & Strategy / Marketing & Consumer Behaviour（Warwick、Manchester、HKU、CUHK 对口）。营销分析类项目（Marketing Analytics / Marketing Science）需要补统计与编程课，目前到有条件；金融、会计、经济硕士不建议作为主申方向。',
    },
    {
        'code': 'UDIM', 'cn': '数字与智能营销', 'school': '西浦国际商学院（IBSS）', 'campus': '苏州', 'degree': 'BMan',
        'profile': {'Q': 1, 'E': 1, 'F': 1, 'A': 1, 'M': 1, 'K': 2, 'D': 1, 'R': 1},
        'note': '营销课程（K=2）与 UMKT 同源，另加品牌管理、社交媒体营销、营销智能与应用；数据类课程明显比 UMKT 多：数据分析导论、数据驱动营销、数据可视化、营销智能、AI 与大数据等 5 门以上，但全部是营销/商业应用课，没有编程、数据库、机器学习或统计推断课程（D=1，不给 2 级）；管理与 UMKT 基本相同（M=1）。',
        'summary': '主申 MSc Marketing / Digital Marketing / Marketing Analytics 方向（WDIM 的“数据可视化 + 数据驱动营销 + 数据分析导论”在营销分析类项目里有优势）。若目标是 Business Analytics 或金融科技，仍缺 Python/SQL 与概率统计，只能到有条件。',
    },
    {
        'code': 'UHRP', 'cn': '人力资源管理（人力与人才分析）', 'school': '西浦国际商学院（IBSS）', 'campus': '苏州', 'degree': 'BMan',
        'profile': {'Q': 1, 'E': 1, 'F': 1, 'A': 1, 'M': 2, 'K': 1, 'D': 1, 'R': 1},
        'note': '人力资源课程覆盖完整：人才配置、学习培训与发展、绩效管理、薪酬激励、人员管理、国际 HRM、组织变革、多元化、劳动法、战略与数据驱动 HRM、决策心理学（M=2，且是 11 个专业里 HR 专业课最多的）；分析类课程有数据分析导论、数据驱动营销、管理者数据可视化（D=1，无编程与统计推断）；市场营销只有基础与服务营销、市场调研（K=1）。',
        'summary': '主申 MSc Human Resource Management / HRM & Employment Relations / Business Psychology / Organisational Psychology（方向对口，Manchester、NUS HCMA 等项目直接匹配），也适合 Management 通才项目。会计金融与经济学硕士只到有条件或跨度大。',
    },
    {
        'code': 'UECO', 'cn': '经济学', 'school': '西浦国际商学院（IBSS）', 'campus': '苏州', 'degree': 'BEcon',
        'profile': {'Q': 2, 'E': 2, 'F': 1, 'A': 1, 'M': 1, 'K': 0, 'D': 1, 'R': 1},
        'note': '经济理论（微观/宏观导论 + 中级 I/II + 高级宏观 + 数理经济学 + 博弈论 + 行为/实验经济学，E=2）与定量（经济与商业数学、统计实践、计量经济学 I/II、高级计量、动态方法，Q=2）是 11 个专业里最完整的经济学序列；金融只有精要、财务管理、金融科技、企业金融、金融经济学等导论到中级课程（F=1，无投资学/衍生品/风险）；会计两门、营销为零（K=0）；论文为 BUS303。',
        'summary': '主申 MSc Economics / Economics & Finance / Finance & Economics / 经济政策类项目（HKU MEcon、HKUST MSc Econ、CUHK、Warwick、Manchester、LSE、UCL、Edinburgh、Bristol、Glasgow 都可）。金融类项目到基本匹配：Warwick 的 Finance/Economics 要求强数学统计背景，UECO 的计量与数理序列可以部分支撑，但投资学、公司金融上限只到中级；会计与管理类为通才/有条件路线。',
    },
    {
        'code': 'UECF', 'cn': '经济与金融', 'school': '西浦国际商学院（IBSS）', 'campus': '苏州', 'degree': 'BEcon',
        'profile': {'Q': 2, 'E': 2, 'F': 2, 'A': 1, 'M': 1, 'K': 0, 'D': 1, 'R': 1},
        'note': '经济 + 金融双主线：中级微观/宏观、高级宏观、数理经济学、博弈论、货币经济学、金融经济学（E=2）；公司金融、金融工具、投资学、金融风险管理、金融计量经济学、金融科技（F=2），是 11 个专业里唯一同时具备投资学与公司金融；概率论与数理统计 + 计量经济学 + 金融计量（Q=2）；会计 3 门（A=1）；仅一门数据分析入门（ACC102，D=1）；无营销课（K=0）。',
        'summary': '主申 MSc Finance / Economics & Finance / Financial Economics / Financial Risk / Investment 类项目（HKU MFin、HKUST MFin、CUHK MScFin、NUS MScFin、Warwick MSc Finance / Finance & Economics、Manchester MSc Finance、LSE MSc Finance、Imperial MSc Finance、UCL MSc Finance、Edinburgh、Bristol、Glasgow 都对口）。Quantitative Finance / Financial Engineering 属于基本匹配但数学深度不如数学/工程背景。会计与营销类项目不建议主申。',
    },
    {
        'code': 'UFDA', 'cn': '金融学（金融与数据分析）', 'school': '西浦国际商学院（IBSS）', 'campus': '苏州', 'degree': 'BSc',
        'profile': {'Q': 2, 'E': 1, 'F': 2, 'A': 1, 'M': 1, 'K': 0, 'D': 2, 'R': 1},
        'note': '金融与数据双核：公司金融、财务管理、投资学、衍生证券、金融风险管理、量化投资、银行业与金融体系、国际金融、金融科技（F=2）；Python 数据分析、计算方法（Python）、金融大数据管理、商业数据可视化、金融文本分析、金融数据挖掘、金融机器学习、区块链、AI 与数字金融分析（D=2，是 11 个专业里编程与机器学习数据课程最多的）；定量为定量方法 + 计量 I/II（Q=2）；会计只有财务会计导论与财务报告 I（A=1）；无营销课（K=0）。',
        'summary': '主申 MSc Finance / Financial Technology / Quantitative Finance / Financial Analytics / Business Analytics 的金融方向（HKU MFFinTech、HKUST MSc Fintech、CUHK MScFin、NUS MScFin、Warwick MSc Finance / FinTech、Manchester MSc Quantitative Finance、Imperial MSc Risk Management & Financial Engineering、UCL MSc Finance、LSE MSc Finance & Private Equity、Edinburgh、Bristol、Glasgow 均对口）。纯 Economics 项目到基本匹配（只有一门风险与不确定性经济学）；会计管理类不建议主申。',
    },
    {
        'code': 'UIMS', 'cn': '信息管理与信息系统', 'school': '西浦国际商学院（IBSS）', 'campus': '苏州', 'degree': 'BMan',
        'profile': {'Q': 1, 'E': 1, 'F': 1, 'A': 1, 'M': 2, 'K': 1, 'D': 2, 'R': 1},
        'note': '数据与系统课程是 11 个专业里最重的：数据库系统、高级数据库、Java、面向对象进阶、软件工程 I/II、算法基础、商业智能、商业大数据分析、大数据分析、机器学习、网络安全、电子商务系统/技术（D=2，同时有编程、数据库与机器学习）；管理侧有信息系统项目管理、数字化、电商模式与战略、创业（M=2）；经济/金融/会计各 1-2 门（E=1、F=1、A=1）；营销只有 e-Marketing 与国际营销两门选修（K=1）。',
        'summary': '主申 MSc Business Analytics / Information Systems Management / FinTech / Digital Innovation / E-commerce 方向（HKUST MSc ISM、CUHK MSc ISTM、NUS MSBA、Warwick BA & AI、Manchester BA & AI、UCL MSc Business Analytics、Imperial MSc Business Analytics、Edinburgh、Bristol、Leeds、Nottingham、Durham 对口）。管理通才与营销项目也能匹配；纯金融硕士（投资/衍生品）与会计硕士只到有条件——缺中级金融与会计核心课。',
    },
    {
        'code': 'USCM', 'cn': '供应链管理（智能供应链）', 'school': '智能金融与商业学院（太仓）', 'campus': '太仓', 'degree': 'BMan',
        'profile': {'Q': 2, 'E': 0, 'F': 1, 'A': 1, 'M': 2, 'K': 1, 'D': 1, 'R': 1},
        'note': '供应链全链路：供应链运营、需求预测、生产计划与控制、库存与仓储、采购与谈判、物流与分销、供应链金融、供应链建模与优化、供应链数字化、精益/质量/流程/项目管理、SAP/ERP（M=2）；定量管理课程（管理科学分析工具、需求预测、库存建模、供应链建模与优化，Q=2）；数据类有商业应用编程、数据挖掘应用、数据可视化与数据分析、工业互联网，但均为 2.5 学分短课且无机器学习/统计推断（D=1，不给 2 级）；无经济学课程（E=0）；金融与管理会计各一门 2.5 学分短课（F=1、A=1）。',
        'summary': '主申 MSc Supply Chain / Operations / Logistics / Project Management 与 Management、Business Analytics（偏运营分析）方向（HKUST MSc GO、Warwick、Manchester MSc Operations, Project & SCM、CUHK、NUS、Warwick WMG、Bristol、Leeds、Nottingham、Durham 等）。经济学与纯金融、会计项目跨度大：无经济学课程、金融仅一门短课；若申 BA，需要补统计与编程。',
    },
]

T = []
def add(**kw):
    T.append(kw)

def S(uni, uni_cn, country, gpa_lang, gre, gre_status, items):
    for it in items:
        add(uni=uni, uni_cn=uni_cn, country=country, gpa_lang=gpa_lang, gre=gre, gre_status=gre_status, **it)

# ================================================================ 香港大学 HKU Business School（12 个项目）
HKU_GPA = 'IELTS 6.0（各单项≥5.5）/ TOEFL 80（2026-01-21 前考）或新分制 4.5；本科全英文授课可免'
HKU_GRE = '不要求 GMAT/GRE；良好的 GMAT/GRE 会被 favorable 考虑，边缘案例有帮助'
S('The University of Hong Kong', '香港大学', '中国香港', HKU_GPA, HKU_GRE, 'optional', [
    dict(id='HKU-MACC', name='Master of Accounting', name_cn='会计学硕士', field='会计', tpl='ACC',
         background='认可学士学位（不限本科专业），两名推荐人（至少一名学术推荐人并附校网主页链接）',
         prereq='官网：多数项目不设本科专业限制；会计/商科背景有优势，也可作为会计转专业通道',
         note='课程含财务会计、审计、税务、商业法、会计分析、公司治理等；与 UACC 的 ACC103/104/203/204/206/303/305/307 直接衔接；也开设会计分析与管理方向选修。',
         url='https://masters.hkubs.hku.hk/our-programmes/master-of-accounting/'),
    dict(id='HKU-MAA', name='Master of Accounting Analytics', name_cn='会计分析硕士', field='会计', tpl='ACCAN',
         background='认可学士学位（不限专业）；两名推荐人',
         prereq='无硬性先修；建议有会计与统计/编程基础（课程含统计与机器学习模型、Python 应用）',
         note='会计 + 数据分析交叉项目：UACC 的 ACC102 人工智能数据分析、ACC309 会计数据分析、ACC210 会计高级信息系统直接对口；UFDA/UIMS 数据强但需补会计核心。',
         url='https://masters.hkubs.hku.hk/our-programmes/master-of-accounting-analytics/'),
    dict(id='HKU-MAIB', name='Master of Artificial Intelligence in Business', name_cn='商业人工智能硕士', field='商业分析', tpl='BA',
         background='认可学士学位（不限专业）；两名推荐人',
         prereq='无硬性先修；课程含 Advanced Python Programming、机器学习与商业应用，偏好有数理/编程接触',
         note='2026/27 新项目：AI 战略、商业应用与 Python 编程并重。UIMS（数据库、Java、机器学习、商业大数据分析）最对口；UFDA 的 Python/机器学习课程同样匹配。',
         url='https://masters.hkubs.hku.hk/our-programmes/master-of-artificial-intelligence-in-business/'),
    dict(id='HKU-MECON', name='Master of Economics', name_cn='经济学硕士', field='经济', tpl='ECON',
         background='认可学士学位；两名推荐人；设 Advanced Research Stream（需两页研究陈述）',
         prereq='官网未强制本科经济学专业，但课程从微观/宏观/计量起步，偏好经济学或强数理背景',
         note='项目对微观、宏观、计量三件套要求最硬：UECO/UECF 的中级微观宏观 + 计量 I/II + 数理经济学直接对口；其他商科专业仅入门经济学，难以支撑。',
         url='https://masters.hkubs.hku.hk/our-programmes/master-of-economics/'),
    dict(id='HKU-MFWM', name='Master of Family Wealth Management', name_cn='家族财富管理硕士', field='金融', tpl='WM',
         background='认可学士学位（不限专业）；两名推荐人；申请需提交约 300 词短文',
         prereq='无硬性先修；偏好有金融/商科/法律或家族企业背景',
         note='家族企业治理 + 财富管理交叉：UECF/UFDA 金融背景最对口，UBAD/UIBL 的管理与战略课可作为管理侧支撑。',
         url='https://masters.hkubs.hku.hk/our-programmes/master-of-family-wealth-management/'),
    dict(id='HKU-MFIN', name='Master of Finance', name_cn='金融学硕士', field='金融', tpl='FIN',
         background='认可学士学位（不限专业）；两名推荐人；GMAT/GRE 非必需但有利',
         prereq='官网：不限本科专业，但课程为定量交叉学科（统计、数学、编程 + 金融），偏好数理/金融背景；设公司金融、金融工程、风险管理三个方向',
         note='两个学年制、三方向（公司金融 / 金融工程 / 风险管理），CFA/FRM 对接。UECF、UFDA 对口；UECO 因缺投资学与衍生品，只到基本匹配。',
         url='https://masters.hkubs.hku.hk/our-programmes/master-of-finance/'),
    dict(id='HKU-MFFT', name='Master of Finance in Financial Technology', name_cn='金融科技硕士（金融学）', field='金融科技', tpl='FINTECH',
         background='认可学士学位（不限专业）；两名推荐人；官网明确 computer science、工程、数学、物理、统计等背景 highly preferred',
         prereq='偏好编程与数学背景（课程含 Derivatives、Financial Programming and Databases 等）',
         note='香港金融科技标杆项目。UFDA（Python、金融科技、区块链、量化投资）最对口；UIMS 需补金融；UECF 需补编程。',
         url='https://masters.hkubs.hku.hk/our-programmes/master-of-finance-in-financial-technology/'),
    dict(id='HKU-MGM', name='Master of Global Management', name_cn='全球管理硕士', field='管理', tpl='MGMT',
         background='认可学士学位（不限专业）；两名推荐人；不要求工作经验',
         prereq='无硬性先修，任何专业可申',
         note='通才管理项目（跨文化管理、全球战略、国际商务），UIBL/UBAD/UHRP/UIMS/USCM 的管理课程均可衔接。',
         url='https://masters.hkubs.hku.hk/our-programmes/master-of-global-management/'),
    dict(id='HKU-MSBA', name='Master of Science in Business Analytics', name_cn='商业分析硕士', field='商业分析', tpl='BA',
         background='认可学士学位；两名推荐人；官网称非纯定量背景者可通过 Boot Camp（数据库、数学、编程、统计）补齐',
         prereq='偏好定量背景；Boot Camp 覆盖 Database / Mathematics / Programming / Statistics',
         note='UIMS（数据库、Python/Java、BI、机器学习、大数据）最对口；UFDA 的 Python 与金融数据课同样匹配；其他商科专业仅一门统计，差距较大。',
         url='https://masters.hkubs.hku.hk/our-programmes/master-of-science-in-business-analytics/'),
    dict(id='HKU-MSMKT', name='Master of Science in Marketing', name_cn='市场营销硕士', field='营销', tpl='MKT',
         background='认可学士学位（不限专业）；两名推荐人',
         prereq='官网：不要求编程或技术背景，面向初学者设计（含 AI 生成内容、营销分析等课程）',
         note='课程含营销管理、消费者行为、营销分析（SAS/SQL）、AI 生成内容；UMKT/UDIM/UBAD 的营销课程直接对口。',
         url='https://masters.hkubs.hku.hk/our-programmes/master-of-science-in-marketing/'),
    dict(id='HKU-MSAF', name='Master of Sustainable Accounting and Finance', name_cn='可持续会计与金融硕士', field='可持续/ESG', tpl='AF',
         background='认可学士学位（不限专业）；两名推荐人',
         prereq='无硬性先修；会计与金融基础有优势',
         note='ESG 披露 + 可持续金融 + 会计准则：UACC（会计全序列）、UECF/UFDA（金融）最对口；UIBL 的 CSR 课程可作为 ESG 动机的补充。',
         url='https://masters.hkubs.hku.hk/our-programmes/master-of-sustainable-accounting-and-finance/'),
    dict(id='HKU-MWM', name='Master of Wealth Management', name_cn='财富管理硕士', field='金融', tpl='WM',
         background='认可学士学位（不限专业）；两名推荐人',
         prereq='无硬性先修；偏好金融/商科背景',
         note='财富管理 + 资产配置 + 家族办公室方向：UECF、UFDA 的金融课程直接对口。',
         url='https://masters.hkubs.hku.hk/our-programmes/master-of-wealth-management/'),
])

# ================================================================ 香港科技大学 HKUST Business School（11 个项目）
HKUST_GPA = 'IELTS 6.5（各单项≥5.5）/ TOEFL 80（2026-01-21 前考）'
HKUST_GRE = '不要求 GMAT/GRE；官网建议提交良好 GMAT/GRE 成绩（FinTech 为 highly recommended）'
S('HKUST', '香港科技大学', '中国香港', HKUST_GPA, HKUST_GRE, 'recommended', [
    dict(id='HKUST-MSAC', name='MSc in Accounting', name_cn='会计学理学硕士', field='会计', tpl='ACC',
         background='认可学士学位（商科或非商科均可）；不要求工作经验',
         prereq='官网：无硬性会计本科要求，但非会计背景需补基础会计课程',
         note='设有 Accounting Analytics 与 Financial Crimes and Forensic Accounting 两个专攻方向，后者与 UACC 的 ACC310 会计舞弊识别、ACC305 高级审计直接对口。',
         url='https://msac.hkust.edu.hk/admission/admission-requirements'),
    dict(id='HKUST-MSCECON', name='MSc in Economics', name_cn='经济学理学硕士', field='经济', tpl='ECON',
         background='认可学士学位；不要求工作经验；官网强烈建议提交 GRE/GMAT',
         prereq='偏好经济学或强数理背景（微观、宏观、计量）',
         note='UECO/UECF 的中级微观宏观 + 计量序列对口；统计/工程背景亦可，纯商科专业只有入门经济学时不建议。',
         url='https://mscecon.hkust.edu.hk/admissions/admission-requirements'),
    dict(id='HKUST-MSCFOFB', name='MSc in Family Office and Family Business', name_cn='家族办公室与家族企业理学硕士', field='金融', tpl='WM',
         background='认可学士学位；不要求工作经验',
         prereq='无硬性先修；偏好商科/金融/家族企业背景',
         note='亚洲首个家族办公室方向项目：家族治理、财富传承与投资管理；UECF/UFDA 金融 + UBAD/UIBL 管理可组合。',
         url='https://mscfofb.hkust.edu.hk/admissions/admission-requirements'),
    dict(id='HKUST-MSCICSM', name='MSc in Information and Cyber Security Management', name_cn='信息与网络安全管理理学硕士', field='信息系统', tpl='ISM',
         background='认可学士学位；不要求工作经验',
         prereq='偏好计算机、信息系统或商科背景；需基本编程与网络概念',
         note='信息安全 + 管理交叉：UIMS 的网络安全、数据库、软件工程、信息系统项目管理直接对口；其他商科专业缺编程与系统课。',
         url='https://mscicsm.hkust.edu.hk/admissions/admission-requirements'),
    dict(id='HKUST-MSCISM', name='MSc in Information Systems Management', name_cn='信息系统管理理学硕士', field='信息系统', tpl='ISM',
         background='认可学士学位；不要求工作经验',
         prereq='无硬性先修，偏好有信息系统/数据/商科分析基础',
         note='ISM 是港校信管王牌：数据分析、企业系统、数字化转型；UIMS 对口度最高，UIMS 的管理课程（电商、数字化、项目管理）也能支撑。',
         url='https://mscism.hkust.edu.hk/admissions/admission-requirements'),
    dict(id='HKUST-MSCMARK', name='MSc in Marketing', name_cn='市场营销理学硕士', field='营销', tpl='MKT',
         background='认可学士学位；不要求工作经验',
         prereq='官网：不限本科专业，偏好有营销/商科基础或营销实习',
         note='UMKT/UDIM/UBAD 的营销课程直接对口；UDIM 的数据可视化、数据驱动营销在项目的营销分析课程里有优势。',
         url='https://mscmark.hkust.edu.hk/admissions/admission-requirements'),
    dict(id='HKUST-MFIN', name='MSc in Finance', name_cn='金融学理学硕士', field='金融', tpl='FIN',
         background='认可学士学位；不要求工作经验；建议提交 GMAT/GRE',
         prereq='偏好金融、经济、数学、统计、工程等定量背景',
         note='UECF、UFDA 对口；UECO 只能到基本匹配（缺投资学/衍生品）；会计与管理专业需补定量与金融核心。',
         url='https://mfin.hkust.edu.hk/admission-requirements'),
    dict(id='HKUST-MSGO', name='MSc in Global Operations', name_cn='全球运营管理理学硕士', field='供应链/运营', tpl='SCM',
         background='认可学士学位；不要求工作经验',
         prereq='官网：偏好商科、工程、供应链或数理背景，需修过定量方法类课程',
         note='运营、供应链、物流与项目管理：USCM 的供应链全链路课程直接对口；UIMS 的信息系统与项目管理是次优匹配；其他专业缺定量运营课。',
         url='https://msgo.hkust.edu.hk/admissions/admission-requirements'),
    dict(id='HKUST-MIMT', name='MSc in International Management', name_cn='国际管理理学硕士', field='管理', tpl='IB',
         background='认可学士学位；CEMS 方向要求不超过 2 年工作经验并具备三门语言（含英语）',
         prereq='无硬性专业要求；偏好国际经历或语言能力',
         note='UIBL 的跨国管理、国际 HRM、国际商法 + 语言序列最对口；UBAD/UHRP 可申但缺国际化课程。',
         url='https://mimt.hkust.edu.hk/admission-requirements'),
    dict(id='HKUST-MSBA', name='MSc in Business Analytics', name_cn='商业分析理学硕士', field='商业分析', tpl='BA',
         background='认可学士学位；不要求工作经验',
         prereq='官网：偏好信息系统、数学、统计、工程等背景，需有定量与编程基础（Python/R/SQL 之一）',
         note='UIMS 最对口（数据库、编程、BI、大数据）；UFDA 的 Python + 金融数据课可申；其他商科专业仅一门统计，差距明显。',
         url='https://msba.hkust.edu.hk/admission/admission-requirements'),
    dict(id='HKUST-MSCFINTECH', name='MSc in Financial Technology', name_cn='金融科技理学硕士', field='金融科技', tpl='FINTECH',
         background='认可学士学位（商、工、理三院联合开设）；官网：最好有编程与数学背景；强烈建议提交 GMAT/GRE；不要求工作经验',
         prereq='偏好编程与数学背景（可加修 Mathematical Foundation of FinTech）',
         note='UFDA（Python、机器学习、区块链、金融科技）最对口；UIMS 需补金融；UECF 需补编程。',
         url='https://seng.hkust.edu.hk/academics/taught-postgraduate/msc-fintech'),
])

# ================================================================ 香港中文大学 CUHK Business School（11 个项目）
CUHK_GPA = 'IELTS 6.5 / TOEFL 79（2026-01-21 后新分制 4.5）；英文授课学位可免'
CUHK_GRE = '官网 MSc in Finance 等：GMAT/GRE 非强制（not mandatory），但良好成绩会加强申请；商学院通用页称全日制申请人可能被要求提交（按项目）'
S('CUHK', '香港中文大学', '中国香港', CUHK_GPA, CUHK_GRE, 'optional', [
    dict(id='CUHK-MACC', name='Master of Accountancy (MAcc)', name_cn='会计学硕士', field='会计', tpl='ACC',
         background='认可学士学位且不低于 Second Class honours / B 等级；录取即给予职业资格学分（ACCA 等）',
         prereq='官网未强制会计本科，但项目含审计、税务、财务会计、公司治理等核心课程，会计背景可申请课程豁免',
         note='与 UACC 的 ACC203/204/205/206/303/305/307 高度重合，是 UACC 的直通路；非会计专业属于转专业路线，需补会计基础。',
         url='https://masters.bschool.cuhk.edu.hk/programmes/macc/'),
    dict(id='CUHK-MSCFIN', name='MSc in Finance', name_cn='金融学硕士', field='金融', tpl='FIN',
         background='认可学士学位（Second Class honours / B 及以上）',
         prereq='偏好定量背景（数学、统计、工程、经济、金融）；非定量背景需补数学基础',
         note='UECF、UFDA 对口；UECO 属基本匹配（缺投资学/衍生品）。',
         url='https://masters.bschool.cuhk.edu.hk/programmes/mscfin/'),
    dict(id='CUHK-MSCBA', name='MSc in Business Analytics', name_cn='商业分析理学硕士', field='商业分析', tpl='BA',
         background='认可学士学位（Second Class honours / B 及以上）；不要求工作经验',
         prereq='偏好信息系统、数学、统计、工程背景；需有定量与编程基础',
         note='UIMS 最对口（数据库、编程、商业智能、大数据分析）；UFDA 次之（Python、数据挖掘）；其他商科专业缺编程与统计。',
         url='https://masters.bschool.cuhk.edu.hk/programmes/mscba/'),
    dict(id='CUHK-MSCMKT', name='MSc in Marketing', name_cn='市场营销理学硕士', field='营销', tpl='MKT',
         background='认可学士学位（Second Class honours / B 及以上）',
         prereq='不限本科专业；偏好有营销/商科基础',
         note='UMKT/UDIM/UBAD 的营销课程直接对口；课程含营销分析、数字营销、消费者行为。',
         url='https://masters.bschool.cuhk.edu.hk/programmes/mscmkt/'),
    dict(id='CUHK-MIM', name='Master in Management (MiM)', name_cn='管理学硕士', field='管理', tpl='MGMT',
         background='认可学士学位；欢迎应届或工作经验有限的毕业生申请',
         prereq='不限本科专业；官网称任何学术背景均可申请',
         note='面向数字时代的管理硕士（大数据、金融科技、创业类选修）：UBAD/UIBL/UHRP/UIMS/USCM 的管理课程均可衔接。',
         url='https://masters.bschool.cuhk.edu.hk/programmes/mim/'),
    dict(id='CUHK-MSCISTM', name='MSc in Information Science and Technology Management', name_cn='信息科学与技术管理理学硕士', field='信息系统', tpl='ISM',
         background='认可学士学位（Second Class honours / B 及以上）',
         prereq='偏好信息系统、计算机、商科背景；需基本编程/数据概念',
         note='信息科学 + 技术管理交叉：UIMS 的数据库、软件工程、商业智能直接对口。',
         url='https://masters.bschool.cuhk.edu.hk/programmes/mscistm/'),
    dict(id='CUHK-MSCFBM', name='MSc in Family Business Management', name_cn='家族企业理学硕士', field='管理', tpl='MGMT',
         background='认可学士学位；欢迎家族企业成员与一般申请人',
         prereq='不限本科专业；偏好有家族企业或商科管理背景',
         note='家族企业治理、接班与创业：UIBL/UHRP/UBAD 的管理课程可衔接，UECF/UFDA 的金融课程可作财富端补充。',
         url='https://masters.bschool.cuhk.edu.hk/programmes/mscfbm/'),
    dict(id='CUHK-MSCGWM', name='MSc in Global Wealth Management', name_cn='全球财富管理理学硕士', field='金融', tpl='WM',
         background='认可学士学位（Second Class honours / B 及以上）',
         prereq='无硬性先修；偏好金融/商科背景',
         note='财富管理、资产配置与家族办公室：UECF、UFDA 金融课程最对口。',
         url='https://masters.bschool.cuhk.edu.hk/programmes/mscgwm/'),
    dict(id='CUHK-MSCRE', name='MSc in Real Estate', name_cn='房地产理学硕士', field='房地产', tpl='REST',
         background='认可学士学位（Second Class honours / B 及以上）',
         prereq='无硬性先修；偏好金融、经济或定量背景',
         note='房地产金融、估值与投资：需要经济 + 金融 + 定量三角；UECF 最接近，UFDA/UECO 次之，纯管理类差距较大。',
         url='https://masters.bschool.cuhk.edu.hk/programmes/mscre/'),
    dict(id='CUHK-MSCSGB', name='MSc in Sustainable Global Business', name_cn='可持续全球商业理学硕士', field='可持续/ESG', tpl='ESG',
         background='认可学士学位（Second Class honours / B 及以上）',
         prereq='不限本科专业；偏好商科/管理或可持续发展相关经历',
         note='ESG 战略、可持续金融与运营：管理类专业（UBAD/UIBL/UHRP/USCM）与经济金融类专业均可申请，各有对口课程。',
         url='https://masters.bschool.cuhk.edu.hk/programmes/mscsgb/'),
    dict(id='CUHK-MSCASI', name='MSc in Actuarial Science and Insurance Analytics', name_cn='精算学与保险分析理学硕士', field='精算/风险', tpl='ACTU',
         background='认可学士学位；官网明确：申请人须修过并通过至少一门大学级别微积分、概率论或统计学课程（或同等课程）',
         prereq='硬性：至少一门大学级别 calculus / probability / statistics 课程',
         note='精算、保险与风险建模，数学要求是本页所有项目中最高的一档；UECF（概率论与数理统计）、UECO（计量+数理）、UFDA（计量）可用，但整体数学深度不及数学/统计本科。',
         url='https://masters.bschool.cuhk.edu.hk/programmes/mscasi/'),
])

# ================================================================ 新加坡国立大学 NUS Business School（9 个项目）
NUS_GPA = 'IELTS 7.0；TOEFL 按官网当年标准（2026-01-21 后新分制 ≥5.0）；英文授课学位可免'
NUS_GRE = 'GMAT/GRE 不强制，良好成绩会被考虑；金融、会计等定量项目建议提交'
S('National University of Singapore', '新加坡国立大学', '新加坡', NUS_GPA, NUS_GRE, 'recommended', [
    dict(id='NUS-MSCACC', name='MSc in Accounting and Financial Analytics', name_cn='会计与金融分析理学硕士', field='会计', tpl='ACCAN',
         background='良好本科学位（不限专业）；不要求工作经验',
         prereq='偏好会计/金融背景；非会计背景需补基础会计',
         note='会计 + 财务分析 + 数据：UACC（会计全序列 + ACC102/ACC309 数据分析）最对口；UFDA 需补会计核心。',
         url='https://mscacc.nus.edu.sg/'),
    dict(id='NUS-MSCFIN', name='MSc in Finance', name_cn='金融学硕士', field='金融', tpl='FIN',
         background='良好本科学位（不限专业）；不要求工作经验',
         prereq='偏好金融、经济或定量背景',
         note='UECF、UFDA 对口；UECO 属基本匹配。',
         url='https://mscfin.nus.edu.sg/'),
    dict(id='NUS-MSGFIN', name='MSc in Sustainable and Green Finance', name_cn='可持续与绿色金融理学硕士', field='可持续/ESG', tpl='ESG',
         background='良好本科学位（不限专业）；不要求工作经验',
         prereq='偏好金融、经济或商科背景',
         note='绿色金融、气候风险与可持续投资：UECF/UFDA 的金融课程 + UIBL 的 CSR/可持续课程可组合。',
         url='https://msgfin.nus.edu.sg/'),
    dict(id='NUS-MSHCMA', name='MSc in Human Capital Management and Analytics', name_cn='人力资本管理与分析理学硕士', field='人力资源', tpl='HRM',
         background='良好本科学位（不限专业）；不要求工作经验',
         prereq='不限专业；偏好 HR/商科或数据分析背景',
         note='HRM + 人力分析：UHRP（HR 全序列 + 数据驱动 HRM）最对口；其他管理类专业次之。',
         url='https://mschcma.nus.edu.sg/'),
    dict(id='NUS-MIM', name='MSc in Management', name_cn='管理学硕士', field='管理', tpl='MGMT',
         background='良好本科学位（不限专业）；不要求工作经验（另有 CEMS MIM 双学位方向）',
         prereq='不限本科专业',
         note='通才管理硕士：所有商科专业的 M 与管理课程均可衔接。',
         url='https://mim.nus.edu.sg/'),
    dict(id='NUS-MSCMKT', name='MSc in Marketing Analytics and Insights', name_cn='营销分析与洞察理学硕士', field='营销', tpl='MKTAN',
         background='良好本科学位（不限专业）；不要求工作经验',
         prereq='偏好有统计、数据分析或营销背景（课程含营销分析、统计建模、Python/SQL）',
         note='营销 + 分析双重要求：UDIM 的营销数据课程最接近（但缺编程）；UIMS 数据强但营销课少；UFDA 分析强但无营销课。',
         url='https://mscmarketing.nus.edu.sg/'),
    dict(id='NUS-MSCRE', name='MSc in Real Estate', name_cn='房地产理学硕士', field='房地产', tpl='REST',
         background='良好本科学位（不限专业）；不要求工作经验',
         prereq='偏好商科、经济、金融或定量背景',
         note='房地产金融与投资：UECF/UFDA/UECO 更对口，管理类专业差距较大。',
         url='https://mscre.nus.edu.sg/'),
    dict(id='NUS-MSCSTRAT', name='MSc in Strategic Analysis and Innovation', name_cn='战略分析与创新理学硕士', field='管理', tpl='MGMT',
         background='良好本科学位（不限专业）；不要求工作经验',
         prereq='不限本科专业；偏好有战略/咨询兴趣',
         note='战略、创新与数据分析：UBAD（战略管理、企业理论）、UIBL（战略管理与商业政策）、UIMS（数字化）均可衔接。',
         url='https://mscstrategy.nus.edu.sg/'),
    dict(id='NUS-MSBA', name='MSc in Business Analytics', name_cn='商业分析理学硕士', field='商业分析', tpl='BA',
         background='良好本科学位；不要求工作经验',
         prereq='官网：偏好定量背景（数学、统计、计算机、工程等），需编程基础',
         note='UIMS 最对口（数据库、编程、BI、大数据）；UFDA 的 Python 与数据课可申；其他商科专业差距大。',
         url='https://msba.nus.edu.sg/'),
])

# ================================================================ 南洋理工大学 NTU Nanyang Business School（7 个项目）
NTU_GPA = 'IELTS 6.5 / TOEFL 100（官网标准）；英文授课学位可免'
NTU_GRE = 'GMAT/GRE 可选（optional），提交良好成绩有助于申请'
S('Nanyang Technological University', '南洋理工大学', '新加坡', NTU_GPA, NTU_GRE, 'optional', [
    dict(id='NTU-MSCACC', name='MSc in Accountancy', name_cn='会计学理学硕士', field='会计', tpl='ACC',
         background='良好本科学位（不限专业）；不要求工作经验；设 Data Analytics 专修方向',
         prereq='不限专业；非会计背景可申，会计背景可申请课程豁免',
         note='会计 + 数据分析专修：UACC 最对口（ACC103/104/203/204/206 + ACC102/ACC309 数据分析）。',
         url='https://www.ntu.edu.sg/business/admissions/graduate-studies/msc-accountancy'),
    dict(id='NTU-MSCACT', name='MSc in Actuarial and Risk Analytics', name_cn='精算与风险分析理学硕士', field='精算/风险', tpl='ACTU',
         background='良好本科学位（任何学科均可申请）；不要求工作经验',
         prereq='偏好数学、统计、精算等定量背景（课程为精算与风险建模）',
         note='精算与风险 analytics：UECF（概率论与数理统计 + 金融计量）、UFDA/UECO 的定量课程可用，但整体数学深度仍低于数学/统计背景。',
         url='https://www.ntu.edu.sg/business/admissions/graduate-studies/msc-actuarial-risk-analytics'),
    dict(id='NTU-MSCBA', name='MSc in Business Analytics', name_cn='商业分析理学硕士', field='商业分析', tpl='BA',
         background='良好本科学位（不限专业）；不要求工作经验',
         prereq='偏好定量背景与编程基础',
         note='UIMS 最对口；UFDA 次之。',
         url='https://www.ntu.edu.sg/business/admissions/graduate-studies/msc-business-analytics'),
    dict(id='NTU-MSCFE', name='MSc in Financial Engineering', name_cn='金融工程理学硕士', field='金融科技', tpl='QFIN',
         background='良好本科学位；不要求工作经验',
         prereq='偏好数学、统计、计算机、工程、金融等定量背景（课程为金融工程、量化建模）',
         note='金融工程方向对数理要求接近数学硕士：UECF/UFDA 的定量与金融课程可申，但数学深度仍是短板。',
         url='https://www.ntu.edu.sg/business/admissions/graduate-studies/msc-financial-engineering'),
    dict(id='NTU-MSCFIN', name='MSc in Finance', name_cn='金融学理学硕士', field='金融', tpl='FIN',
         background='良好本科学位（不限专业）；不要求工作经验',
         prereq='偏好金融、经济或定量背景',
         note='UECF、UFDA 对口；UECO 属基本匹配。',
         url='https://www.ntu.edu.sg/business/admissions/graduate-studies/msc-finance'),
    dict(id='NTU-MSCMKT', name='MSc in Marketing Science', name_cn='市场营销科学理学硕士', field='营销', tpl='MKTAN',
         background='良好本科学位（不限专业）；不要求工作经验',
         prereq='偏好营销、统计或数据分析背景（课程为营销科学、行为科学 + 营销分析）',
         note='营销科学要求统计与数据：UDIM 的营销数据课程最接近，但缺编程与统计推断；UIMS/UFDA 分析强但营销课少。',
         url='https://www.ntu.edu.sg/business/admissions/graduate-studies/msc-marketing-science'),
    dict(id='NTU-MIM', name='Master in Management', name_cn='管理学硕士', field='管理', tpl='MGMT',
         background='良好本科学位（任何学科均可申请）；不要求工作经验，欢迎应届与早期职业人士',
         prereq='不限本科专业',
         note='通才管理硕士：所有商科专业的管理课程均可衔接。',
         url='https://www.ntu.edu.sg/business/admissions/graduate-studies/master-in-management'),
])

# ================================================================ 华威大学 Warwick Business School（17 个项目）
WAR_GPA = 'IELTS 7.0（Band B：两项 6.0/6.5，其余 7.0+）；英文授课学位可免'
WAR_GRE = '官网 2026 课程页写明：We do not require a GMAT or GRE score（多个项目注明不考虑该成绩）；MSc Accounting & Finance / MSc Finance 等页面提到 700+ 均衡成绩可加强申请，但不作硬性要求'
S('University of Warwick', '华威大学', '英国', WAR_GPA, WAR_GRE, 'not_required', [
    dict(id='WAR-AFM', name='Accounting & Financial Management MSc', name_cn='会计与金融管理硕士', field='会计', tpl='AF',
         background='2:1 学位（不限本科专业）；官网：强定量能力有优势',
         prereq='欢迎所有专业；强定量能力（数学/统计课程）是加分项',
         note='WBS 的会计金融旗舰项目：UACC 最对口（会计 + 财务 + 定量方法）；UECF/UFDA 金融强但会计课少，属次优。',
         url='https://warwick.ac.uk/study/postgraduate/courses/msc-accounting-financial-management/'),
    dict(id='WAR-ACCS', name='Accounting & Sustainability MSc', name_cn='会计与可持续硕士', field='可持续/ESG', tpl='ACCS',
         background='2:1 学位（不限本科专业）；官网：也考虑相关职业经验或资格',
         prereq='欢迎所有专业；会计/可持续相关背景有优势',
         note='可持续报告与 ESG 会计：UACC（会计全序列）最对口，UIBL 的 CSR 课程可作补充。',
         url='https://warwick.ac.uk/study/postgraduate/courses/msc-accounting-sustainability/'),
    dict(id='WAR-BAAI', name='Business Analytics & Artificial Intelligence MSc', name_cn='商业分析与人工智能硕士', field='商业分析', tpl='BA',
         background='2:1 学位；官网：接受经济、商科、工程、心理、地理、社会学、政治等广泛专业',
         prereq='需在本科阶段证明较强的数理、IT 与统计能力（官网原文）',
         note='WBS 的商业分析项目：UIMS（数据库、编程、BI、机器学习）最对口；UFDA 次之；其他商科专业仅一门商业统计，难以满足统计能力要求。',
         url='https://warwick.ac.uk/study/postgraduate/courses/msc-business-analytics/'),
    dict(id='WAR-BWAI', name='Business with Artificial Intelligence MSc', name_cn='商业与人工智能硕士', field='商业分析', tpl='CONV',
         background='2:1 学位（不限本科专业）；面向希望转向 AI 商业应用的学生',
         prereq='不限专业；无编程先修要求',
         note='转换型项目（商务核心 + AI 模块），任何商科专业均可申；UIMS/UDIM/UFDA 在 AI 应用模块上更顺。',
         url='https://warwick.ac.uk/study/postgraduate/courses/msc-business-artificial-intelligence/'),
    dict(id='WAR-BWC', name='Business with Consulting MSc', name_cn='商业与咨询硕士', field='管理', tpl='CONV',
         background='2:1 学位（不限本科专业）',
         prereq='不限专业；无先修要求',
         note='咨询方向转换项目：所有商科专业均可申；UIBL/UBAD 的战略、组织与管理课程更贴合咨询案例。',
         url='https://warwick.ac.uk/study/postgraduate/courses/msc-business-consulting/'),
    dict(id='WAR-BWM', name='Business with Marketing MSc', name_cn='商业与市场营销硕士', field='营销', tpl='CONV',
         background='2:1 学位（不限本科专业）',
         prereq='不限专业；无先修要求',
         note='营销方向转换项目：UMKT/UDIM/UBAD 可凭营销课申请课程豁免或选更高阶选修；其他专业也有机会。',
         url='https://warwick.ac.uk/study/postgraduate/courses/msc-business-marketing/'),
    dict(id='WAR-BWOM', name='Business with Operations Management MSc', name_cn='商业与运营管理硕士', field='供应链/运营', tpl='CONV',
         background='2:1 学位（不限本科专业）',
         prereq='不限专业；无先修要求',
         note='运营方向转换项目：USCM（供应链全链路）、UIMS（项目管理、数字化）、UBAD（运营管理）最顺。',
         url='https://warwick.ac.uk/study/postgraduate/courses/msc-business-operations-management/'),
    dict(id='WAR-BWF', name='Business with Finance MSc', name_cn='商业与金融硕士', field='金融', tpl='CONV',
         background='2:1 学位（不限本科专业）',
         prereq='不限专业；无金融先修要求',
         note='金融方向转换项目：UECF/UFDA 可凭金融课程选高阶选修；其他商科专业为转换路线。',
         url='https://warwick.ac.uk/study/postgraduate/courses/msc-business-with-finance/'),
    dict(id='WAR-DAI', name='Digital & AI Leadership MSc', name_cn='数字化与人工智能领导力硕士', field='管理', tpl='CONV',
         background='2:1 学位；官网：欢迎所有学术背景',
         prereq='不限专业；无先修要求',
         note='数字化转型与 AI 领导力：UIMS（数字化、信息系统项目管理）最顺，其他管理类专业为转换路线。',
         url='https://warwick.ac.uk/study/postgraduate/courses/msc-digital-ai-leadership/'),
    dict(id='WAR-FIN', name='Finance MSc', name_cn='金融学硕士', field='金融', tpl='FIN',
         background='2:1 学位；官网：鼓励数学、统计、物理、计算机、数据科学、工程等定量学位申请（可选金融选修）；非金融但定量学位者可加修暑期补充课程',
         prereq='强量化背景 + 金融课程',
         note='WBS 金融：UECF、UFDA 对口；只到入门金融课的专业（UACC/UBAD 等）差距大，官网明确要求定量+金融。',
         url='https://warwick.ac.uk/study/postgraduate/courses/msc-finance/'),
    dict(id='WAR-FINE', name='Finance & Economics MSc', name_cn='金融与经济硕士', field='经济', tpl='FINEC',
         background='2:1 学位；官网：强数学与统计或计量能力有优势；欢迎数学、统计、物理、计算机、工程背景（可能要求加修补充课）',
         prereq='数学、统计或计量能力（官网 hard requirement）',
         note='经济 + 金融双核：UECF 最对口；UECO 需补金融（投资学/公司金融）；UFDA 需补经济学理论。',
         url='https://warwick.ac.uk/study/postgraduate/courses/msc-finance-economics/'),
    dict(id='WAR-FINTECH', name='Financial Technology MSc', name_cn='金融科技硕士', field='金融科技', tpl='FINTECH',
         background='2:1 学位（不限本科专业）；官网：欢迎所有专业申请',
         prereq='不限专业；建议有编程/数学接触（课程含金融科技与数据）',
         note='WBS 金融科技：UFDA（Python、金融科技、区块链、机器学习）最对口；UIMS 需补金融。',
         url='https://warwick.ac.uk/study/postgraduate/courses/msc-financial-technology/'),
    dict(id='WAR-IB', name='International Business MSc', name_cn='国际商务硕士', field='管理', tpl='CONV',
         background='2:1 学位；官网：适合多种背景的申请人',
         prereq='不限专业',
         note='国际商务转换项目：UIBL（跨国管理、国际 HRM、国际商法 + 语言）最顺；其他专业为通才路线。',
         url='https://warwick.ac.uk/study/postgraduate/courses/msc-international-business/'),
    dict(id='WAR-MGMT', name='Management MSc', name_cn='管理学硕士', field='管理', tpl='CONV',
         background='2:1 学位；官网：欢迎人文、社科、理工等多元背景',
         prereq='不限专业',
         note='WBS 通才管理：11 个商科专业均可申。',
         url='https://warwick.ac.uk/study/postgraduate/courses/msc-management/'),
    dict(id='WAR-MKTST', name='Marketing & Strategy MSc', name_cn='市场营销与战略硕士', field='营销', tpl='MKT',
         background='2:1 学位；官网：欢迎所有专业申请',
         prereq='不限专业；营销/商科背景有优势',
         note='UMKT/UDIM/UBAD 的营销课程最对口；UHRP/UIMS/USCM 有一门营销课可作次优；纯会计经济金融背景差距较大。',
         url='https://warwick.ac.uk/study/postgraduate/courses/msc-marketing-strategy/'),
    dict(id='WAR-MATHFIN', name='Mathematical Finance MSc', name_cn='数学金融硕士', field='精算/风险', tpl='QFIN',
         background='2:1 学位（数学、统计、物理、工程、经济等定量背景）',
         prereq='强数学与金融能力 + 统计或计量经验（官网原文）',
         note='本项目是 WBS 数理要求最高的一档：UECF/UFDA 可申，但数学深度与数学/物理/统计本科有差距。',
         url='https://warwick.ac.uk/study/postgraduate/courses/msc-mathematical-finance/'),
    dict(id='WAR-MKTCB', name='Marketing & Consumer Behaviour MSc', name_cn='市场营销与消费者行为硕士', field='营销', tpl='MKT',
         background='2:1 学位；官网：欢迎所有专业申请',
         prereq='不限专业',
         note='消费者行为 + 营销：UMKT/UDIM 的消费者行为、整合营销传播、品牌管理直接对口；UBAD 次之。',
         url='https://warwick.ac.uk/study/postgraduate/courses/msc-marketing-consumer-behaviour/'),
])

# ================================================================ 曼彻斯特大学 Alliance Manchester Business School（13 个项目）
MAN_GPA = 'IELTS 6.5（写作 6.5，其余单项≥6.0；以项目页为准）；英文授课学位可免'
MAN_GRE = '官网：A GMAT/GRE is not required to apply（以本科成绩 2:1 / 均分与课程背景为主）'
S('University of Manchester', '曼彻斯特大学', '英国', MAN_GPA, MAN_GRE, 'not_required', [
    dict(id='MAN-ACC', name='MSc Accounting', name_cn='会计学硕士', field='会计', tpl='ACC',
         background='2:1（平均分 60%）及以上；官网：须为会计专业学位或同等学历，会计科目成绩优异者优先',
         prereq='硬性：会计本科（或同等会计课程背景）',
         note='AMBS 会计要求会计学位：UACC 对口；其他专业不满足学位要求（官网原文为 accounting degree）。',
         url='https://www.alliancembs.manchester.ac.uk/study/masters/msc-accounting/'),
    dict(id='MAN-AF', name='MSc Accounting and Finance', name_cn='会计与金融硕士', field='会计', tpl='AF',
         background='2:1（平均分 60%）及以上；官网：要求会计与金融科目成绩优异',
         prereq='需会计与金融本科背景',
         note='UACC（会计 + FIN301）与 UECF/UFDA（金融 + 会计基础）都可申，但会计与金融双修课量需自行核对。',
         url='https://www.alliancembs.manchester.ac.uk/study/masters/msc-accounting-and-finance/'),
    dict(id='MAN-FIN', name='MSc Finance', name_cn='金融学硕士', field='金融', tpl='FIN',
         background='2:1（平均分 60%）及以上；官网：须为金融或经济学学位，并修过相当数量的金融与定量课程',
         prereq='硬性：金融/经济学位 + 显著数量的金融与定量课程',
         note='UECF/UFDA 对口（金融 + 计量）；UECO 因金融课量不足属有条件。',
         url='https://www.alliancembs.manchester.ac.uk/study/masters/msc-finance/'),
    dict(id='MAN-QFIN', name='MSc Quantitative Finance', name_cn='量化金融硕士', field='精算/风险', tpl='QFIN',
         background='2:1 及以上；官网：理想背景为金融、经济、数学、统计、物理、工程、精算或决策科学',
         prereq='强数学/统计/计量背景',
         note='量化金融：UECF/UFDA 的数理与计量课程可支撑，但数学深度弱于数学/物理/统计本科。',
         url='https://www.alliancembs.manchester.ac.uk/study/masters/msc-quantitative-finance/'),
    dict(id='MAN-IBM', name='MSc International Business and Management', name_cn='国际商务与管理硕士', field='管理', tpl='CONV',
         background='2:1（平均分 60%）及以上',
         prereq='不限本科专业',
         note='国际商务与管理通才项目：UIBL 最对口（跨国管理、国际 HRM、国际商法、语言）；其他管理类专业为通才路线。',
         url='https://www.alliancembs.manchester.ac.uk/study/masters/msc-international-business-and-management/'),
    dict(id='MAN-SB', name='MSc Sustainable Business', name_cn='可持续商业硕士', field='可持续/ESG', tpl='ESG',
         background='2:1（平均分 60%）及以上',
         prereq='不限本科专业；商科/可持续发展背景有优势',
         note='可持续转型与 ESG：UIBL（CSR）、UBAD（可持续商业转型）有直接课程；UACC/UECF/UFDA 可从 ESG 披露与绿色金融切入。',
         url='https://www.alliancembs.manchester.ac.uk/study/masters/msc-sustainable-business/'),
    dict(id='MAN-IME', name='MSc Innovation Management and Entrepreneurship', name_cn='创新管理与创业硕士', field='管理', tpl='CONV',
         background='2:1（平均分 60%）及以上',
         prereq='不限本科专业',
         note='创业与创新方向转换项目：UIBL/UBAD/UDIM 有创业学课程可加分。',
         url='https://www.alliancembs.manchester.ac.uk/study/masters/msc-innovation-management-and-entrepreneurship/'),
    dict(id='MAN-BAAI', name='MSc Business Analytics and Artificial Intelligence', name_cn='商业分析与人工智能硕士', field='商业分析', tpl='BA',
         background='2:1（平均分 60%）及以上；官网：本科背景须为定量学科（数学、统计、物理、工程、计算机等）',
         prereq='硬性：定量学科学位（数学/统计/物理/工程/计算机）',
         note='AMBS 商业分析要求定量学位：UIMS 最接近（数据库、编程、机器学习），UFDA 次之；纯商科专业不满足学位背景。',
         url='https://www.alliancembs.manchester.ac.uk/study/masters/msc-business-analytics-and-artificial-intelligence/'),
    dict(id='MAN-DMKT', name='MSc Digital Marketing', name_cn='数字营销硕士', field='营销', tpl='MKT',
         background='2:1（平均分 60%）及以上',
         prereq='不限本科专业；营销/商科背景有优势',
         note='UDIM（数字与智能营销：社交媒体营销、数据驱动营销、品牌管理）最对口；UMKT/UBAD 次之。',
         url='https://www.alliancembs.manchester.ac.uk/study/masters/msc-digital-marketing/'),
    dict(id='MAN-MKT', name='MSc Marketing', name_cn='市场营销硕士', field='营销', tpl='MKT',
         background='2:1（平均分 60%）及以上',
         prereq='不限本科专业；营销/商科背景有优势',
         note='UMKT/UDIM/UBAD 的营销课程最对口。',
         url='https://www.alliancembs.manchester.ac.uk/study/masters/msc-marketing/'),
    dict(id='MAN-OPSCM', name='MSc Operations, Project and Supply Chain Management', name_cn='运营、项目与供应链管理硕士', field='供应链/运营', tpl='SCM',
         background='2:1（平均分 60%）及以上',
         prereq='不限本科专业；需有定量方法基础（课程含运筹、统计、建模）',
         note='USCM 的供应链全链路课程最对口；UIMS（项目管理、信息系统）次之；UBAD（运营管理、项目管理）有条件。',
         url='https://www.alliancembs.manchester.ac.uk/study/masters/msc-operations-project-and-supply-chain-management/'),
    dict(id='MAN-HRMER', name='MSc Human Resource Management and Employment Relations', name_cn='人力资源管理及雇佣关系硕士', field='人力资源', tpl='HRM',
         background='2:1（平均分 60%）及以上；官网明确：any discipline（不限本科专业）',
         prereq='不限本科专业',
         note='CIPD 认证方向：UHRP（HR 全序列 + 劳动法 + 数据驱动 HRM）最对口；其他管理类专业属转换路线。',
         url='https://www.alliancembs.manchester.ac.uk/study/masters/msc-human-resource-management-and-employment-relations/'),
    dict(id='MAN-BPSY', name='MSc Business Psychology', name_cn='商业心理学硕士', field='人力资源', tpl='HRM',
         background='2:1（平均分 60%）及以上；官网：接受心理学（无 GBC）或社会学、人类学等社科相关背景',
         prereq='偏好心理/社科相关背景（非硬性 GBC）',
         note='组织行为与人力分析方向：UHRP（决策心理学、组织变革、多元化、绩效管理）最对口；其他商科专业偏弱。',
         url='https://www.alliancembs.manchester.ac.uk/study/masters/msc-business-psychology/'),
])

# ================================================================ 英国 12 校（LSE / Imperial / UCL / Edinburgh / KCL / Bristol / Glasgow / Birmingham / Leeds / Durham / Southampton / Nottingham）
from bmasters_uk import add_uk
add_uk(S, TPL)

# ================================================================ 美国 6 所商学院（JHU Carey / Rochester Simon / BU Questrom / USC Marshall / Maryland Smith / UIUC Gies）
from bmasters_us import add_us
add_us(S, TPL)

# ================================================================ GMAT/GRE 复核（2026-12-30，按各校官网项目页逐条核对）
_GRE_FIX = {
    # 曼彻斯特：会计/金融四个项目官网写明「申请时不要求，但定量课程不足者可能被要求在初审后补交」
    'MAN-ACC': ('required_for_specific', '官网：申请时不需要 GMAT/GRE，但若学位定量课程不足，招生团队可能在初审后要求补交（MSc Accounting）'),
    'MAN-AF': ('required_for_specific', '官网：申请时不需要 GMAT/GRE，但若学位定量课程不足，招生团队可能在初审后要求补交（MSc Accounting and Finance）'),
    'MAN-FIN': ('required_for_specific', '官网：申请时不需要 GMAT/GRE，但若学位定量课程不足，招生团队可能在初审后要求补交（MSc Finance）'),
    'MAN-QFIN': ('required_for_specific', '官网：申请时不需要 GMAT/GRE，但若学位定量课程不足，招生团队可能在初审后要求补交（MSc Quantitative Finance）'),
    # LSE：按项目逐条核对（项目页写明「无英国本科学位者必须提交」的为 required_for_specific）
    'LSE-ACCAF': ('required_for_specific', '官网：无英国本科学位的申请人必须提交 GMAT 或 GRE（Additional tests）'),
    'LSE-ACCAN': ('required_for_specific', '官网：无英国本科学位的申请人必须提交 GMAT 或 GRE（Additional tests）'),
    'LSE-ACCS': ('not_required', '官网项目页未要求 GMAT/GRE（无 Additional tests 条款）'),
    'LSE-FIN': ('required_for_specific', '官网：无英国本科学位者必须提交 GMAT 或 GRE（GMAT strongly preferred）；英国学位者建议提交'),
    'LSE-FINPE': ('required_for_specific', '官网：无英国本科学位者必须提交 GMAT 或 GRE（GMAT strongly preferred）'),
    'LSE-FINRISK': ('required_for_specific', '官网：无英国本科学位者必须提交 GMAT 或 GRE（GMAT strongly preferred）'),
    'LSE-FINEC': ('required_for_specific', '官网：无英国三年制本科学位者必须提交 GMAT 或 GRE'),
    'LSE-FINMATH': ('not_required', '官网项目页未要求 GMAT/GRE'),
    'LSE-REEF': ('not_required', '官网项目页未要求 GMAT/GRE'),
    'LSE-ECON': ('required_for_specific', '官网：不持英国经济学本科学位者须提交 GRE（Additonal tests：GRE/GMAT requirement）'),
    'LSE-ECON2': ('required', '官网：所有申请人必须提交 GRE 成绩（All applicants must submit a GRE score）'),
    'LSE-EME': ('required_for_specific', '官网：不持英国经济学本科学位者须提交 GRE'),
    'LSE-EECC': ('not_required', '官网项目页未要求 GMAT/GRE'),
    'LSE-MGT': ('required_for_specific', '官网：无英国本硕学位者必须提交 GMAT 或 GRE；英国学位者可选提交（量化能力证明）'),
    'LSE-GMGT': ('required_for_specific', '官网：无英国本硕学位者必须提交 GMAT 或 GRE'),
    'LSE-MISDI': ('optional', '官网：GRE/GMAT is not required，但好成绩会让申请更有优势'),
    'LSE-MSEA': ('required', '官网：所有申请人须提交 GMAT 或 GRE（仅 LSE 在读/校友特定专业可豁免）'),
    'LSE-MKT': ('required_for_specific', '官网：建议所有申请人提交 GMAT/GRE；无英国本硕学位者必须提交'),
    'LSE-HRO': ('optional', '官网：GRE/GMAT is not required；好成绩可能加分'),
    'LSE-SIE': ('optional', '官网：GMAT/GRE is not required；好成绩可能加分'),
    'LSE-ORA': ('not_required', '官网项目页未要求 GMAT/GRE'),
    # UCL
    'UCL-ECON': ('required_for_specific', '官网：本科主要在英国以外完成的申请人必须提交 GRE General，Quantitative ≥162'),
    'UCL-FIN': ('optional', '官网：GMAT/GRE 不要求；GRE Quant 162+ 或 GMAT/GMAT Focus ≥80th percentile 可加分（strong scores add weight）'),
    'UCL-FDS': ('optional', '官网：initial application 不要求 GRE/GMAT；GRE Quantitative ≥165 可加分'),
    'UCL-CIL': ('not_required', '官网：this programme does not require GMAT/GRE（有成绩可自愿提交）'),
    # 爱丁堡：商学院 FAQ 写明 MSc 均不需要 GMAT，但 CCFI 可能要求
    'ED-CCFI': ('optional', '官网：GMAT/GRE 非申请必需；若学术背景未达最低要求，可能被要求补交（GMAT 555+ / 旧版 600+；GRE 315+）'),
    # 南安普顿
    'SOU-ECON': ('optional', '官网：GMAT/GRE not required；强 GRE Quant（162+）或 GMAT/GMAT Focus（≥80th percentile）可加分'),
}
_GRE_FIX.update({
    'UMD-MSA': ('not_required', '官网：会计硕士（MSA）不要求 GMAT/GRE'),
    'UMD-MIM': ('not_required', '官网：管理学研究硕士（MiM）不要求 GMAT/GRE'),
    'UMD-MSF': ('required_for_specific', '官网：金融硕士要求 GMAT/GRE，但量化学位 GPA 3.2/4 或 24 个月相关工作经验可申请豁免'),
    'USC-MSF': ('optional', '官网：GMAT/GRE is optional（可选提交）；TOEFL/IELTS 为国际生必交'),
    'JHU-MFIN': ('optional', '官网：GMAT/GRE score (optional)；TOEFL 100 / IELTS 7.0 为 preferred minimums'),
    'JHU-MBAAI': ('optional', '官网：GMAT/GRE score (optional)；TOEFL 100 / IELTS 7.0 为 preferred minimums'),
})
for t in T:
    if t['id'] in _GRE_FIX:
        t['gre_status'], t['gre'] = _GRE_FIX[t['id']]

TPL['WM'] = ({'F': 1, 'M': 1, 'E': 1}, {'F': 45, 'M': 35, 'E': 20})
TPL['ACCS'] = ({'A': 2, 'F': 1, 'E': 1}, {'A': 60, 'F': 25, 'E': 15})
TPL['CONV'] = ({'M': 1}, {'M': 100})


def evaluate(profile, req, weights):
    """与 masters.html 的 evaluate() 完全一致：score = round(Σ w·min(lv/r,1) / Σ w · 100)。"""
    wsum = 0.0
    acc = 0.0
    severe = 0
    for k, w in weights.items():
        if req.get(k, 0) <= 0:
            continue
        lv = profile.get(k, 0)
        r = req[k]
        wsum += w
        acc += w * min(lv / r, 1.0)
        if lv <= r - 1 and w >= 15:
            severe += 1
    score = round(acc / wsum * 100) if wsum else 0
    if score >= 85 and severe == 0:
        return 'A', score
    if score >= 70 and severe <= 1:
        return 'B', score
    if score >= 55:
        return 'C', score
    return 'D', score


def _scope_str(targets):
    by = {}
    for t in targets:
        by.setdefault(t['country'], set()).add(t['uni'])
    parts = []
    for c in ['中国香港', '新加坡', '英国', '美国']:
        if c in by:
            parts.append('%s %d' % (c, len(by[c])))
    nu = sum(len(v) for v in by.values())
    return '西浦 11 个商科本科专业（IBSS 10 个 + 太仓智能金融与商业学院 1 个）× %d 所商学院（%s）× %d 个硕士项目' % (nu, '、'.join(parts), len(targets))


def main():
    targets = []
    for i, t in enumerate(T):
        req, w = TPL[t['tpl']]
        targets.append({
            'id': t['id'], 'uni': t['uni'], 'uni_cn': t['uni_cn'], 'country': t['country'],
            'name': t['name'], 'name_cn': t['name_cn'], 'field': t['field'], 'tpl': t['tpl'],
            'background': t['background'], 'prereq': t['prereq'], 'gpa_lang': t['gpa_lang'],
            'gre': t['gre'], 'gre_status': t['gre_status'], 'note': t['note'], 'url': t['url'],
            'req': req, 'weights': w, 'checked': '2026-12-30',
            # CONV 转换型模板（不限背景）单独标记：前端不显示 100% 分数，改「不限背景 · 可申」
            'is_conv': t['tpl'] == 'CONV',
        })
    data = {
        'updated': '2026-12-30',
        'scope': _scope_str(targets),
        'method': '匹配度 = Σ(权重 × min(本科等级 / 要求等级, 1)) / Σ权重 × 100；A ≥85 且无重大缺口，B ≥70，C ≥55，其余 D。等级 0-2 仅表示本科课程覆盖，不代表录取概率。',
        'categories': CATS,
        'majors': [dict(code=m['code'], cn=m['cn'], school=m['school'], campus=m['campus'], degree=m['degree'],
                        profile=m['profile'], note=m['note'], summary=m['summary']) for m in MAJORS],
        'targets': targets,
    }
    # P1：画像学分化证据 + 成绩/语言门槛结构化
    import p1_enrich as _P1
    _P1.enrich('bmasters', data['majors'], data['targets'])
    with open(os.path.join(DATA, 'bmasters.json'), 'w', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, indent=1)
    with open(os.path.join(DATA, 'bmasters.js'), 'w', encoding='utf-8') as f:
        f.write('window.BMASTERS_DATA = ')
        json.dump(data, f, ensure_ascii=False, separators=(',', ':'))
        f.write(';\n')
    # 统计
    unis = sorted(set(t['uni'] for t in targets))
    print('targets', len(targets), 'majors', len(data['majors']), 'unis', len(unis), 'fields', len(set(t['field'] for t in targets)))
    for m in MAJORS:
        res = [evaluate(m['profile'], t['req'], t['weights'])[0] for t in targets]
        print('  %-5s %-22s A%2d B%2d C%2d D%2d' % (m['code'], m['cn'][:10], res.count('A'), res.count('B'), res.count('C'), res.count('D')))
    from collections import Counter
    print('  fields:', dict(Counter(t['field'] for t in targets)))
    print('  unis:', dict(Counter(t['uni_cn'] for t in targets)))


if __name__ == '__main__':
    main()
