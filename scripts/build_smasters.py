# -*- coding: utf-8 -*-
# 理科硕士匹配（生命与自然科学学院 AoLNS + 数学与物理学院 SMP）——构建 data/smasters.json / smasters.js
import json, os

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
UPDATED = '2026-12-30'

CATS = {'B': '生物 / 医学', 'C': '化学', 'P': '物理', 'M': '数学', 'S': '统计 / 数据', 'D': '编程 / 计算', 'E': '环境 / 地球', 'R': '研究 / 实验'}
CAT_ORDER = ['B', 'C', 'P', 'M', 'S', 'D', 'E', 'R']

TPL = {
    'bio_research':  ({'B': 2, 'R': 1}, {'B': 70, 'R': 30}),
    'bio_biotech':   ({'B': 2, 'C': 1, 'R': 1}, {'B': 60, 'C': 15, 'R': 25}),
    'genetics':      ({'B': 2, 'R': 1}, {'B': 70, 'R': 30}),
    'cancer':        ({'B': 2, 'R': 1}, {'B': 65, 'R': 35}),
    'bioinfo':       ({'B': 1, 'M': 1, 'S': 1, 'D': 1}, {'B': 30, 'M': 20, 'S': 20, 'D': 30}),
    'drug_disc':     ({'B': 1, 'C': 2, 'R': 1}, {'B': 30, 'C': 50, 'R': 20}),
    'pharm_model':   ({'B': 1, 'C': 1, 'S': 1, 'D': 1}, {'B': 25, 'C': 25, 'S': 25, 'D': 25}),
    'chemistry':     ({'C': 2, 'M': 1, 'R': 1}, {'C': 70, 'M': 15, 'R': 15}),
    'materials':     ({'C': 1, 'M': 1, 'P': 1, 'R': 1}, {'C': 30, 'M': 20, 'P': 30, 'R': 20}),
    'env_data':      ({'E': 1, 'S': 1, 'D': 1}, {'E': 40, 'S': 35, 'D': 25}),
    'env_mon':       ({'E': 2, 'R': 1}, {'E': 75, 'R': 25}),
    'env_policy':    ({'E': 1, 'R': 1}, {'E': 50, 'R': 50}),
    'stats':         ({'M': 2, 'S': 2}, {'M': 50, 'S': 50}),
    'or_ds':         ({'M': 2, 'S': 1, 'D': 1}, {'M': 45, 'S': 30, 'D': 25}),
    'data_sci':      ({'M': 1, 'S': 2, 'D': 2}, {'M': 25, 'S': 40, 'D': 35}),
    'psych_res':     ({'B': 1, 'S': 2, 'R': 2}, {'B': 35, 'S': 35, 'R': 30}),
    'psych_conv':    ({'B': 1, 'R': 1}, {'B': 50, 'R': 50}),
    'physics':       ({'P': 2, 'M': 2}, {'P': 60, 'M': 40}),
    'math':          ({'M': 2}, {'M': 100}),
    'actuarial':     ({'M': 2, 'S': 2}, {'M': 55, 'S': 45}),
    'biotech_biz':   ({'B': 2, 'R': 1}, {'B': 65, 'R': 35}),
}

AOLNS = '生命与自然科学学院（AoLNS）'
SMP = '数学与物理学院（SMP）'
MAJORS = [
    ('UBMS', '生物医学科学', AOLNS, '苏州', 'BSc',
     {'B': 2, 'C': 1, 'P': 0, 'M': 0, 'S': 1, 'D': 1, 'E': 1, 'R': 2},
     '核心是细胞与分子生物学、生化、遗传、人体解剖生理、微生物组学、发育、病理分子基础、蛋白结构、免疫、药理，外加组学技术与实践生物信息学；化学只有药学/生化背景（C=1），统计只有实验设计与生物医学统计（S=1），编程来自实践生物信息学与 AI（D=1）；研究/实验训练很强（BIO301 研究项目 + FYP + 科研伦理，R=2）。整体是“生物医学实验科学”画像，适合分子生物、细胞生物、遗传、癌症、免疫、生物医药类硕士。',
     '生物医学实验科学：细胞/分子+遗传+组学+免疫/药理；定量与计算为工具级。'),
    ('UPHS', '药学', AOLNS, '苏州', 'BSc',
     {'B': 2, 'C': 2, 'P': 0, 'M': 0, 'S': 0, 'D': 1, 'E': 0, 'R': 2},
     '课程一半是药学（药剂学、药动学、药理毒理、药物分析、天然药物、药物化学、药物设计、纳米医学、临床药学、医院药学、药经与监管、质量控制、药动学建模），一半是化学（有机 I/II、医药化学、药剂物理化学、药物分析、药物化学 II、天然药物、药物发现与开发）；生物医学基础由生理药理、微生物免疫、生化提供（B=2）。无统计与编程课程（S=0, M=0），D=1 来自药动学建模的数值应用。适合药物发现、药物化学、制药/生物制药、临床药学方向。',
     '药学×化学双主线：药剂/药动/药理+药物化学+药物分析；定量与计算为工具级。'),
    ('UMTS', '材料科学与工程', AOLNS, '苏州', 'BEng',
     {'B': 0, 'C': 1, 'P': 1, 'M': 2, 'S': 1, 'D': 1, 'E': 1, 'R': 2},
     '材料深度课很全（材料结构、性质、物理化学、合成加工、表征、计算材料学、纳米材料、功能材料、电化学与能量转换、失效分析、复合材料、AI 材料设计），基础化学只有无机/物化/化工基础各一门（C=1），物理为固体物理与半导体（P=1）；数学统计与数值方法、编程齐备（M=2, S=1, D=1）。适宜材料、纳米、能源材料、材料化学与计算材料方向，纯化学/化工硕士偏弱。',
     '材料科学主线：结构-性能-表征-合成，数学与计算基础扎实，化学为基础级。'),
    ('UENV', '环境科学', AOLNS, '苏州', 'BSc',
     {'B': 1, 'C': 1, 'P': 0, 'M': 0, 'S': 2, 'D': 1, 'E': 2, 'R': 2},
     '环境全覆盖：环境化学 I/II、生态学、定量野外技能、土壤与水文、大气、水生/陆地生态、生物地球化学、可持续能源与环境、环境变化、生态修复、环境政策、环境影响评估、环境仪器、微生物生态、实地课；数学仅统计与数据处理（S=2），无高等数学与物理（M=0, P=0），化学为导论级（C=1）。适合环境科学、环境管理/影响评估、生态、可持续方向。',
     '环境科学主线：环境化学+生态系统+环境监测/影响评估+环境政策，统计为定量支柱。'),
    ('UBIP', '生物制药', AOLNS, '苏州', 'BEng',
     {'B': 2, 'C': 2, 'P': 0, 'M': 0, 'S': 0, 'D': 1, 'E': 0, 'R': 2},
     '生物+化学+工艺三线并行：生化、遗传、细胞分子、微生物、免疫、基因组学、分子生物学、生物制品开发、生物分析、发酵技术；有机 I/II、医药化学、物理化学、分析化学 I/II、制药工艺、工业化学、化工与技经；化工原理 I/II、生物工艺、制药工程自动化。无统计/编程课程（S=0, D=1 来自自动化）。适合生物制药、生物工程、制药工艺、药物发现方向。',
     '生物制药工艺主线：生物科学+化学+化工/发酵工艺，工程属性强于 UPHS。'),
    ('UCHM', '应用化学', AOLNS, '苏州', 'BSc',
     {'B': 1, 'C': 2, 'P': 1, 'M': 1, 'S': 0, 'D': 1, 'E': 1, 'R': 2},
     '化学主干最完整：无机、有机 I/II/III、物理化学、分析化学、仪器光谱、生物化学、药物化学、天然药物化学、计算化学、绿色化学、工业化学、化工原理、高分子化学/物理、材料化学、应用催化、纳米材料、环境化学。数学物理为支撑（M=1, P=1），统计为 0。纯化学、药物化学、材料化学、催化、绿色化学方向的主线专业。',
     '化学主干专业：有机-无机-物化-分析全链条，带药物化学/材料/催化/环境交叉。'),
    ('UAST', '应用统计（生物统计）', SMP, '苏州', 'BSc',
     {'B': 1, 'C': 0, 'P': 0, 'M': 2, 'S': 2, 'D': 2, 'E': 0, 'R': 2},
     '数学基础（线代、微积分、数学方法）+ 概率论、分布理论、数理统计、线性模型、随机过程、非参数、多元、贝叶斯、实验设计、生存分析、时间序列、抽样调查、生物统计与 R、SAS、临床试验、统计咨询、预测方法、大数据分析、机器学习、医学统计方法；另有遗传/药理/流行病学与科研伦理。统计+数据科学双强（S=2, D=2）。适合统计、生物统计、数据科学、精算、运筹方向。',
     '统计与数据双主线：数理统计全课程+生物统计/临床试验+机器学习与大数据。'),
    ('UPSY', '心理学', SMP, '苏州', 'BSc',
     {'B': 1, 'C': 0, 'P': 0, 'M': 1, 'S': 2, 'D': 1, 'E': 0, 'R': 2},
     '心理学全分支（认知、发展、社会、临床、变态、组织、文化、学习、批判、神经心理）加方法论系列：心理学方法论、研究方法、心理统计、心理测试、行为数据分析、高级统计、质性方法、行为数据分析、脑与行为；研究项目 + 毕业论文（10）+ 20 学分 FYP + 科研伦理。方法学与统计训练强（S=2, R=2），量化编程 D=1（行为数据分析）。',
     '心理学+研究方法学双主线：全分支课程+高级统计/行为数据分析+两段研究训练。'),
    ('UBIF', '生物信息学', AOLNS, '苏州', 'BSc',
     {'B': 2, 'C': 1, 'P': 0, 'M': 1, 'S': 2, 'D': 2, 'E': 0, 'R': 2},
     '生物基础很厚（生化、细胞分子、遗传、微生物、基因组、蛋白结构、分子遗传、细胞信号与癌症、免疫、组学分析、计算生物学、系统生物学、基因编辑、生物制品、生物分析、蛋白质组、药物设计、癌症生物学、流行病学、结构生物学、基因治疗、微生物组、代谢通量、转录组、智能工业、生物信息工具、基因组学、生物影像）+ 编程、数据库（D=2）。数学为 1（M=1），统计偏组学分析（S=2）。生物信息、计算生物学、基因组学方向最对口。',
     '生物信息学主线：生物+组学实验 + 编程/数据库/组学分析，计算与生物双强。'),
    ('UBIO', '生物科学', AOLNS, '苏州', 'BSc',
     {'B': 2, 'C': 1, 'P': 0, 'M': 1, 'S': 1, 'D': 1, 'E': 1, 'R': 2},
     '生物学通才：细胞分子、生化、遗传、实验设计、人体解剖、微生物、发育、生态、组学、免疫、基因组、蛋白、分子遗传、药理、动物生理、微生物组、生物信息、计算生物、生态演化、系统生物、生物多样性、生物地球、神经生物学、生物技术、生物制剂、生物伦理；研究项目 + FYP。适合生物科学、分子生物、生物技术、生态方向，纯化学/化学工程方向不适配。',
     '生物科学通才：分子-细胞-遗传-生态-神经全覆盖，计算与统计为工具级。'),
    ('UAPH', '应用物理', SMP, '苏州', 'BSc',
     {'B': 0, 'C': 0, 'P': 2, 'M': 2, 'S': 1, 'D': 1, 'E': 0, 'R': 2},
     '物理全课程：力学、电磁学、数学物理、热物理、光学、量子物理、固体物理 I/II、原子核、粒子、天体、统计与场论、凝聚态、材料物理、量子力学、电动力学、理论力学、统计力学、计算物理、相对论、光谱学、激光物理、纳米物理、低维物理、高等物理实验、课题组与研究项目；数学物理方法齐备（M=2, P=2）。适合物理、理论物理、凝聚态、材料物理、量子科技方向。',
     '物理学主干：经典-量子-凝聚态-粒子天体全谱 + 计算物理与实验训练。'),
    ('UAMA', '数学与应用数学', SMP, '苏州', 'BSc',
     {'B': 0, 'C': 0, 'P': 1, 'M': 2, 'S': 1, 'D': 1, 'E': 0, 'R': 2},
     '纯数与应用数学双线：实分析、复分析、拓扑、泛函、数论、抽象代数、代数几何、微分几何、黎曼几何、偏微分方程、动力系统、组合、编码、图论、谱理论；应用侧：概率论、数学建模、微分方程、数值方法、运筹学、随机过程、数学金融、数理统计、数学模型。数学理论深度最高（M=2），统计与计算为中等（S=1, D=1）。纯数学、应用数学、统计、数据科学、运营方向皆可。',
     '数学理论深度最强：分析-代数-几何-拓扑全链条 + 应用/统计/计算支线。'),
    ('UASC', '精算学', SMP, '苏州', 'BSc',
     {'B': 0, 'C': 0, 'P': 0, 'M': 2, 'S': 2, 'D': 1, 'E': 0, 'R': 2},
     '精算认证导向：概率、数理统计、回归、随机过程、生存模型、精算模型/数学/寿险/非寿险/风险理论/实务、金融数学、投资学、信度理论、极值理论、时间序列、贝叶斯、数据分析、精算研究；数学与统计双高（M=2, S=2），量化金融类课程丰富。适合精算、统计、金融数学、数据科学方向。',
     '精算学主线：精算核心课程 + 概率统计 + 金融数学/风险模型。'),
    ('UFMA', '金融数学', SMP, '苏州', 'BSc',
     {'B': 0, 'C': 0, 'P': 0, 'M': 2, 'S': 2, 'D': 1, 'E': 0, 'R': 2},
     '数学基础（实分析、线代、概率、数理统计、微分方程、数值方法）+ 金融数学核心：随机微积分、随机过程、金融数学、期权定价、固定收益、风险管理、蒙特卡洛、信用风险、金融数据、机器学习、金融计量、高频交易、量化投资、编程；计量与编程应用强。适合金融数学、统计、量化金融、数据科学方向。',
     '金融数学主线：随机分析/衍生品/风险管理 + 数学与统计基础。'),
]

T = []
def add(tid, uni, uni_cn, name, name_cn, field, tpl, background, prereq, gpa_lang, note, url, gre='理科项目不设 GMAT/GRE 类笔试，按官网成绩与语言要求审核', exclude=None):
    r, w = TPL[tpl]
    T.append(dict(id=tid, uni=uni, uni_cn=uni_cn, country='英国', name=name, name_cn=name_cn, field=field, tpl=tpl,
                  background=background, prereq=prereq, gpa_lang=gpa_lang, gre=gre, gre_status='not_required', note=note,
                  url=url, req=r, weights=w, exclude=exclude or []))

SHF, MAN, SOT, KCL, LEE, WAR = 'University of Sheffield', 'The University of Manchester', 'University of Southampton', 'King\'s College London', 'University of Leeds', 'University of Warwick'
SHF_CN, MAN_CN, SOT_CN, KCL_CN, LEE_CN, WAR_CN = '谢菲尔德大学', '曼彻斯特大学', '南安普顿大学', '伦敦国王学院', '利兹大学', '华威大学'

# ================= 谢菲尔德大学（Sheffield） =================
add('SHF-MBB', SHF, SHF_CN, 'Molecular Biology and Biotechnology MSc', '分子生物学与生物技术', '生物 / 生物技术', 'bio_biotech',
    '2:1 相关本科（生化、生物、生物技术、植物学、化学、医学检验、微生物、分子生物、动物学），需修生物化学与分子生物学，并至少修生物技术/细胞生物学/微生物学之一',
    'Biochemistry + Molecular Biology + (Biotechnology / Cell Biology / Microbiology 之一)', '2:1 相关学科；IELTS 6.5（各项 6.0）',
    '官网 2027 版明确列接受专业：生化/生物/生物技术/微生物/分子生物/化学/医学检验等；UBMS、UBIO、UBIF、UBIP 均覆盖生化+分子生物+细胞/微生物；UCHM 有生物化学但缺分子生物学核心模块，属边缘',
    'https://sheffield.ac.uk/postgraduate/taught/courses/2027/molecular-biology-and-biotechnology-msc')
add('SHF-HMG', SHF, SHF_CN, 'Human and Molecular Genetics MSc', '人类与分子遗传学', '遗传学', 'genetics',
    '2:1 相关本科（生化、生物医学、生物技术、遗传学、医学遗传、医学、微生物、分子生物），需修遗传学 + 生化/细胞/分子生物学之一',
    'Genetics + (Biochemistry / Cell Biology / Molecular Biology 之一)', '2:1 相关学科；IELTS 6.5（各项 6.0）',
    'UBMS、UBIO、UBIF 均有遗传学 + 生化/细胞/分子组合；UPHS、UCHM 无遗传学课程，不匹配',
    'https://sheffield.ac.uk/postgraduate/taught/courses/2027/human-and-molecular-genetics-msc')
add('SHF-CBT', SHF, SHF_CN, 'Cancer Biology and Therapeutics MSc', '癌症生物学与治疗', '生物医学', 'cancer',
    '2:1 相关本科（生化、生物、生物医学、生物科学、牙医、遗传、医学、分子生物、药学等）',
    '生物医学/生物科学背景', '2:1 相关学科；IELTS 7.0（各项 6.5）',
    '接受药学背景，UPHS 可申；UBMS、UBIO、UBIF 强匹配。语言要求高于常规（7.0）',
    'https://sheffield.ac.uk/postgraduate/taught/courses/2027/cancer-biology-and-therapeutics-msc')
add('SHF-DDS', SHF, SHF_CN, 'Drug Discovery Science MSc', '药物发现科学', '药物化学 / 药学', 'drug_disc',
    '2:1 相关本科：化学、药物化学、药学、制药工程、中药学，或生化/生物医学/生物技术/药理等需满足模块要求',
    'Area1（有机/药物/天然药物/药物化学）至少 1 门 + Area2（分析化学/生化/微生物/药理/毒理）至少 1 门',
    '2:1 相关学科；IELTS 6.5（各项 6.0）',
    '对 UCHM（有机 I-III + 药物化学 + 分析）与 UPHS（有机 + 药物化学 + 药理/药物分析）最对口；UBIP、UBMS 需靠 Area1 有机/药物化学模块支撑',
    'https://sheffield.ac.uk/postgraduate/taught/courses/2026/drug-discovery-science-msc')
add('SHF-MSE', SHF, SHF_CN, 'Materials Science and Engineering MSc', '材料科学与工程', '材料', 'materials',
    '2:1 相关本科：航空/生物化学/生物医学工程/生物/生物医学/化工/化学/土木/通用工程/材料/机械/冶金/新能源材料/物理/高分子等；需至少一门数学（微积分/线代）',
    '数学（微积分或线性代数）+ 材料/物理/化学/工程相关背景', '2:1 相关学科；IELTS 6.5（各项 6.0）',
    'UMTS 最对口（材料全课程 + 数学统计齐备）；UCHM（化学+材料化学+物化）、UAPH（固体物理/材料物理/纳米物理）、UENV（环境化学/物理化学）亦可申',
    'https://sheffield.ac.uk/postgraduate/taught/courses/2027/materials-science-and-engineering-msc')
add('SHF-CHEM', SHF, SHF_CN, 'Chemistry MSc', '化学', '化学', 'chemistry',
    '2:1 相关本科：化学、分析化学、工业化学、材料科学；化工/材料工程需看化学模块比例；化学仅为辅修者不受理',
    '化学为主修（化学占学位主体）', '2:1 化学相关；IELTS 6.5（各项 6.0）',
    'UCHM 完全对口；UPHS 化学课程约一半（有机/医药化学/物化/分析）属边缘偏弱；UMTS/UENV/UBIP 化学仅为导论级，不满足“化学为主修”',
    'https://sheffield.ac.uk/postgraduate/taught/courses/2027/chemistry-msc')
add('SHF-STAT', SHF, SHF_CN, 'Statistics MSc', '统计学', '统计', 'stats',
    '2:1 相关本科，需覆盖数学（微积分、线代）、概率/随机过程、统计（线性模型、多元、机器学习、时间序列等）三类模块，且数学类课程至少占学位 50%',
    '数学 + 概率 + 统计三类模块；数学占比 ≥50%', '2:1；IELTS 6.5（各项 6.0）',
    'UAST、UASC、UFMA、UAMA 均满足；UAST 数学类课程占比高且统计模块最全',
    'https://sheffield.ac.uk/postgraduate/taught/courses/2026/statistics-msc')
add('SHF-SFM', SHF, SHF_CN, 'Statistics with Financial Mathematics MSc', '统计与金融数学', '统计 / 金融数学', 'stats',
    '2:1 相关本科，需概率、统计、分析或精算背景（至少两门），并修过数学分析（实分析/复分析/随机）或同等数学基础',
    '概率/统计/分析/精算 ≥2 门 + 数学分析入门', '2:1；IELTS 6.5（各项 6.0）',
    'UAMA（实分析/复分析/随机过程/数理统计）、UFMA（实分析/随机过程/金融数学/期权定价）、UASC（精算）最对口；UAST 缺数学分析，属边缘',
    'https://sheffield.ac.uk/postgraduate/taught/courses/2026/statistics-financial-mathematics-msc')
add('SHF-ESD', SHF, SHF_CN, 'Environmental Science and Data MSc', '环境科学与数据', '环境 / 数据', 'env_data',
    '2:1 相关本科：环境科学、地球科学、STEM（科学/技术/工程/数学）、定量社会科学（地理、经济、社会学）',
    '环境/地球科学或 STEM 背景，具备数据分析意愿', '2:1 相关学科；IELTS 6.5（各项 6.0）',
    'UENV 完全对口（环境科学全课程 + 环境仪器/统计）；UMTS（AI 材料设计/数值方法）、UAST（统计+大数据）亦可作为跨申选项',
    'https://sheffield.ac.uk/postgraduate/taught/courses/2026/environmental-science-and-data-msc')
add('SHF-PRM', SHF, SHF_CN, 'Psychological Research Methods MSc', '心理学研究方法', '心理学', 'psych_res',
    '2:1 心理学相关本科（实验心理学、心理学、心理学与研究方法、定量心理学），需至少一门研究方法/心理统计类模块',
    '心理学主修 + 研究方法/心理统计模块', '2:1 相关学科；IELTS 6.5（各项 6.0）',
    'UPSY 完全对口（心理学方法论、研究方法、心理统计、高级统计、行为数据分析）；其他专业需心理学背景，不建议跨申',
    'https://sheffield.ac.uk/postgraduate/taught/courses/2027/psychological-research-methods-msc')
add('SHF-PEC', SHF, SHF_CN, 'Psychology and Education (Conversion) MSc', '心理学与教育（转换课程）', '心理学', 'psych_conv',
    '2:1 任意学科本科（无条件专业限制）；BPS 认证转换课程',
    '任何专业均可申（2:1）', '2:1 任意学科；IELTS 6.5（各项 6.0）',
    '唯一对非心理学背景开放的 BPS 转换路径；UPSY 可申更对口的 PRM；其他 13 个专业均可作为转心理学的备选',
    'https://sheffield.ac.uk/postgraduate/taught/courses/2027/psychology-and-education-conversion-msc')
add('SHF-PHYS', SHF, SHF_CN, 'Physics MSc', '物理学', '物理', 'physics',
    '2:1 物理学或含物理命名模块的学位，需至少 4 门：动力学、电磁学、力学、物理、量子力学、相对论',
    '力学 + 电磁学 + 量子力学 等 ≥4 门物理模块', '2:1；IELTS 6.5（各项 6.0）',
    'UAPH 完全对口（力学、电磁学、量子物理、量子力学、相对论等远超 4 门）；UAMA 有理论力学/数学物理但缺电磁学/量子，属边缘',
    'https://sheffield.ac.uk/postgraduate/taught/courses/2027/physics-msc')
add('SHF-ASTRO', SHF, SHF_CN, 'Astrophysics MSc', '天体物理学', '物理', 'physics',
    '2:1 物理学或含物理命名模块的学位，需至少 4 门：宇宙学、动力学、电磁学、力学、物理、量子、相对论',
    '物理核心模块（力学/电磁/量子/相对论/宇宙学）≥4 门', '2:1；IELTS 6.5（各项 6.0）',
    'UAPH 有粒子物理/天体物理/相对论等多门课，强匹配',
    'https://sheffield.ac.uk/postgraduate/taught/courses/2027/astrophysics-msc')
add('SHF-MATH', SHF, SHF_CN, 'Mathematics MSc', '数学', '数学', 'math',
    '2:1 数学本科',
    '数学主修', '2:1 数学；IELTS 6.5（各项 6.0）',
    'UAMA 完全对口；UAST、UASC、UFMA 数学课程多但非数学主修，视为边缘；UAPH 不适合',
    'https://sheffield.ac.uk/postgraduate/taught/courses/2027/mathematics-msc')

# ================= 曼彻斯特大学（Manchester） =================
add('MAN-BSYS', MAN, MAN_CN, 'MSc Bioinformatics and Systems Biology', '生物信息学与系统生物学', '生物信息', 'bioinfo',
    '2:1（Upper Second）生物科学、医学科学、物理科学、计算机科学或数学；需体现相关课程模块；Lower Second + 研究经历可个案考虑',
    '生物/医学/物理/计算/数学任一 + 相关模块', '2:1；IELTS 6.0（各项 6.0，需配 6 周语言班）',
    'UBIF 最对口（组学分析、计算生物学、系统生物学、编程、数据库）；UAST（统计+机器学习+生物统计）亦可；UBMS（实践生物信息学）为边缘',
    'https://www.manchester.ac.uk/study/masters/courses/list/08854/msc-bioinformatics-and-systems-biology/')
add('MAN-CELL', MAN, MAN_CN, 'MSc Cell Biology', '细胞生物学', '生物医学', 'bio_research',
    '2:1（均分 ≥65%）生物科学或生物医学科学；药学/医学背景需有显著实验室经验',
    '生物学/生物医学（含细胞与分子生物学模块）', '2:1 均分 65%+；IELTS 6.5（各项 6.5）',
    'UBMS、UBIO 完全对口；UPHS 需证明实验室经历；UBIP 亦可申',
    'https://www.manchester.ac.uk/study/masters/courses/list/08168/msc-cell-biology/')
add('MAN-MBDD', MAN, MAN_CN, 'MSc Model-based Drug Development (PK/PD Modelling)', '基于模型的药物开发（药动学/药效学建模）', '药学 / 生物医学', 'pharm_model',
    '2:2（Lower Second）药学、健康科学、生物医学、药理、化学、工程、数学、统计；需具备药动学/药效学兴趣、数值能力与编程经历',
    '药学/生物医学/化学/工程/数学/统计任一 + 数值与编程能力', '2:2（门槛较低）；IELTS 7.0（各项 6.5）',
    'UPHS 最对口（药动学、药动学建模、药理）；UAST（统计+建模）、UAMA/UFMA（数学+编程）、UBIF（编程）可作为数理背景路径；语言 7.0 需注意',
    'https://www.manchester.ac.uk/study/masters/courses/list/08749/msc-model-based-drug-development-pharmacokinetic-and-pharmacodynamic-modelling/')
add('MAN-CRMB', MAN, MAN_CN, 'MSc Cancer Research and Molecular Biomedicine', '癌症研究与分子生物医学', '生物医学', 'cancer',
    '2:1（均分 ≥65%）生物科学或生物医学科学，需体现癌症相关模块',
    '生物科学/生物医学 + 癌症相关模块', '2:1 均分 65%+；IELTS 6.5（各项 6.5）',
    'UBMS（疾病分子基础、免疫、药理）、UBIO（癌症/细胞生物学）、UBIF（细胞信号与癌症、癌症生物学）对口；UPHS 需证明癌症相关课程',
    'https://www.manchester.ac.uk/study/postgraduate-certificate-diploma/postgraduate-diploma-courses/08861/msc-cancer-research-and-molecular-biomedicine/')
add('MAN-ENVMM', MAN, MAN_CN, 'MSc Environmental Monitoring, Modelling and Reconstruction', '环境监测、建模与重建', '环境', 'env_mon',
    '2:1 地球科学、环境科学、地理或相关；化学、生物科学、数学、工程类毕业生同样欢迎',
    '环境/地球科学 或 化学/生物/数学/工程', '2:1；IELTS 6.5（英语要求见官网）',
    'UENV 完全对口（环境仪器、环境化学、定量野外技能、土壤水文、大气）；UMTS/UCHM 可作化学/材料跨申',
    'https://www.manchester.ac.uk/study/postgraduate-certificate-diploma/postgraduate-certificate-courses/02180/msc-environmental-monitoring-modelling-and-reconstruction/')
add('MAN-CHEM', MAN, MAN_CN, 'MSc Chemistry', '化学', '化学', 'chemistry',
    '2:1 化学本科，需具备有机、无机、物理与分析/实验室化学背景',
    '化学主修（有机+无机+物化+分析）', '2:1 化学；IELTS 6.5（各项 6.0）',
    'UCHM 完全对口（有机 I-III、无机 I/II、物化、分析、光谱）；UPHS 化学不足四分支，属边缘；UMTS/UENV 不具备',
    'https://www.manchester.ac.uk/study/masters/courses/list/08492/msc-chemistry/')
add('MAN-EIA', MAN, MAN_CN, 'MSc Environmental Impact Assessment & Management', '环境影响评估与管理', '环境管理', 'env_policy',
    '2:1 任意学科本科（any discipline）',
    '任何专业（2:1）', '2:1 任意学科；IELTS 6.5（写作 6.0）',
    'UENV 对口（环境影响评估、环境政策、环境变化）；其他专业可作为环境管理方向的转换选项',
    'https://www.manchester.ac.uk/study/masters/courses/list/09424/msc-environmental-impact-assessment-and-management/')

# ================= 南安普顿大学（Southampton） =================
add('SOT-CHEM', SOT, SOT_CN, 'MSc Chemistry', '化学', '化学', 'chemistry',
    '2:2 化学本科，或 2:2 且化学内容 ≥30%（不含实验模块），化学模块均分达 2:2',
    '化学（或 30% 化学内容）', '2:2（门槛较低）；IELTS 6.5（各项 6.0）',
    'UCHM 对口；UPHS（化学约半）与 UMTS（化学导论+物化）可尝试；门槛 2:2 是化学方向较稳的保底',
    'https://www.southampton.ac.uk/courses/chemistry-masters-msc')
add('SOT-STAT', SOT, SOT_CN, 'MSc Statistics', '统计学', '统计', 'stats',
    '2:1 高数学含量学位，数学与统计模块成绩高',
    '数学含量高的学位 + 数理统计好成绩', '2:1；IELTS 6.5（各项 6.0）',
    'UAST、UASC、UFMA、UAMA 全部对口',
    'https://www.southampton.ac.uk/courses/statistics-masters-msc')
add('SOT-ORDS', SOT, SOT_CN, 'MSc Operational Research and Data Science', '运筹学与数据科学', '运筹 / 数据', 'or_ds',
    '2:1 定量学科，数学模块须占学位相当比例且达 2:1',
    '定量学科（数学/统计/工程/经济）+ 大量数学模块', '2:1；IELTS 6.5（各项 6.0）',
    'UAMA（运筹学、数学模型、数值方法）、UAST（统计+机器学习）、UASC、UFMA 对口',
    'https://www.southampton.ac.uk/courses/operational-research-masters-msc')
add('SOT-DS', SOT, SOT_CN, 'MSc Data Science', '数据科学', '数据科学', 'data_sci',
    '2:1 计算机科学或紧密相关（计算机工程/软件工程/数学统计/物理），需 1 门编程（MATLAB/Python/Java/C/C++ 等）+ 1 门高等数学（统计与概率优先）',
    '编程 1 门 + 高等数学/统计 1 门', '2:1；IELTS 6.5（各项 6.0）',
    'UAST（统计+大数据+机器学习+编程）、UBIF（编程+数据库）、UFMA（编程+金融数据+机器学习）对口；UAMA 需有编程课程',
    'https://www.southampton.ac.uk/courses/data-science-masters-msc')
add('SOT-ACT', SOT, SOT_CN, 'MSc Actuarial Science', '精算学', '精算', 'actuarial',
    '2:1 定量学科（数学、统计、经济学等）',
    '定量学科（数学/统计/经济）', '2:1；IELTS 6.5（各项 6.0）',
    'UASC 完全对口；UFMA、UAST、UAMA 对口；学位含 IFoA 豁免课程',
    'https://www.southampton.ac.uk/courses/actuarial-science-masters-msc')
add('SOT-PRM', SOT, SOT_CN, 'MSc Psychology: Research Methods', '心理学：研究方法', '心理学', 'psych_res',
    '2:1 心理学或能证明含定量研究技能的相关学科',
    '心理学或含定量研究技能的相关学科', '2:1；IELTS 7.0（各项 6.5）',
    'UPSY 完全对口；ESRC 认可；语言要求 7.0',
    'https://www.southampton.ac.uk/courses/psychology-research-methods-masters-msc')

# ================= 伦敦国王学院（KCL） =================
add('KCL-AB', KCL, KCL_CN, 'MSc Applied Bioinformatics', '应用生物信息学', '生物信息', 'bioinfo',
    '2:1 生物或计算相关学科，均分 ≥60%',
    '生物学科 或 计算学科', '2:1；英语 Band D',
    'UBIF（生物+编程+数据库）最对口；UAST（统计+机器学习+生物统计）可作计算侧申请人；UBMS（实践生物信息学）边缘',
    'https://www.kcl.ac.uk/study/postgraduate-taught/courses/applied-bioinformatics')
add('KCL-BMSR', KCL, KCL_CN, 'Biomedical & Molecular Sciences Research MSc/MRes', '生物医学与分子科学研究', '生物医学', 'bio_research',
    '2:1 生物、分子生物或生物医学相关学科',
    '生物/分子生物/生物医学', '2:1；英语 Band D；MRes 方向需 ATAS',
    'UBMS、UBIO、UBIF 对口；UPHS 需生物医学相关模块（微生物免疫、生理药理、生化）支撑',
    'https://www.kcl.ac.uk/study/postgraduate-taught/courses/biomedical-and-molecular-sciences-research-msc-mres')

# ================= 利兹大学（Leeds） =================
add('LEE-BBE', LEE, LEE_CN, 'Biotechnology with Business Enterprise MSc', '生物技术与企业创业', '生物技术 / 生物制药', 'biotech_biz',
    '2:1 相关学科：生化、生物科学、药理、生物医学、生物技术、生化工程、自然科学等',
    '生命科学/生化工程相关背景', '2:1 相关学科；IELTS 6.5（各项 6.0）',
    'UBIP（发酵、生物制品、生物分析）、UBMS、UBIO、UBIF 对口；UCHM（生化+工业化学）可尝试',
    'https://courses.leeds.ac.uk/j480/biotechnology-with-business-enterprise-msc')
add('LEE-SED', LEE, LEE_CN, 'Sustainability, Environment and Development MSc', '可持续性、环境与发展', '环境管理', 'env_policy',
    '2:1 任意学科（鼓励 2:2 且有相关工作经验者申请）',
    '任何专业（2:1）', '2:1 任意学科；IELTS 6.5（各项 6.0）',
    'UENV 对口（可持续能源与环境、环境政策、环境影响评估）；其他专业可作环境管理方向转换',
    'https://courses.leeds.ac.uk/j985/')

# ================= 华威大学（Warwick） =================
add('WAR-MATH', WAR, WAR_CN, 'Mathematics (MSc)', '数学', '数学', 'math',
    '一等荣誉（First Class）数学或数学含量高的理科本科',
    '数学或数学含量极高的理科（一等）', 'First Class；IELTS 6.5（各项 6.0）',
    'UAMA 对口但要求一等；UAST/UASC/UFMA 数学含量高但非数学主修，属边缘；UAPH 不适合',
    'https://warwick.ac.uk/study/postgraduate/courses-2026/msc-mathematics/')

# ---- 准入名单（按学科边界，避免“只对模板打分”造成虚高）----
GROUPS = {
    'BIO': ['SHF-MBB', 'SHF-HMG', 'SHF-CBT', 'MAN-CELL', 'MAN-CRMB', 'KCL-BMSR', 'LEE-BBE'],
    'PHARM': ['SHF-DDS', 'MAN-MBDD'],
    'CHEM': ['SHF-CHEM', 'MAN-CHEM', 'SOT-CHEM'],
    'MAT': ['SHF-MSE'],
    'ENV': ['SHF-ESD', 'MAN-ENVMM', 'MAN-EIA', 'LEE-SED'],
    'STAT': ['SHF-STAT', 'SHF-SFM', 'SOT-STAT', 'SOT-ORDS', 'SOT-DS', 'SOT-ACT'],
    'MATH': ['SHF-MATH', 'WAR-MATH'],
    'PSY': ['SHF-PRM', 'SHF-PEC', 'SOT-PRM'],
    'PHYS': ['SHF-PHYS', 'SHF-ASTRO'],
    'BIOINFO': ['MAN-BSYS', 'KCL-AB'],
}
ALLOW = {
    'UBMS': GROUPS['BIO'] + ['SHF-DDS', 'MAN-MBDD'] + GROUPS['BIOINFO'],
    'UPHS': GROUPS['BIO'] + GROUPS['PHARM'],
    'UMTS': ['SHF-MSE', 'SOT-ORDS', 'SHF-ESD', 'MAN-ENVMM'],
    'UENV': GROUPS['ENV'],
    'UBIP': GROUPS['BIO'] + ['SHF-DDS', 'MAN-MBDD'],
    'UCHM': GROUPS['CHEM'] + ['SHF-DDS', 'SHF-MSE', 'SHF-ESD'],
    'UAST': GROUPS['STAT'] + GROUPS['BIOINFO'] + ['MAN-MBDD'],
    'UPSY': GROUPS['PSY'],
    'UBIF': GROUPS['BIO'] + GROUPS['BIOINFO'] + ['MAN-MBDD'],
    'UBIO': GROUPS['BIO'] + GROUPS['BIOINFO'],
    'UAPH': GROUPS['PHYS'] + ['SHF-MSE'],
    'UAMA': GROUPS['MATH'] + GROUPS['STAT'] + GROUPS['BIOINFO'] + ['MAN-MBDD'],
    'UASC': GROUPS['STAT'],
    'UFMA': GROUPS['STAT'] + ['MAN-MBDD'],
}
all_ids = [t['id'] for t in T]
for t in T:
    t['exclude'] = [m[0] for m in MAJORS if t['id'] not in ALLOW[m[0]]]

# ---- 评分 ----
def evaluate(profile, t):
    req, w = t['req'], t['weights']
    total = sum(w.values())
    score = 0.0
    severe = 0
    gaps = []
    for c, wt in w.items():
        p = profile.get(c, 0)
        need = req[c]
        score += wt * min(p / need, 1.0)
        if (p < need) and wt >= 15 and (p <= need - 1):
            severe += 1
        gaps.append((c, p, need, wt))
    s = round(score / total * 100, 1)
    if s >= 85 and severe == 0: lv = 'A'
    elif s >= 70 and severe <= 1: lv = 'B'
    elif s >= 55: lv = 'C'
    else: lv = 'D'
    return s, lv, severe

targets_out = []
for t in T:
    tt = dict(t)
    tt['req'] = t['req']; tt['weights'] = t['weights']
    targets_out.append(tt)

majors_out = []
for code, cn, school, campus, degree, profile, note, summary in MAJORS:
    ms = []
    for t in T:
        if code in t['exclude']:
            ms.append({'id': t['id'], 'score': None, 'level': 'X', 'severe': 0})
            continue
        s, lv, sev = evaluate(profile, t)
        ms.append({'id': t['id'], 'score': s, 'level': lv, 'severe': sev})
    dist = {'A': 0, 'B': 0, 'C': 0, 'D': 0, 'X': 0}
    for m in ms: dist[m['level']] += 1
    majors_out.append({'code': code, 'cn': cn, 'school': school, 'campus': campus, 'degree': degree,
                       'profile': profile, 'note': note, 'summary': summary, 'matches': ms, 'dist': dist})

out = {
    'updated': UPDATED,
    'scope': '首批覆盖英国 6 所大学（谢菲尔德、曼彻斯特、南安普顿、伦敦国王学院、利兹、华威）共 %d 个理科硕士项目，面向生命与自然科学学院（AoLNS）10 个专业与数学与物理学院（SMP）4 个专业。' % len(T),
    'method': '匹配度 = Σ(权重 × min(本科等级 / 要求等级, 1)) / Σ权重 × 100；A ≥85 且无重大缺口，B ≥70 且重大缺口 ≤1，C ≥55，其余 D。等级 0-2 仅表示本科课程覆盖，不代表录取概率。',
    'categories': CATS,
    'cat_order': CAT_ORDER,
    'majors': majors_out,
    'targets': targets_out,
}
with open(os.path.join(ROOT, 'data', 'smasters.json'), 'w', encoding='utf-8') as f:
    json.dump(out, f, ensure_ascii=False, indent=1)
with open(os.path.join(ROOT, 'data', 'smasters.js'), 'w', encoding='utf-8') as f:
    f.write('window.SMASTERS_DATA = ' + json.dumps(out, ensure_ascii=False) + ';')

print('targets', len(T), 'majors', len(MAJORS), 'unis', len(set(t['uni'] for t in T)))
for m in majors_out:
    print(m['code'], m['dist'])