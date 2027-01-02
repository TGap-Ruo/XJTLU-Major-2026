# -*- coding: utf-8 -*-
# 理科硕士匹配（生命与自然科学学院 AoLNS + 数学与物理学院 SMP）——构建 data/smasters.json / smasters.js
import json, os

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
UPDATED = '2027-01-02'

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
    'chem_ai':       ({'C': 2, 'M': 1, 'D': 1, 'R': 1}, {'C': 50, 'M': 15, 'D': 20, 'R': 15}),
    'pharm_sci':     ({'B': 2, 'C': 2, 'R': 1}, {'B': 40, 'C': 40, 'R': 20}),
    'materials':     ({'C': 1, 'M': 1, 'P': 1, 'R': 1}, {'C': 30, 'M': 20, 'P': 30, 'R': 20}),
    'env_data':      ({'E': 1, 'S': 1, 'D': 1}, {'E': 40, 'S': 35, 'D': 25}),
    'env_mon':       ({'E': 2, 'R': 1}, {'E': 75, 'R': 25}),
    'env_policy':    ({'E': 1, 'R': 1}, {'E': 50, 'R': 50}),
    'stats':         ({'M': 2, 'S': 2}, {'M': 50, 'S': 50}),
    'or_ds':         ({'M': 2, 'S': 1, 'D': 1}, {'M': 45, 'S': 30, 'D': 25}),
    'data_sci':      ({'M': 1, 'S': 2, 'D': 2}, {'M': 25, 'S': 40, 'D': 35}),
    'psych_res':     ({'B': 1, 'S': 2, 'R': 2}, {'B': 35, 'S': 35, 'R': 30}),
    'psych_conv':    ({'B': 1, 'R': 1}, {'B': 50, 'R': 50}),
    # 心理学（UPSY）扩充方向：临床/心理健康、认知神经、组织社会、行为科学、人机交互、认知科学
    'psych_clinical':({'B': 2, 'S': 1, 'R': 2}, {'B': 40, 'S': 20, 'R': 40}),
    'psych_cogneuro':({'B': 2, 'S': 1, 'R': 2}, {'B': 46, 'S': 18, 'R': 36}),
    'psych_org':     ({'B': 1, 'S': 1, 'D': 1, 'R': 2}, {'B': 35, 'S': 20, 'D': 20, 'R': 25}),
    'psych_behav':   ({'S': 2, 'M': 1, 'D': 1, 'R': 1}, {'S': 40, 'M': 20, 'D': 20, 'R': 20}),
    'psych_hci':     ({'D': 2, 'S': 1, 'B': 1, 'R': 1}, {'D': 50, 'S': 20, 'B': 15, 'R': 15}),
    # 英国 HCI 设计/人因向：官网不要求编程先修、明确接受心理学；D 仍按 2 档（交互技术/设计课程）低权重计入
    'psych_hci_design': ({'D': 2, 'S': 1, 'B': 1, 'R': 1}, {'D': 30, 'S': 25, 'B': 20, 'R': 25}),
    # 爱丁堡 Design Informatics：须编程能力证明 + 数学
    'psych_di':      ({'D': 2, 'M': 1, 'S': 1, 'R': 1}, {'D': 40, 'M': 15, 'S': 20, 'R': 25}),
    'psych_prof':    ({'B': 2, 'S': 2, 'R': 2}, {'B': 36, 'S': 32, 'R': 32}),
    'cogsci':        ({'D': 2, 'M': 2, 'S': 1}, {'D': 40, 'M': 36, 'S': 24}),
    'physics':       ({'P': 2, 'M': 2}, {'P': 60, 'M': 40}),
    'math':          ({'M': 2}, {'M': 100}),
    'actuarial':     ({'M': 2, 'S': 2}, {'M': 55, 'S': 45}),
    'biotech_biz':   ({'B': 2, 'R': 1}, {'B': 65, 'R': 35}),
    # 脑科学 / 神经科学方向（2027-01-01 新增，面向 UPSY）
    'neuro_bio':       ({'B': 2, 'S': 1, 'R': 2}, {'B': 48, 'S': 16, 'R': 36}),   # 神经科学/临床神经，要求神经生物学深度
    'neuro_bio_chem':  ({'B': 2, 'C': 1, 'S': 1, 'R': 2}, {'B': 42, 'C': 14, 'S': 14, 'R': 30}),  # 另需化学/生化先修（如 JHU）
    'neuro_open':      ({'B': 1, 'S': 1, 'R': 1}, {'B': 34, 'S': 30, 'R': 36}),   # 官网不限本科背景、不设神经科学先修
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
     '2026-27 培养方案：Stage 2 大脑与认知、发展心理、社会心理与个体差异、生物心理学 + 研究方法与统计 I/II + 面向科学的人工智能导论；Stage 3 认知与认知神经科学、心理生物学与动机、临床与司法心理、毕生发展与健康 + 研究方法与统计 III/IV；Stage 4 毕业论文（10 学分）+ 科学研究中的批判性思维与应用技能，选修含食欲调控与肥胖（神经科学视角）、疼痛心理生物学、精神病性障碍心理学、老年心理、网络心理学与人机交互。统计与方法学连续四学期（S=2, R=2），神经科学停留在心理/行为层面（B=1）；无细胞/分子神经科学、神经解剖、药理，无化学与湿实验课程（C=0）。',
     '心理学全分支 + 四学期研究方法与统计；神经科学偏认知/生物心理层面，缺细胞分子神经与化学。'),
    ('UBIF', '生物信息学', AOLNS, '苏州', 'BSc',
     {'B': 2, 'C': 1, 'P': 0, 'M': 1, 'S': 2, 'D': 2, 'E': 0, 'R': 2},
     '生物基础很厚（生化、细胞分子、遗传、微生物、基因组、蛋白结构、分子遗传、细胞信号与癌症、免疫、组学分析、计算生物学、系统生物学、基因编辑、生物制品、生物分析、蛋白质组、药物设计、癌症生物学、流行病学、结构生物学、基因治疗、微生物组、代谢通量、转录组、智能工业、生物信息工具、基因组学、生物影像）+ 编程、数据库（D=2）。数学为 1（M=1），统计偏组学分析（S=2）。生物信息、计算生物学、基因组学方向最对口。',
     '生物信息学主线：生物+组学实验 + 编程/数据库/组学分析，计算与生物双强。'),
    ('UBIO', '生物科学', AOLNS, '苏州', 'BSc',
     {'B': 2, 'C': 1, 'P': 0, 'M': 1, 'S': 1, 'D': 1, 'E': 1, 'R': 2},
     '生物学通才：细胞分子、生化、遗传、实验设计、人体解剖、微生物、发育、生态、组学、免疫、基因组、蛋白、分子遗传、药理、动物生理、微生物组、生物信息、计算生物、生态演化、系统生物、生物多样性、生物地球、生物技术、生物制剂、生物伦理；研究项目 + FYP。适合生物科学、分子生物、生物技术、生态方向，纯化学/化学工程方向不适配。',
     '生物科学通才：分子-细胞-遗传-生态全覆盖（无独立神经生物学模块），计算与统计为工具级。'),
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
def add(tid, uni, uni_cn, name, name_cn, field, tpl, background, prereq, gpa_lang, note, url, gre='理科项目不设 GMAT/GRE 类笔试，按官网成绩与语言要求审核', exclude=None, country='英国'):
    r, w = TPL[tpl]
    T.append(dict(id=tid, uni=uni, uni_cn=uni_cn, country=country, name=name, name_cn=name_cn, field=field, tpl=tpl,
                  background=background, prereq=prereq, gpa_lang=gpa_lang, gre=gre, gre_status='not_required', note=note,
                  url=url, req=r, weights=w, exclude=exclude or [], checked=UPDATED))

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
    '官网认可学科不含药学/应用化学等；UBMS、UBIO、UBIF、UBIP 均有遗传学 + 生化/细胞/分子组合；UPHS、UCHM 无遗传学课程，判 X',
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

# ================= G5 · 牛津 / 剑桥 / 帝国理工 / LSE / UCL（英国） =================
OXF, OXF_CN = 'University of Oxford', '牛津大学'
CAM, CAM_CN = 'University of Cambridge', '剑桥大学'
IMP, IMP_CN = 'Imperial College London', '帝国理工学院'
LSE, LSE_CN = 'London School of Economics and Political Science', '伦敦政治经济学院'
UCL, UCL_CN = 'University College London', '伦敦大学学院'
NUS, NUS_CN = 'National University of Singapore', '新加坡国立大学'
NTU, NTU_CN = 'Nanyang Technological University', '南洋理工大学'
HKU, HKU_CN = 'The University of Hong Kong', '香港大学'
HKUST, HKUST_CN = 'The Hong Kong University of Science and Technology', '香港科技大学'
CUHK, CUHK_CN = 'The Chinese University of Hong Kong', '香港中文大学'
STAN, STAN_CN = 'Stanford University', '斯坦福大学'
BERK, BERK_CN = 'University of California, Berkeley', '加州大学伯克利分校'
DUKE, DUKE_CN = 'Duke University', '杜克大学'
JHU, JHU_CN = 'Johns Hopkins University', '约翰斯·霍普金斯大学'
UW, UW_CN = 'University of Washington', '华盛顿大学（西雅图）'
EMORY, EMORY_CN = 'Emory University', '埃默里大学'
GTN, GTN_CN = 'Georgetown University', '乔治城大学'
UIUC, UIUC_CN = 'University of Illinois Urbana-Champaign', '伊利诺伊大学厄巴纳-香槟分校'
UCSD, UCSD_CN = 'University of California, San Diego', '加州大学圣地亚哥分校'
UCLA, UCLA_CN = 'University of California, Los Angeles', '加州大学洛杉矶分校'

add('OXF-STAT', OXF, OXF_CN, 'MSc Statistical Science', '统计科学', '统计', 'stats',
    '一等荣誉（First-class）或同等学历，学位须包含高阶数学与统计内容',
    '高阶数学 + 统计（微积分、线代、概率、统计推断等）',
    '一等荣誉或同等；IELTS 7.5（各项 7.0）',
    '牛津大学统计系硕士；要求一等学位 + 高阶数学统计背景，是理科页门槛最高的统计项目之一；官网注明不要求 GRE',
    'https://www.ox.ac.uk/admissions/graduate/courses/msc-statistical-science',
    gre='不要求 GRE/GMAT（官网明确）；按一等学位与语言成绩审核')
add('OXF-MATH', OXF, OXF_CN, 'MSc Mathematical Sciences', '数学科学', '数学', 'math',
    '一等荣誉数学、统计、数据科学、机器学习或相关学科',
    '数学主修（分析/代数/概率等）',
    '一等荣誉或同等；IELTS 7.5',
    '牛津大学数学系硕士；数学主修最对口（UAMA）；一等学位 + IELTS 7.5 是硬门槛',
    'https://www.ox.ac.uk/admissions/graduate/courses/msc-mathematical-sciences',
    gre='不要求 GRE/GMAT；按一等学位与语言成绩审核')
add('CAM-CHEM', CAM, CAM_CN, 'MPhil in Chemistry', '化学（研究型）', '化学', 'chemistry',
    '化学或相关化学学位，Good II.i 荣誉；化学系另要求 4 年制本科硕士或本科+硕士（部分研究经历强的 4 年制可个案）',
    '化学主修',
    'Good II.i（约 65%+）；IELTS 7.0（听/写/说 7.0，读 6.5）；TOEFL 100（各项 25）',
    '剑桥化学系 MPhil 以科研为主（12 个月 + 15,000 字论文）；化学系页面注明通常需 4 年制本科学位或本科+硕士，且需提前联系导师；门槛高于大学统一要求',
    'https://www.postgraduate.study.cam.ac.uk/courses/directory/pcchmpmch/requirements')
add('IMP-DCHEM', IMP, IMP_CN, 'MSc Digital Chemistry with AI and Automation', '数字化学（AI 与自动化）', '化学 / 计算', 'chem_ai',
    '2:1 化学、生物化学、化学工程；数据科学/计算背景个案考虑',
    '化学主修 + 编程/数据基础（可入学后补）',
    '2:1；英语 Higher requirement（IELTS 7.0，各项 6.5）',
    '帝国理工化学 + AI/自动化的交叉项目；UCHM（计算化学、化工原理、编程基础）最对口，UPHS 化学背景亦可尝试；英语为 Imperial Higher 档',
    'https://www.imperial.ac.uk/study/courses/postgraduate-taught/digital-chemistry/')
add('IMP-MULTI', IMP, IMP_CN, 'MSc Applied Multiomics in Biomedicine', '生物医学应用多组学', '生物医学 / 组学', 'bio_biotech',
    '2:1 化学、生物化学、生理学、相关生物医学学科',
    '生物化学 + 分子/细胞生物学 + 组学（转录组/蛋白组/代谢组）',
    '2:1；英语 Higher requirement（IELTS 7.0，各项 6.5）',
    '多组学（基因组/转录组/蛋白组/代谢组）应用方向；UBMS、UBIF（组学分析）、UBIO 对口；英语为 Higher 档',
    'https://www.imperial.ac.uk/study/courses/postgraduate-taught/applied-multiomics-biomedicine/')
add('IMP-BIOINF', IMP, IMP_CN, 'MRes Bioinformatics and Theoretical Systems Biology', '生物信息学与理论系统生物学（研究型）', '生物信息', 'bioinfo',
    '2:1 生物/生物医学/生物工程、临床或物理科学、计算或数学学科；偏好计算或数学生物学与编程经历',
    '生物/计算/数学任一背景 + 编程经历（偏好）',
    '2:1；英语 Higher requirement（IELTS 7.0，各项 6.5）',
    '帝国理工 MRes 研究型（1 年，多个研究项目）；UBIF 最对口，UAST（统计+机器学习+生物统计）可申；数学/计算背景同样欢迎',
    'https://www.imperial.ac.uk/study/courses/postgraduate-taught/bioinformatics/')
add('LSE-DS', LSE, LSE_CN, 'MSc Data Science', '数据科学', '数据科学', 'data_sci',
    '2:1 相关学科且包含大量数学内容',
    '数学（微积分/线代）+ 统计 + 编程',
    '2:1；Standard English（IELTS 7.0，各项 6.5）',
    'LSE 统计系数据科学硕士；官网写明需大量数学；UAST、UFMA、UAMA、UBIF（计算侧）对口',
    'https://www.lse.ac.uk/study-at-lse/graduate/msc-data-science')
add('LSE-FS', LSE, LSE_CN, 'MSc Financial Statistics', '金融统计', '统计 / 金融', 'stats',
    '2:1 相关学科且包含大量统计与数学内容',
    '统计 + 数学（概率、数理统计、回归等）',
    '2:1；Standard English（IELTS 7.0，各项 6.5）',
    'LSE 统计系金融统计；UASC（精算）、UFMA（金融数学）、UAST 对口',
    'https://www.lse.ac.uk/study-at-lse/graduate/msc-financial-statistics')
add('LSE-STAT', LSE, LSE_CN, 'MSc Statistics', '统计学', '统计', 'stats',
    '2:1 统计与数学内容充足的学科',
    '统计 + 数学',
    '2:1；Standard English（IELTS 7.0，各项 6.5）',
    'LSE 统计系；与谢菲尔德/南安普顿统计相比语言门槛更高（Standard = IELTS 7.0）',
    'https://www.lse.ac.uk/study-at-lse/graduate/msc-statistics')
add('UCL-OCDD', UCL, UCL_CN, 'Organic Chemistry: Drug Discovery MSc', '有机化学：药物发现', '药物化学', 'drug_disc',
    '2 等科学或工程学位（second-class Bachelor in a science or engineering discipline）',
    '有机化学 + 药物化学/合成/分析',
    '2 等科学/工程学位；英语 Level 1（IELTS 6.5，各项 6.0）',
    'UCL 药学院与化学系交叉；UCHM（有机 I–III + 药物化学）、UPHS（有机 + 药物化学）最对口；科学/工程背景均可申',
    'https://www.ucl.ac.uk/study/prospective-students/graduate/courses/organic-chemistry-drug-discovery-msc')
add('UCL-DDD', UCL, UCL_CN, 'Drug Discovery and Development MSc', '药物发现与开发', '药学 / 药物发现', 'drug_disc',
    '2 等药学、药物科学、药理、生理、物理科学、生化、生物技术、化学、化工、遗传、材料科学或医学学位',
    '药学/化学/生物医学相关模块',
    '2 等；英语 Level 2（IELTS 7.0，各项 6.5）',
    'UCL 药学院；接受专业名单广（化学、化工、生物技术、材料等）；UPHS、UBIP、UBMS、UCHM 均可申',
    'https://www.ucl.ac.uk/prospective-students/graduate/taught-degrees/drug-discovery-and-development-msc')
add('UCL-PHARM', UCL, UCL_CN, 'Pharmaceutics MSc', '药剂学', '药学 / 药剂', 'pharm_sci',
    '2 等药学、药物科学、物理科学、化学、化工、材料科学、生物技术、药剂或生命/物理科学相关',
    '药剂学/物理化学/药物分析基础',
    '2 等；英语 Level 2（IELTS 7.0，各项 6.5）',
    'UCL 药学院药剂学；UPHS（药剂学、药剂物理化学、药动学）最对口；UBIP（制药工艺）、UCHM（物理化学、分析）可申',
    'https://www.ucl.ac.uk/prospective-students/graduate/taught-degrees/pharmaceutics-msc')
add('UCL-DDPM', UCL, UCL_CN, 'Drug Discovery and Pharma Management MSc', '药物发现与制药管理', '药学 / 药物管理', 'drug_disc',
    '2 等药学、药物科学、药理、生理、物理科学、生化、生物技术、化学、化工、遗传、材料科学或医学学位',
    '药物发现 + 产业/管理兴趣',
    '2 等；英语 Level 2（IELTS 7.0，各项 6.5）',
    'UCL 药学院与产业专家联合授课，科学+商业双线；适合希望往药企项目管理/注册方向发展的药学、化学、生物制药背景',
    'https://www.ucl.ac.uk/study/prospective-students/graduate/courses/drug-discovery-and-pharma-management-msc')

# ================= 新加坡 · NUS / NTU =================
add('NUS-STAT', NUS, NUS_CN, 'MSc in Statistics', '统计学', '统计', 'stats',
    '荣誉学士或 4 年制学士：数学、工程、统计、生物统计、量化金融、计算机、物理、经济等；3 年制或其他专业个案考虑',
    '数学 + 统计基础',
    '荣誉/4 年制学士；IELTS 6.0 / TOEFL 85',
    'NUS 统计与数据科学系；接受工程/物理/经济等定量背景；语言门槛相对低（IELTS 6.0）',
    'https://www.stat.nus.edu.sg/education/graduate/msc-in-statistics/prospective-students/',
    country='新加坡')
add('NUS-CHEM', NUS, NUS_CN, 'MSc in Chemistry', '化学', '化学', 'chemistry',
    '化学或相关学科，至少二等荣誉（2nd Class Honours）或同等',
    '化学主修',
    '至少二等荣誉；IELTS 6.0 / TOEFL 85',
    'NUS 化学系；入学要求来自 NUS Bulletin 课程结构页 Admission Requirements；UCHM 对口，UPHS 化学半主修可尝试',
    'https://www.nus.edu.sg/nusbulletin/ay202223/programmes/faculty-of-science/graduate-education/coursework-programmes/curriculum-structure/',
    country='新加坡')
add('NUS-PHYS', NUS, NUS_CN, 'MSc in Physics', '物理学', '物理', 'physics',
    'Track 1（40 units）：4 年制物理/应用物理学士；Track 2（80 units）：3 年制物理/应用物理，或 4 年制半导体、电子、光子、材料等相关',
    '物理核心（量子、电磁、热力学、光学等）',
    '4 年物理学位（Track 1）；IELTS 6.0 / TOEFL 85',
    'NUS 物理系两个 track：4 年物理学位读 Track 1（40 units），其他相关 4 年制读 Track 2（80 units）；UAPH 对口，UAMA 需个案',
    'https://www.nus.edu.sg/nusbulletin/ay202425/programmes/faculty-of-science/graduate-education/coursework-programmes/curriculum-structure/',
    country='新加坡')
add('NTU-ENVENG', NTU, NTU_CN, 'MSc in Sustainability and Environmental Engineering', '可持续性与环境工程', '环境工程', 'env_mon',
    '工程或相关学科良好学士学位（good Bachelor degree in Engineering or equivalent in a related discipline）',
    '环境/工程相关背景',
    '良好学士；IELTS 6.0 / TOEFL 85；不要求 GRE/GMAT',
    'NTU 土木与环境工程学院；官网明确 GRE/GMAT not required；UENV（环境科学）需个案确认，环境工程背景更稳',
    'https://www.ntu.edu.sg/education/graduate-programme/master-of-science-in-sustainability-and-environmental-engineering',
    country='新加坡')

# ================= 中国香港 · HKU / HKUST / CUHK =================
HKU_PDF = 'https://admissions.hku.hk/tpg/sites/default/files/R42_REGULATIONSYLLABUS_0.pdf'
add('HKU-FSTX', HKU, HKU_CN, 'MSc in the field of Food Safety and Toxicology', '食品安全与毒理学', '生物医学 / 食品毒理', 'bio_biotech',
    '科学学士；优先生理、生化、生物技术、食品科学、化学、生物科学、临床检验、环境科学、药理等',
    '生理/生化/化学/分子生物基础',
    '科学学士；HKU 一般英语要求（TOEFL 80 / IELTS 6.0，各项 5.5）',
    '港大生物科学学院；偏食品毒理/公共卫生监管；UBMS、UBIO、UPHS、UCHM、UENV 覆盖面广',
    'https://www.scifac.hku.hk/prospective/tpg/FSTX', country='中国香港')
add('HKU-PHYS', HKU, HKU_CN, 'MSc in the field of Physics', '物理学', '物理', 'physics',
    '相关理科（物理、天文、地球科学、数学）或工程学士；需大学电磁学、量子力学、热力学、线代、多变量微积分、统计、编程基础',
    '物理核心 + 数学 + 编程',
    '荣誉学士；一般英语要求 IELTS 6.0（各项 5.5）',
    '港大理学院物理硕士；官方规程列出先修知识要求（电磁/量子/热力学/线代/微积分/统计/编程）；UAPH 完全对口',
    HKU_PDF, country='中国香港')
add('HKU-CTHM', HKU, HKU_CN, 'MSc in the field of Chemical Technologies for Health and Materials', '健康与材料化学技术', '化学 / 材料', 'chemistry',
    '优先相关理科（化学、生化、生物技术、健康科学、材料科学、医学或食品分析）或工程（化工、环境工程、材料、机械）学士',
    '化学/材料基础',
    '荣誉学士；一般英语要求 IELTS 6.0（各项 5.5）',
    '港大理学院化学方向（健康与材料化学技术）；UCHM、UMTS、UPHS、UBIP 可申',
    HKU_PDF, country='中国香港')
add('HKU-SPACE', HKU, HKU_CN, 'MSc in the field of Space Science and Data Intelligence', '太空科学与数据智能', '物理 / 数据', 'physics',
    '相关理科或工程学士；需基础大学物理、数学、统计与编程知识',
    '物理 + 数学 + 统计 + 编程基础',
    '荣誉学士；一般英语要求 IELTS 6.0（各项 5.5）',
    '港大太空科学与数据智能硕士；UAPH（物理+数学+编程）对口，UAST（统计+编程）可作数据侧申请',
    HKU_PDF, country='中国香港')
add('HKUST-ACHEM', HKUST, HKUST_CN, 'MSc in Analytical Chemistry', '分析化学', '化学', 'chemistry',
    '化学或相关学科，二等荣誉或同等，需具备一定化学基础知识',
    '化学（分析化学、仪器分析）',
    '二等荣誉；IELTS 6.5（各项 5.5）/ TOEFL 80',
    '港科大理学院分析化学硕士，实验课程比重高；UCHM 最对口，UPHS 化学背景可尝试',
    'https://science.hkust.edu.hk/academic_programs/postgrad_prog/tpg_admissions', country='中国香港')
add('HKUST-EVEM', HKUST, HKUST_CN, 'MSc in Environmental Engineering and Management', '环境工程与管理', '环境工程', 'env_mon',
    '土木/化学/机械工程或相关工程领域学士，二等荣誉或以上',
    '环境工程/化工/土木基础',
    '二等荣誉；IELTS 6.5（各项 5.5）',
    '港科大工学院环境工程与管理；UCHM（化工原理+环境化学）、UENV（环境科学，个案）、UMTS 可作环境工程方向',
    'https://seng.hkust.edu.hk/academics/taught-postgraduate/msc-evem', country='中国香港')
CUHK_GS = 'https://www.gs.cuhk.edu.hk/admissions/programme/science'
add('CUHK-BBS', CUHK, CUHK_CN, 'MSc in Biochemical and Biomedical Sciences', '生化与生物医学科学', '生物医学', 'bio_research',
    '理学、医学科学或工程学士',
    '生化/生物医学基础',
    '二等荣誉或 B 均分；TOEFL 79 / IELTS 6.5',
    '港中文生化与生物医学科学硕士；UBMS、UBIO、UBIF、UBIP 对口',
    CUHK_GS, country='中国香港')
add('CUHK-NFST', CUHK, CUHK_CN, 'MSc in Nutrition, Food Science and Technology', '营养、食品科学与技术', '食品 / 营养', 'bio_biotech',
    '理学、医学科学或工程学士（营养/食品相关优先）',
    '生物/生化/食品科学',
    '二等荣誉或 B 均分；TOEFL 79 / IELTS 6.5',
    '港中文营养、食品科学与技术硕士；UBMS（生理/生化）、UBIO、UBIP 可申',
    CUHK_GS, country='中国香港')
add('CUHK-BEMS', CUHK, CUHK_CN, 'MSc in Biodiversity, Environmental Management, Sustainability and Technology', '生物多样性、环境管理、可持续与技术', '环境管理', 'env_policy',
    '理学、医学科学或工程学士',
    '生态/环境基础',
    '二等荣誉或 B 均分；TOEFL 79 / IELTS 6.5',
    '港中文生物多样性、环境管理、可持续与技术硕士；UENV 最对口',
    CUHK_GS, country='中国香港')

# ================= 美国 · 统计 / 生统 / 生物 / 材料 =================
add('STAN-STAT', STAN, STAN_CN, 'MS in Statistics', '统计学', '统计', 'stats',
    '不设专业名单；需多变量微积分、线性代数（MATH 51 级）、编程（CS 106A 级）、中级统计（STATS 191 级）、初等概率（STATS 117 级）',
    '微积分+线代+概率+统计+编程',
    '无最低 GPA；TOEFL 必需',
    '斯坦福统计系 MS；官网 FAQ 写明 General GRE required、无最低 GPA/GRE；竞争极强，按官网预备课程逐门对照',
    'https://statistics.stanford.edu/msadmissions/ms-admissions-faq',
    gre='要求 GRE General（官网：除已持有博士者外所有申请人）；不设最低 GRE 分数', country='美国')
add('BERK-MA', BERK, BERK_CN, 'MA in Statistics', '统计学', '统计', 'stats',
    '不设专业名单；典型录取学生具备多变量微积分、线代、概率论、理论与应用统计、R 或 Python',
    '微积分+线代+概率+统计+编程',
    '按 UC Berkeley 研究生院要求；TOEFL 90 / IELTS 7.0',
    'UC Berkeley 统计系 MA（1 年）；官网 prep coursework 写明微积分/线代/概率/统计/编程；GRE 政策以当年申请页为准',
    'https://statistics.berkeley.edu/academics/masters/applying',
    gre='GRE 政策以 UC Berkeley 统计系当年申请页为准（近年不强制）', country='美国')
add('DUKE-MSS', DUKE, DUKE_CN, 'MS in Statistical Science', '统计科学', '统计', 'stats',
    '不设专业名单；先修：微积分概率论、数理统计、回归分析、矩阵代数，编程课程 highly desirable',
    '概率+数理统计+回归+矩阵代数+编程',
    '按 Duke 研究生院；GRE 推荐提交（recommended, not required）',
    '杜克统计科学硕士（MSS）；先修课清单明确；GRE 推荐但不强制，GMAT 不可替代',
    'https://stat.duke.edu/ms/frequently-asked-questions',
    gre='GRE 推荐但不强制；GMAT 不接受（官网 FAQ 明确）', country='美国')
add('JHU-SCM', JHU, JHU_CN, 'ScM in Biostatistics', '生物统计学（理学硕士）', '生物统计', 'stats',
    '需先修微积分与线性代数；国际成绩单需 WES/ECE 认证',
    '微积分 + 线性代数',
    '按 JHU 研究生院；TOEFL 100 / IELTS 7.0（JHU 统一要求）',
    'JHU 公共卫生学院生物统计 ScM（2 年，含论文）；GRE 不要求也不审阅（not required and not reviewed）',
    'https://publichealth.jhu.edu/academics/scm-dept-of-biostatistics',
    gre='不要求 GRE/GMAT（官网：not required, not reviewed）', country='美国')
add('UW-BIOSTAT', UW, UW_CN, 'MS in Biostatistics', '生物统计学', '生物统计', 'stats',
    '学士学位；先修约 30 季度学分数学统计：3 学期微积分（含多变量）、线性代数、概率论（微积分基础）',
    '三学期微积分+线代+概率',
    'GPA 3.0 最低，竞争性 3.5+；TOEFL 100',
    'UW 生物统计 MS；数学先修要求理学院式；官网写明竞争性申请者 GPA ≥3.5、数学统计课程多为 A',
    'https://www.biostat.washington.edu/apply/requirements', country='美国')
add('EMORY-MSPH', EMORY, EMORY_CN, 'MSPH in Biostatistics', '生物统计学（公共卫生科学硕士）', '生物统计', 'stats',
    '需多变量微积分 B+ 以上、一学期线性代数 B+ 以上；本科 GPA 3.0+',
    '多变量微积分 + 线性代数（B+）',
    'GPA 3.0+；数学课程 B+；GRE 不要求',
    'Emory Rollins 公共卫生学院 MSPH 生物统计；官网明确 GRE not required',
    'https://sph.emory.edu/degrees-programs/msph/biostatistics',
    gre='不要求 GRE（官网：not required and will not be considered）', country='美国')
add('JHU-BIOTECH', JHU, JHU_CN, 'MS in Biotechnology', '生物技术', '生物技术', 'bio_biotech',
    '自然科学或工程本科，GPA 3.0；先修：一学期生化 + 细胞生物/发育/表观遗传/遗传/微生物/分子生物/分子生理中至少两门',
    '生物化学 + 两门细胞/分子/遗传/微生物',
    'GPA 3.0（4.0 制）；TOEFL 100',
    'JHU Advanced Academic Programs 生物技术 MS（10 门课，40 学分，线上/线下混合）；UBIP、UBMS、UBIO、UBIF 对口',
    'https://advanced.jhu.edu/academics/graduate/ms-biotechnology/', country='美国')
add('GTN-BIOCH', GTN, GTN_CN, 'MS in Biochemistry and Molecular Biology', '生物化学与分子生物学', '生物化学', 'bio_research',
    '4 年制生物、化学或相关科学学士，GPA 3.0+',
    '生化 + 分子生物学背景',
    'GPA 3.0+；TOEFL/IELTS 按 Georgetown 研究生院要求',
    '乔治城大学生化与分子生物学硕士（约 40 人/年，滚动录取）；UBMS、UBIO、UBIF 对口',
    'https://msbiochemistry.georgetown.edu/how-to-apply/', country='美国')
add('STAN-MSE', STAN, STAN_CN, 'MS in Materials Science and Engineering', '材料科学与工程', '材料', 'materials',
    '不设专业名单，整体评审（holistic）；需材料/工程/物理/化学相关背景',
    '材料科学/工程基础 + 数学物理',
    '无最低 GPA；TOEFL 必需',
    '斯坦福 MSE 硕士为 terminal MS；官网 FAQ 明确 GRE 不接受、无最低 GPA、只看整体背景',
    'https://mse.stanford.edu/academics-admissions/graduate-programs/applying/masters-admissions',
    gre='GRE 不接受（官网：will NOT accept GRE scores）', country='美国')
add('UIUC-MSE', UIUC, UIUC_CN, 'MS in Materials Science and Engineering', '材料科学与工程', '材料', 'materials',
    '材料或相关工程/科学背景；研究生院最低 GPA 3.0（录取均分约 3.65）',
    '材料/物理/化学/工程基础',
    'GPA 3.0 最低（录取均分 3.65）；TOEFL 103 / IELTS 7.5（系要求）',
    'UIUC 材料系；GRE optional（waived）；语言门槛高（TOEFL 103 / IELTS 7.5）',
    'https://matse.illinois.edu/admissions/graduate/frequently-asked-questions',
    gre='GRE 可选（waived），不提交不影响审核', country='美国')
add('UCSD-MSE', UCSD, UCSD_CN, 'MS in Materials Science and Engineering', '材料科学与工程', '材料', 'materials',
    '材料或相关工程/科学背景',
    '材料/物理/化学/工程基础',
    '按 UCSD 研究生院要求；GRE optional',
    'UCSD 材料科学与工程 MS；GRE optional（not required）',
    'https://matsci.ucsd.edu/admissions',
    gre='GRE 可选（not required）', country='美国')
add('UCLA-MSE', UCLA, UCLA_CN, 'MS in Materials Science and Engineering', '材料科学与工程', '材料', 'materials',
    '材料、冶金或陶瓷学士；化学、物理或其他工程学士如修过材料导论亦可（可能需补修）',
    '材料导论/材料基础',
    'GPA 3.0 最低；GRE 不要求（optional）',
    'UCLA 材料系 MS；官网写明化学/物理/其他工程背景需修过材料导论；GRE optional（PhD 才鼓励提交）',
    'https://www.mse.ucla.edu/graduate-admissions/',
    gre='GRE 不要求（optional）', country='美国')

# ================= 心理学（UPSY）可申硕士项目扩充（2026-12-31 核对）=================
# 覆盖：心理学 / 心理健康·临床精神科学 / 认知神经 · 认知科学 / 组织社会 / 行为科学 / 人机交互
ED, ED_CN = 'The University of Edinburgh', '爱丁堡大学'
NOT, NOT_CN = 'University of Nottingham', '诺丁汉大学'
BIR, BIR_CN = 'University of Birmingham', '伯明翰大学'
GLA, GLA_CN = 'University of Glasgow', '格拉斯哥大学'
BRI, BRI_CN = 'University of Bristol', '布里斯托大学'
CMU, CMU_CN = 'Carnegie Mellon University', '卡内基梅隆大学'
GT, GT_CN = 'Georgia Institute of Technology', '佐治亚理工学院'
NYU, NYU_CN = 'New York University', '纽约大学'

# ---- UCL（英国·G5）----
add('UCL-HCI', UCL, UCL_CN, 'Human-Computer Interaction MSc', '人机交互', '人机交互', 'psych_hci_design',
    '2:1 计算机、心理学或人因工程（ergonomics）本科，或上述相关领域（界面设计、商业 IT、产品设计）；看重相关实践/工作经历与个人陈述',
    '心理学或计算机/人因背景；无硬性编程先修，但需交互设计与研究方法基础',
    '2:1 计算机/心理学/人因工程；英语 Level 4（IELTS 7.5，各项 7.0）',
    'UCL 心理与语言科学部（脑科学学部）UCL Interaction Centre（UCLIC）开设的 1 年制 HCI 硕士，官网明确把 psychology 与 ergonomics 列为接受背景，核心模块为 Interaction Science 与 Interaction Design，无硬性编程先修；真正门槛是 2:1 + 英语 Level 4（IELTS 7.5 且各项 7.0）。UPSY 未系统修读 HCI/交互设计课程，模型按 D=1/2 计判 B(85)',
    'https://www.ucl.ac.uk/prospective-students/graduate/taught-degrees/human-computer-interaction-msc')
# ---- 英国其他 HCI 项目（2026-12-31 核对官网）----
STA, STA_CN = 'University of St Andrews', '圣安德鲁斯大学'
YRK, YRK_CN = 'University of York', '约克大学'
add('STA-HCI', STA, STA_CN, 'Human Computer Interaction (MSc)', '人机交互', '人机交互', 'psych_hci_design',
    '任何学科良好 2:1 荣誉学位（官网：A good 2.1 Honours undergraduate degree），官网写明欢迎不同学术与职业背景的学生',
    '不限本科专业；必修 Programming Principles and Practice 面向零编程基础学生',
    '2:1（good）；计算机学院英语 Profile 5-D：IELTS 7.0（各项 6.0）',
    '圣安德鲁斯计算机学院 SACHI 人机交互研究组 1 年制 HCI 硕士：必修 HCI 原理与方法、以用户为中心的交互设计，可选信息可视化 / 交互软硬件；官网不限本科专业（任何学科 good 2:1），零编程基础可从必修编程课学起——是否匹配取决于交互设计/编程（D）与统计（S）基础：计算背景强在 D 但缺人因研究，心理/社科强在 S/R 但缺 D。',
    'https://www.st-andrews.ac.uk/subjects/computer-science/human-computer-interaction-msc/')
add('NOT-HCI', NOT, NOT_CN, 'Human Computer Interaction MSc', '人机交互', '人机交互', 'psych_hci_design',
    '2:1（或国际同等）计算机科学、工程、自然科学、社会科学或艺术设计本科（心理学属社会科学，可申）；官网写明欢迎不同学术背景、无需编程经验',
    '2:1 相关学科；无编程先修要求（非计算机背景会先修计算机基础模块）',
    '2:1；IELTS 6.5（各项 6.0）',
    '诺丁汉计算机学院与工程学院合办 1 年制 HCI 硕士（Mixed Reality Lab / Human Factors Lab 支撑），官网明确 “Open to students from a variety of academic backgrounds, with no prior programming experience required”；核心模块含 HCI 与工效学高级方法、设计民族志、人类绩效测量，偏人因 / UX 研究——对心理/社科背景较友好，但任何背景都仍需补交互设计与编程（D）。',
    'https://www.nottingham.ac.uk/pgstudy/course/taught/human-computer-interaction-msc')
add('YORK-HCIT', YRK, YRK_CN, 'MSc Human-Centred Interactive Technologies', '人机交互（以人为中心的交互技术）', '人机交互', 'psych_hci_design',
    '2:2 或同等，计算机科学或与人机交互相关的学科（官网举例：design、information technology、psychology），或同等行业经验',
    '2:2 及以上；心理学 / 设计 / IT / 计算机相关背景（或同等行业经验）',
    '2:2 及以上；IELTS 6.5（各项 6.0）',
    '约克大学 1 年制 HCI 硕士，官网把 psychology、design、IT、计算机列为可接受的相关学科，门槛 2:2（英国 HCI 项目中较友好）；方向覆盖交互技术、用户体验与可用性；IELTS 6.5（各项 6.0）——门槛宽松但限定相关背景，非相关专业需在成绩单/经历中体现 HCI 或 IT 训练。',
    'https://www.york.ac.uk/study/postgraduate-taught/courses-2026/msc-human-centred-interactive-technologies/')
add('ED-DI', ED, ED_CN, 'Design Informatics MSc', '设计信息学（交互与数据）', '人机交互', 'psych_di',
    '2:1 计算机科学、信息学、人工智能、物理、工程、心理学、哲学、语言学或神经科学本科；须证明扎实编程能力（C/C++、Java、Python、R、Matlab 课程或 MOOC 证书）；毕业设计成绩需 B 以上',
    '2:1 认可学科 + 编程能力证明（HTML/网页设计不计）',
    '2:1；IELTS 7.0（三项 6.5、一项 6.0）',
    '爱丁堡信息学院与艺术学院合办的设计信息学硕士（HCI/UX 与数据设计交叉）：官网认可学科为计算机、信息学、AI、物理、工程、心理、哲学、语言学、神经科学；硬性要求扎实编程能力证明（C/C++/Java/Python/R/Matlab 课程或 MOOC，HTML 不算）且毕业设计 B 以上；IELTS 7.0（三项 6.5、一项 6.0）——编程（D=2）是决定性门槛，无编程课程或 FYP 偏低者需先补。',
    'https://study.ed.ac.uk/programmes/postgraduate-taught/803-design-informatics')
add('UCL-CMHS', UCL, UCL_CN, 'Clinical Mental Health Sciences MSc', '临床精神健康科学', '心理健康 / 精神科学', 'psych_clinical',
    '2:1 心理学或相关科学/社会科学本科，或医学/护理/作业治疗/社工等专业健康资格',
    '心理学 2:1（或相关健康专业资格）', '2:1 心理学或相关；英语 Level 2',
    'UCL 精神病学部（Division of Psychiatry）临床实践导向硕士，官网明写面向 psychology graduates，整合生物-心理-社会视角；无 ≥6 个月心理健康服务/临床研究经历者须加修 Clinical Mental Health double module（官网明文）',
    'https://www.ucl.ac.uk/study/prospective-students/graduate/courses/clinical-mental-health-sciences-msc')
add('UCL-MHSR', UCL, UCL_CN, 'Mental Health Sciences Research MSc', '精神健康科学研究', '心理健康 / 精神科学', 'psych_clinical',
    '2:1 心理学或相关科学/社会科学本科，另须 ≥6 个月全职心理健康服务或临床精神健康研究经历',
    '心理学 2:1 + ≥6 个月相关经历', '2:1 心理学或相关；英语 Level 2',
    '研究型版本（Research MSc），课程匹配与 CMHS 相同，但官网硬性要求至少 6 个月全职心理健康服务/临床研究经历——应届生需先积累实习或科研经历，可先申 CMHS',
    'https://www.ucl.ac.uk/prospective-students/graduate/taught-degrees/mental-health-sciences-research-msc-2026')
add('UCL-CNS', UCL, UCL_CN, 'Cognitive Neuroscience MSc', '认知神经科学', '认知神经科学', 'psych_cogneuro',
    '2:1 相关学科，官网欢迎 psychology、neuroscience、medicine、linguistics、biomedical science、philosophy、cognitive science 等背景',
    '心理学/神经科学相关 + 统计与实验设计基础', '2:1 相关学科；英语 Level 2',
    'UCL 认知神经科学研究所（ICN）招牌项目；官网写明适合 psychology、neuroscience、linguistics、biomedical science 等背景（生物医学科学、生物科学等生命科学专业同样可申）；核心看统计、实验设计与神经科学基础——统计与研究训练（S/R）强的专业占优，生命科学背景生物深度够但统计/编程相对浅，心理学背景方法学强但神经科学深度 B=1/2，各专业均需在 PS 中补足另一半。',
    'https://www.ucl.ac.uk/prospective-students/graduate/taught-degrees/cognitive-neuroscience-msc/2025')
# ---- KCL（英国）----
add('KCL-MHS', KCL, KCL_CN, 'Mental Health Studies MSc', '精神健康研究', '心理健康 / 精神科学', 'psych_clinical',
    '2:1 相关学科，官网列 Psychology、Neuroscience 或同等专业资格；心理健康领域经验为加分项非必需',
    '心理学/神经科学 2:1', '2:1 相关学科；英语 Band B（IELTS 7.0，各项 6.5）',
    'KCL IoPPN（欧洲最大精神病学研究与教育中心）项目：理论知识 + 可选理论或实证研究路径；官网写经验 desirable 非 essential，对应届生友好',
    'https://www.kcl.ac.uk/study/postgraduate-taught/courses/mental-health-studies-msc')
add('KCL-DPP', KCL, KCL_CN, 'Developmental Psychology & Psychopathology MSc', '发展心理学与精神病理学', '心理学', 'psych_org',
    '2:1（60%）心理学，或行为/生物科学、医学及医学相关专业荣誉学位',
    '心理学 2:1', '2:1（均分 60%）；英语 Band B',
    'KCL IoPPN 发展精神病理方向：官网写面向青少年心理健康领域（学术、教育、公益、媒体、政策）或计划读博者；非 BPS 认证课程（不授予 GBC）；UPSY 的发展/变态心理+研究方法高度对口',
    'https://www.kcl.ac.uk/study/postgraduate-taught/courses/developmental-psychology-psychopathology-msc')
add('KCL-OPP', KCL, KCL_CN, 'Organisational Psychiatry & Psychology MSc', '组织精神病学与心理学', '组织与社会心理', 'psych_org',
    '2:1 相关本科；官网强调申请者本科须修过心理学模块与研究方法（solid foundation in Psychology 必需），工作经验 desirable 非必需',
    '心理学基础 + 研究方法模块', '2:1 相关学科；英语 Band B',
    'KCL IoPPN 的组织精神病学与心理学硕士，是 UPSY 组织心理 + 社会/文化心理 + 方法学组合的直接对口方向；官网写明必须有心理学与研究方法的本科基础——UPSY 恰好满足，其他 13 个理科专业多为 X',
    'https://www.kcl.ac.uk/study/postgraduate-taught/courses/organisational-psychiatry-and-psychology-msc')
add('KCL-CAMH', KCL, KCL_CN, 'Child & Adolescent Mental Health MSc', '儿童与青少年精神健康', '心理健康 / 精神科学', 'psych_clinical',
    '2:1 心理学/医学/护理/社工/教育本科，另须 1 年全职研究生阶段儿童青少年精神健康相关经历',
    '心理学 2:1 + 1 年儿童青少年心理健康经历', '2:1（均分 60%）；英语 Band B',
    '官网硬性要求 1 年儿童青少年心理健康领域全职经历，应届生不满足；有相关志愿服务/实习或工作后再申更现实',
    'https://www.kcl.ac.uk/study/postgraduate-taught/courses/child-and-adolescent-mental-health-msc')
add('KCL-CNEURO', KCL, KCL_CN, 'Clinical Neuroscience MSc', '临床神经科学', '认知神经科学', 'psych_cogneuro',
    '2:1 医学或含神经生物学成分的生物学科（官网按成绩单核查 neurobiology 模块，需在个人陈述中说明）',
    '神经生物学模块 + 2:1', '2:1 相关学科；英语 Band B',
    '偏临床/神经生物学方向：官网要求本科含神经生物学成分；UPSY 的生理心理、神经心理、脑与行为可作部分支撑，但生物/神经深度不足（B=1/2），跨申需补神经科学/生物心理课程——认知神经方向更对口的是 UCL CNS / ED HCN',
    'https://www.kcl.ac.uk/study/postgraduate-taught/courses/clinical-neuroscience-msc')
# ---- 爱丁堡大学（英国）----
add('ED-PR', ED, ED_CN, 'Psychological Research MSc', '心理学研究', '心理学', 'psych_res',
    '2:1 心理学或相关学科；非心理学背景如能证明研究人类行为的能力亦可考虑',
    '心理学 2:1 + 研究方法/统计', '2:1；IELTS 7.0（各项 6.5）',
    '爱大心理系研究型硕士，方法学课程为核心；UPSY 的心理学方法论、心理统计、高级统计与两段研究训练（R=2）高度对口；同系另设 Psychology MScR（研究学位）',
    'https://study.ed.ac.uk/programmes/postgraduate-taught/1035-psychological-research')
add('ED-COGS', ED, ED_CN, 'Cognitive Science MSc', '认知科学', '人机交互 / 认知科学', 'cogsci',
    '2:1 信息学、人工智能、认知科学、计算机、计量经济、电子工程、语言学、数学、神经科学、哲学、物理或心理学；须有编程入门经历 + 60 SCQF/30 ECTS 数学（微积分、线性代数、离散数学、概率统计）',
    '编程入门 + 30 ECTS 数学（微积分/线代/离散/概率统计）', '2:1；IELTS 7.0（各项 6.5）',
    '爱大信息学院认知科学硕士，官网明确接受 psychology 本科，但同时列出硬性先修：入门编程 + 30 ECTS 数学（微积分、线代、离散、概率统计）。UPSY 的数学只有心理统计（M=1）且编程为行为数据分析（D=1），缺口较大，按模型判 C——需补数学/编程再申；竞争激烈',
    'https://study.ed.ac.uk/programmes/postgraduate-taught/108-cognitive-science')
add('ED-HCN', ED, ED_CN, 'Human Cognitive Neuropsychology MSc', '人类认知神经心理学', '认知神经科学', 'psych_cogneuro',
    '英国一等（First class）心理学荣誉学位或同等；非心理学背景须修过认知心理/认知神经/生物心理/临床心理并有扎实方法统计训练；官网注明竞争极激烈',
    '一等心理学学位 + 认知/神经心理基础', '一等荣誉（First）或同等；IELTS 7.0（各项 6.5）',
    '课程与 UPSY（神经心理、认知心理、脑与行为）高度对口，但官网门槛是 first class 且注明 extremely competitive；西浦 2:1 均分需冲 70%+ 才具竞争力',
    'https://study.ed.ac.uk/programmes/postgraduate-taught/1054-human-cognitive-neuropsychology')
# ---- 曼彻斯特大学（英国）----
add('MAN-FPMH', MAN, MAN_CN, 'Forensic Psychology and Mental Health MSc', '司法心理学与精神健康', '心理健康 / 精神科学', 'psych_prof',
    'BSc Psychology 2:1 且须 confer BPS 的 GBC（BPS 认证学位）；心理学研究方法模块与毕业论文均需 2:1；个人陈述须体现对英国司法心理学家角色/应用/动机三点的理解（审核含面试）',
    '心理学 2:1（含 GBC）+ 研究方法与论文 2:1', '2:1 心理学（GBC）；IELTS 7.0（各项 6.5）',
    '曼大司法心理学与心理健康硕士（BPS Stage 1 路径）；官网硬性要求 GBC——西浦心理学学位是否获 BPS 认可需向 BPS 核实（海外学位可先申 BPS graduate membership）；个人陈述须覆盖三点要求，有司法/风险人群相关经历更佳',
    'https://www.manchester.ac.uk/study/postgraduate-certificate-diploma/postgraduate-diploma-courses/09847/msc-forensic-psychology-and-mental-health/')
# ---- LSE（英国·G5）----
add('LSE-OSP', LSE, LSE_CN, 'MSc Organisational and Social Psychology', '组织与社会心理学', '组织与社会心理', 'psych_org',
    '2:1 社会科学学科（官网鼓励心理学和/或经济学强背景，整体评估）',
    '社会科学 2:1（心理学优先）', '2:1；英语 Higher 档（LSE 最高语言档）',
    'LSE 心理与行为科学系（PBS）组织与社会心理学硕士：UPSY 组织心理 + 社会/文化心理 + 方法学组合直接对口；LSE 竞争极强，官网明确“满足最低要求不保证录取”，建议高均分 + 高语言',
    'https://www.lse.ac.uk/study-at-lse/graduate/msc-organisational-and-social-psychology')
add('LSE-BSC', LSE, LSE_CN, 'MSc Behavioural Science', '行为科学', '行为科学', 'psych_behav',
    '2:1 社会科学学科（官网鼓励心理学/经济学背景，整体评估）',
    '社会科学 2:1 + 定量基础', '2:1；英语 Higher 档',
    'LSE PBS 行为科学硕士（另有面向在职人士的 Executive MSc）；心理 + 经济跨学科，UPSY 的心理统计、高级统计、行为数据分析（S=2, D=1）对口；竞争极强',
    'https://www.lse.ac.uk/study-at-lse/graduate/msc-behavioural-science')
add('LSE-PPC', LSE, LSE_CN, 'MSc Psychology of Public Communication', '公共传播心理学', '社会与传播心理', 'psych_org',
    '2:1 社会科学学科（整体评估，鼓励心理学背景）',
    '社会科学 2:1', '2:1；英语 Higher 档',
    'LSE PBS 前身 MSc Social and Public Communication；传播 + 心理交叉，适合 UPSY 社会/文化心理 + 研究方法背景；竞争极强',
    'https://www.lse.ac.uk/study-at-lse/graduate/msc-psychology-of-public-communication')
add('LSE-SEP', LSE, LSE_CN, 'MSc Societal and Environmental Psychology', '社会与环境心理学', '社会与传播心理', 'psych_org',
    '2:1 社会科学学科（整体评估）',
    '社会科学 2:1', '2:1；英语 Higher 档',
    'LSE PBS 环境/社会心理方向（前身 MSc Psychology of Economic Life）；适合对可持续行为、经济生活心理感兴趣的 UPSY 学生；竞争极强',
    'https://www.lse.ac.uk/study-at-lse/graduate/msc-societal-and-environmental-psychology')
add('LSE-SCP', LSE, LSE_CN, 'MSc Social and Cultural Psychology', '社会与文化心理学', '社会与传播心理', 'psych_org',
    '2:1 社会科学学科（官网：psychology 背景 desirable but not required）',
    '社会科学 2:1（心理学加分）', '2:1；英语 Higher 档',
    'LSE PBS 社会与文化心理学硕士（当代社会与文化心理、定性与定量研究方法）；UPSY 社会/文化/批判心理学 + 质性方法与统计双修，对口度高；竞争极强',
    'https://www.lse.ac.uk/study-at-lse/graduate/msc-social-and-cultural-psychology')
# ---- 华威大学（英国）----
add('WAR-BES', WAR, WAR_CN, 'Behavioural and Economic Science (Science Track) MSc', '行为与经济科学（科学方向）', '行为科学', 'psych_behav',
    '2:1 定量取向学科——官网明列 Psychology、Sociology、Mathematics、Engineering、Physics 等，不要求心理或经济先修；英语 Band B',
    '2:1 定量相关学科（心理学可）', '2:1 相关学科；英语 Band B（IELTS 7.0，小分 6.0/6.5）',
    '华威心理系与经济学系合办，分 Economics Track 与 Science Track；Science Track 面向心理学、社会学、数学、工程、物理等定量取向学科，也欢迎其他 2:1 申请者但要求不畏惧数学；课程含统计（回归/ANOVA）、R 编程与数学建模，Band B（IELTS 7.0，小分 6.0/6.5）——匹配看统计/数学（S/M）与编程（D）基础，纯化学/生物/环境背景需补数学与编程。',
    'https://warwick.ac.uk/fac/sci/psych/bes/admissions/')
# ---- 牛津 / 剑桥（英国·G5）----
add('OXF-EXPR', OXF, OXF_CN, 'MSc by Research in Experimental Psychology', '实验心理学（研究型）', '心理学', 'psych_res',
    '一等或强 2:1 荣誉学位，心理学或与拟研究课题相关的学科；申请前须联系潜在导师并提交研究计划',
    '心理学一等/强 2:1 + 研究计划 + 导师', '一等或强 2:1 荣誉学位；美本 GPA ≥3.5；无需 GRE',
    '牛津实验心理学系研究型硕士（MSc by Research，另有 MSc in Psychological Research）；官网明确不要求 GRE/GMAT；UPSY 两段研究训练对口，但牛津实际录取极度看重学术成绩与导师匹配，须提前套磁',
    'https://www.ox.ac.uk/admissions/graduate/courses/msc-research-experimental-psychology')
add('CAM-PSY', CAM, CAM_CN, 'MPhil in Biological Science (Psychology)', '生物科学（心理学）哲学硕士', '心理学', 'psych_res',
    'Good II.i 荣誉学位；心理学、神经科学或相关学科（生理、社会学、语言学、计算机、工程等）；美本 GPA ≥3.5',
    '心理学/神经科学/相关学科 2:1 + 研究经历', 'Good 2:1；IELTS 7.0（听 7.0 写 7.0 读 6.5 说 7.0）',
    '剑桥心理系 MPhil（官方课程名 MPhil in Biological Science (Psychology)，课程代码 BLPCM1），一年制研究学位，可在心理学任一方向做研究；官网明确不要求 GRE，且非心理学背景（计算机/工程/语言学等）亦可',
    'https://www.psychol.cam.ac.uk/study/grads/prosp-stu-pg/mphil-biological-science-psychology')
# ---- 南安普顿大学（英国）----
add('SOT-HP', SOT, SOT_CN, 'Health Psychology MSc', '健康心理学', '心理学', 'psych_org',
    '2:1 心理学或密切相关学科',
    '心理学 2:1', '2:1；IELTS 6.5（各项 6.0）',
    '南安健康心理学硕士：官网要求 2:1 心理学或密切相关学科；UPSY 健康/临床/变态心理 + 研究方法与统计对口；如志在英国 BPS 健康心理执业路径需核实 GBC',
    'https://www.southampton.ac.uk/courses/health-psychology-masters-msc')
# ---- 香港大学（中国香港）----
add('HKU-MSPSY', HKU, HKU_CN, 'Master of Social Sciences in the field of Psychology', '社会科学（心理学）硕士', '心理学', 'psych_res',
    '学士学位（官网未限心理学专业）；英语按港大研究生院要求',
    '荣誉学士；心理学背景对口', '荣誉学士；IELTS 6.0（各项 5.5）/ TOEFL 80',
    '港大心理系 1 年制（兼读 2 年）社会科学（心理学）硕士，60 学分（3 门必修 + capstone + 至少 5 门选修）；官网仅要求学士学位、凭面试等综合评定；UPSY 专业对口，可作为留港或读博跳板',
    'https://psychology.hku.hk/admission-master-of-social-sciences-in-the-field-of-psychology/',
    country='中国香港')
add('HKU-CLPSY', HKU, HKU_CN, 'Master of Social Sciences in the field of Clinical Psychology', '社会科学（临床心理学）硕士', '心理健康 / 精神科学', 'psych_prof',
    '心理学主修学士 + 本科阶段实证研究毕业论文（或一作实证论文）+ 具香港心理学会研究生会员资格；有相关研究/工作经验优先；可能设入学考试',
    '心理学主修 + 实证毕业论文 + 研究生会员资格', '心理学荣誉学士；英语 IELTS 6.0（各项 5.5）',
    '港大临床心理学硕士（专业培训 2 年制，每年名额极少）：官网要求心理学主修、实证研究论文、HKPS 研究生会员资格；实际录取以本地生与有经验者为主，内地应届生申临床方向现实选择是 UCL/KCL/爱丁堡等',
    'https://psychology.hku.hk/admission-master-of-social-sciences-in-the-field-of-clinical-psychology/',
    country='中国香港')
add('HKU-APSY', HKU, HKU_CN, 'Master of Social Sciences in the field of Applied Psychology', '社会科学（应用心理学）硕士', '心理学', 'psych_org',
    '学士学位；2026 年 9 月新开 1 年制项目，官网未限心理学专业',
    '学士学位；心理学背景对口', '荣誉学士；IELTS 6.0（各项 5.5）',
    '港大 2026/27 新开设的应用心理学硕士（不授予执业资格）：核心心理科学 + 高级研究方法 + 督导实习，定位医疗、教育、人力资源、公共政策、社区发展等领域；新项目首年招生，信息以官网当年页面为准',
    'https://psychology.hku.hk/admission-master-of-social-sciences-in-the-field-of-appliedpsychology/',
    country='中国香港')
# ---- 南洋理工大学（新加坡）----
add('NTU-MSCP', NTU, NTU_CN, 'Master of Science in Psychology', '心理学硕士', '心理学', 'psych_res',
    '心理学或社会科学相关本科，2nd class lower 及以上；无需 GRE',
    '心理学或社科相关本科', '2nd class lower（约 2:2 以上）；IELTS 6.5 / TOEFL 93',
    'NTU 心理系 MSc Psychology：设 Thanatology（死亡与哀伤研究，亚洲首个）、Forensic Psychology（司法心理）等特色方向；官网要求心理学或社科相关本科 + 竞争性 GPA；应届生可申',
    'https://www.ntu.edu.sg/hass/graduate-programme/master-of-science-in-psychology',
    country='新加坡')
add('NTU-MAAPP', NTU, NTU_CN, 'Master of Arts (Applied Psychology)', '应用心理学文学硕士', '心理健康 / 精神科学', 'psych_prof',
    '心理学荣誉学位（优选 2nd Upper 及以上）+ 至少 2 年相关全职工作经验；须完成 12–40 小时基础咨询技能训练（教育心理/咨询心理/临床心理三个方向）',
    '心理学荣誉学位 + 2 年相关工作经验', '心理学荣誉学位；IELTS 6.5 / TOEFL 93',
    'NTU 应用心理学 MA（教育心理/咨询心理/临床心理）：官网硬性要求 2 年以上相关全职工作经验 + 基础咨询技能培训，并设群面；应届生不满足，工作 2 年后可再申',
    'https://www.ntu.edu.sg/spms/admissions/grad/detail/master-of-arts-(applied-psychology)',
    country='新加坡')
# ---- 美国：人机交互 + 心理学 ----
add('CMU-MHCI', CMU, CMU_CN, 'Master of Human-Computer Interaction (MHCI)', '人机交互硕士', '人机交互', 'psych_hci',
    '官方学生手册明确“无规定本科专业”（no required discipline），任何本科专业均可申；12 个月项目',
    '本科学位（不限专业）+ 交互设计/编程/R 等任一基础', '无最低 GPA；英语按 CMU SCS 研究生院要求',
    'CMU HCII 旗舰 MHCI（12 个月，Capstone 收尾；另有 4 学期 Advanced Study）：官网明确 “We do not require specific degrees or backgrounds”，学生来自设计、社科、商科、计算机等；无最低 GPA，GRE 可选，英语按 SCS 要求——任何专业均可申，但匹配看编程、设计与统计基础（D/S），需用作品集/先修课证明对交互方向的投入。',
    'https://www.hcii.cmu.edu/academics/mhci', country='美国')
add('UW-MHCID', UW, UW_CN, 'MHCI+D — Master of Human-Computer Interaction + Design', '人机交互与设计硕士', '人机交互', 'psych_hci',
    '本科学位（不限专业），建议 GPA 3.0+；需作品集/工作样本与 3 封推荐信',
    '本科学位 + 设计/研究作品集', 'GPA 3.0 建议；IELTS 7.5（口语 8.0）/ TOEFL 106（口语 26）',
    '华盛顿大学 MHCI+D（人机交互 + 设计）：研究生院最低要求仅本科学位 + GPA 3.0，不限专业；需作品集/工作样本与 3 封推荐信，英语门槛极高（官网：TOEFL 106 且口语 26；旧版页面写明不接受 IELTS，以当年官网为准）——任何专业可申，匹配看设计/研究/编程证据。',
    'https://mhcid.uw.edu/apply/', country='美国')
add('GT-MS-HCI', GT, GT_CN, 'MS in Human-Computer Interaction', '人机交互硕士', '人机交互', 'psych_hci',
    '4 年制本科；官网写接受设计、计算、行为研究（心理学）等相关背景；GPA 3.0 建议（整体评审）',
    '4 年制本科 + 行为研究/设计/计算相关背景', 'GPA 3.0 建议；IELTS 7.5 / TOEFL 100（实际录取 TOEFL 常 108+）',
    '佐治亚理工 MS-HCI 由交互计算、工业设计、文学媒体、心理学等院系合办：官网要求 4 年制本科，背景与以人为本设计、计算、行为研究（心理学）、交互系统相关；GPA 3.0 建议，GRE 已豁免，语言 IELTS 7.5 / TOEFL 100（实际录取 TOEFL 常 108+）——心理与计算/信息类背景最对口，其他工科需在文书中证明 HCI/设计经历。',
    'https://mshci.gatech.edu/about/faqs', country='美国')
add('NYU-MA-PSY', NYU, NYU_CN, 'MA in Psychology', '心理学文学硕士', '心理学', 'psych_res',
    '本科平均 B 以上；不要求心理学专业，但须修过心理学导论与统计学且成绩 B 以上',
    '心理学导论 + 统计学（B 以上）', 'GPA 3.0+（平均 B 以上）；按 NYU GSAS 要求',
    'NYU GSAS 心理学 MA（terminal master，为读博或强化研究能力设计）；官网明确不要求心理学本科但必须修过心理学导论与统计；UPSY 完全满足先修',
    'https://nyu-public.courseleaf.com/graduate/arts-science/programs/psychology-ma/', country='美国')
# ---- 心理学转换型（BPS 认证，面向非心理学背景；UPSY 已修心理学，不建议）----
add('ED-PMH', ED, ED_CN, 'Psychology of Mental Health (Conversion) MSc', '心理健康心理学（转换）', '心理学', 'psych_conv',
    '2:1 任何学科本科；BPS 认证转换课程',
    '任何学科 2:1（面向非心理学背景）', '2:1 任何学科；IELTS 7.0（各项 6.5）',
    '爱大心理健康心理学转换课程（BPS 认证路径）：官网仅要求 2:1 任何学科；面向非心理学背景，UPSY 已修心理学本科，应申更对口的 Psychological Research MSc',
    'https://study.ed.ac.uk/programmes/postgraduate-taught/883-psychology-of-mental-health-conversion')
add('NOT-PCONV', NOT, NOT_CN, 'Psychology (Conversion) MSc', '心理学（转换）', '心理学', 'psych_conv',
    '2:1 任何学科 + 等同 GCSE 数学 C 以上的数学资格；BPS 认证',
    '任何学科 2:1（+ 基础数学）', '2:1 任何学科；IELTS 按诺丁汉标准',
    '诺丁汉 BPS 认证转换课程（授予 GBC）；面向非心理学背景，UPSY 无需申请',
    'https://www.nottingham.ac.uk/study/postgraduate-taught/courses/psychology-conversion-msc.html')
add('LEE-PCONV', LEE, LEE_CN, 'Psychology (Conversion) MSc', '心理学（转换）', '心理学', 'psych_conv',
    '2:1 任何学科本科；BPS 认证（审核中，官网注明预计 2027 年 4 月获批）',
    '任何学科 2:1', '2:1 任何学科；IELTS 6.5（各项 6.0）',
    '利兹心理学转换课程：面向非心理学背景，UPSY 无需申请',
    'https://courses.leeds.ac.uk/k438/psychology-conversion-msc')
add('BIR-PCONV', BIR, BIR_CN, 'Psychology (Conversion) MSc', '心理学（转换）', '心理学', 'psych_conv',
    '2:1 任何学科本科；BPS 认证转换课程',
    '任何学科 2:1', '2:1 任何学科；按伯明翰要求',
    '伯明翰心理学转换课程：面向非心理学背景，UPSY 无需申请',
    'https://www.birmingham.ac.uk/study/postgraduate/subjects/psychology-courses/psychology-conversion-msc')
add('GLA-PCONV', GLA, GLA_CN, 'Psychology (Conversion) MSc', '心理学（转换，在线）', '心理学', 'psych_conv',
    '2:1 任何学科本科；2:2 需另有含论文的硕博学历；BPS 认证要求下不能以工作经验补足',
    '任何学科 2:1', '2:1 任何学科；IELTS 6.5（各项 6.0）',
    '格拉斯哥心理学转换课程（该 URL 为在线/远程版本页面）；面向非心理学背景，UPSY 无需申请',
    'https://www.gla.ac.uk/postgraduate/taught/psychologyconversionmsconline/')
add('GLA-PSC', GLA, GLA_CN, 'Psychological Science (Conversion) MSc', '心理科学（转换）', '心理学', 'psych_conv',
    '2:2 理工科学位，或含科学模块的工程学位；社科需有科学模块；BPS 认证',
    '2:2 理科/工程（面向非心理学）', '2:2 理科；IELTS 6.5（各项 6.5）',
    '格拉斯哥心理科学转换课程（定量研究见长，可选认知神经或临床心理选修）；面向非心理学背景，UPSY 无需申请',
    'https://www.gla.ac.uk/postgraduate/taught/psychologicalscienceconversion/')
add('BRI-PCONV', BRI, BRI_CN, 'MSc Psychology (Conversion)', '心理学（转换）', '心理学', 'psych_conv',
    '2:1 任何学科本科；官网明确“不适合已持有心理学学士学位者”（除认证需要外）；BPS 认证',
    '任何学科 2:1（不适合心理学本科）', '2:1 任何学科；英语 profile B',
    '布里斯托 BPS 认证转换课程：官网写明已修心理学学士者不适用，UPSY 应绕过',
    'https://www.bristol.ac.uk/study/postgraduate/taught/msc-psychology-conversion/')

# ---- G5 补充（2026-12-31）：帝国理工 / UCL IOE / 牛津 ----
add('IMP-TN', IMP, IMP_CN, 'Translational Neuroscience MSc', '转化神经科学', '认知神经科学', 'psych_cogneuro',
    '2:1 任何科学或医学学科——官网把 Psychology 明确列入相关学科清单（含 Biology、Neuroscience、Physiology、Statistics 等）；英语 Higher 档',
    '心理学/神经科学等科学学科 2:1', '2:1 科学或医学学科；英语 Higher 档',
    '帝国理工医学院转化神经科学硕士：官网写明 2:1 in any scientific or medical disciplines，相关学科明列 Biology、Biochemistry、Biomedical Sciences、Chemistry、Engineering、Genetics、Life Sciences、Mathematics、Medicine、Neuroscience、Pharmacology、Physics、Physiology、Psychology、Statistics——按官网 2:1 科学/医学学科口径，心理学、生物医学科学及其他理科专业均可申；生物医学等生命科学覆盖其生物与实验先修，心理学需补神经科学深度，化学/物理/数学等仅满足学科门槛、课程匹配偏弱；英语 Higher 档，实验项目占比高',
    'https://www.imperial.ac.uk/study/courses/postgraduate-taught/translational-neuroscience/')
add('UCL-LSN', UCL, UCL_CN, 'Language Sciences: Neuroscience of Language and Speech MSc', '语言科学（语言与言语神经科学）', '认知神经科学', 'psych_cogneuro',
    '2:1 语言科学相关学科（官网列 linguistics、speech sciences、English language、psychology、cognitive science 或相近领域）',
    '心理学/语言学/认知科学 2:1', '2:1 相关学科；英语 Level 4（最高档）',
    'UCL 心理与语言科学部语言科学硕士的神经科学路线：官网明确接受 psychology 背景，但模块假设语言/言语先修知识；英语 Level 4 是硬门槛，UPSY 的方法学对口、神经与语言学深度需补',
    'https://www.ucl.ac.uk/study/prospective-students/graduate/courses/language-sciences-neuroscience-language-and-speech-msc')
add('OXF-PR', OXF, OXF_CN, 'MSc in Psychological Research', '心理学研究', '心理学', 'psych_res',
    '心理学一等或强 2:1 荣誉学位；非心理学但含大量心理学成分的学位会被考虑但处于劣势；无需 GRE/GMAT',
    '心理学一等/强 2:1 + 研究经历', '一等或强 2:1；英语 Higher 档；无需 GRE',
    '牛津实验心理学系 MSc in Psychological Research（授课+研究型，与 MSc by Research 并行的另一个项目）：官网要求心理学一等/强 2:1、Higher 英语；申请含 1000 词 PS、CV 与 3 封推荐信，截止约 1 月初（信息来源：心理系 graduate entry requirements 页）',
    'https://www.psy.ox.ac.uk/study/Graduate-training/entryrequirements')
add('UCL-DEP', UCL, UCL_CN, 'Developmental and Educational Psychology MSc', '发展与教育心理学', '心理学', 'psych_res',
    '2:1 心理学（BPS 认证）学位，或至少 60 学分（不含大一）心理学五大核心领域（生物/认知/发展/人格与个体差异/社会心理学）；或海外同等学历',
    '心理学 2:1（覆盖五大核心领域）', '2:1 心理学；英语 Level 4（最高档）',
    'UCL 教育学院（IOE）发展与教育心理学硕士：ESRC 认可的博士级研究训练课程；官网要求 BPS 认证心理学学位或 ≥60 学分五大核心领域——UPSY 心理学全分支课程正好覆盖，Level 4 英语是硬门槛',
    'https://www.ucl.ac.uk/study/prospective-students/graduate/courses/developmental-and-educational-psychology-msc')
add('UCL-EDN', UCL, UCL_CN, 'Educational Neuroscience MSc', '教育神经科学', '认知神经科学', 'psych_cogneuro',
    '2:2 及以上心理学、社会科学、认知科学、言语/沟通科学、神经科学或相关学科；需较强研究方法与统计基础；教育+认知神经双背景更佳',
    '心理学等相关 2:2 以上 + 研究方法与统计', '2:2 以上（心理学等相关）；IELTS 7.0（各项 6.5，写作 7.0）特别要求',
    'UCL IOE 与 Birkbeck 合办的教育神经科学（可选 MA/MSc 路线）：官网接受心理学背景并要求研究方法与统计基础——UPSY 的 S=2/R=2 对口；神经科学深度为 1/2 需补',
    'https://www.ucl.ac.uk/prospective-students/graduate/taught-degrees/educational-neuroscience-msc')
add('UCL-PSMH', UCL, UCL_CN, 'Psychological Science of Mental Health and Wellbeing in Education MSc', '教育中的心理健康与福祉心理科学', '心理健康 / 精神科学', 'psych_org',
    '2:2 及以上心理学或相关学科；或含 ≥60 学分心理学并有研究设计/方法训练的学位；需具备概率、假设检验、ANOVA、相关与线性回归的基础',
    '心理学 2:2 以上 + 定量基础', '2:2 以上；英语 Level 4（最高档）；2 封推荐信',
    'UCL IOE 项目：官网称适合心理学背景（含非 BPS 认证心理学学位）申请；明确要求概率、假设检验、ANOVA、相关与线性回归的理解——UPSY 心理统计/高级统计/行为数据分析恰好覆盖；英语 Level 4 + 申请费 £90',
    'https://www.ucl.ac.uk/prospective-students/graduate/taught-degrees/psychological-science-mental-health-and-wellbeing-education-msc')
add('UCL-PSYSCI', UCL, UCL_CN, 'Psychological Sciences MSc', '心理科学（转换）', '心理学', 'psych_conv',
    '2:1 任何学科本科；BPS 认证心理学转换课程（2 年制）',
    '任何学科 2:1（面向非心理学背景）', '2:1 任何学科；英语 Level 2',
    'UCL 心理与语言科学部 BPS 认证心理学转换硕士（2 年制）：面向非心理学背景，UPSY 已修心理学本科无需申请',
    'https://www.ucl.ac.uk/prospective-students/graduate/taught-degrees/psychological-sciences-msc')


# ---- 脑科学 / 神经科学方向扩充（2027-01-01 逐校核对官网 2027 入学页）----
# 英国 G5 + KCL + 帝国理工
add('UCL-BMS', UCL, UCL_CN, 'Brain and Mind Sciences MSc', '脑与心智科学', '脑科学 / 神经科学', 'neuro_bio',
    '2:1 神经科学或相关生物科学（官网示例含 physiology、psychology、biochemistry）或医学学位；未修过 basic cellular neuroscience 者须在第一年补修 UCL 入门模块；2 年制（第一年 UCL，第二年巴黎）',
    '2:1 神经科学/生物科学/心理学等 + 基础细胞神经科学（否则须补修）', '2:1 相关学科；英语 Level 1；2 年制',
    'UCL 脑与心智科学 MSc（2 年制，第一年 UCL、第二年巴黎）：官网认可“神经科学或相关生物科学（示例含 physiology、psychology、biochemistry）或医学学位”，并注明未修基础细胞神经科学者须在第一年补修 UCL 入门模块；匹配看神经/生物深度（B）——生物医学/生物等生命科学先修更齐（A），心理学行为层面强但需补细胞神经（B），化学/物理/数学等不在认可背景内。',
    'https://www.ucl.ac.uk/prospective-students/graduate/taught-degrees/brain-and-mind-sciences-msc')
add('UCL-CLIN', UCL, UCL_CN, 'Clinical Neuroscience MSc', '临床神经科学', '脑科学 / 神经科学', 'psych_cogneuro',
    '2:1 神经科学或相关生物科学（官网示例含 physiology、psychology、pharmacology、biochemistry）或医学学位；或医学相关专业（护理、理疗等）',
    '2:1 神经科学/心理学/生理/药理/生化等', '2:1 相关学科；英语 Level 1',
    'UCL 临床神经科学 MSc（1 年制）：官网认可背景明列 psychology、physiology、pharmacology、biochemistry 等，也接受医学及护理/理疗等健康相关专业；课程偏神经/精神疾病的机制与临床研究；匹配看神经生物学深度（B）与研究/统计（R/S）——生命科学背景较对口，心理学需补神经生物学深度，化学/物理/数学等背景不在官网认可学科范围内。',
    'https://www.ucl.ac.uk/prospective-students/graduate/taught-degrees/clinical-neuroscience-msc-2026')
add('OXF-NEU', OXF, OXF_CN, 'MSc in Neuroscience', '神经科学', '脑科学 / 神经科学', 'neuro_bio',
    '一等或强 2:1 荣誉学位（任何 scientific discipline）；官网明确鼓励物理科学背景，也欢迎心理学、生化、神经科学等生物类背景；无需 GRE；须有研究经历（加分项）',
    '一等/强 2:1 科学学科 + 两段实验室研究经历（竞争项）', '一等或强 2:1；英语 Higher 档（IELTS 7.5，各项 7.0）；无需 GRE',
    '牛津跨系神经科学 MSc（12 个月）：必修神经解剖、突触与信号转导、神经元细胞与分子生物学、系统神经科学，两段 16 周实验室轮转 + 面试 10 分钟研究汇报；官网接受任何 scientific discipline（含心理学），近三年约 16 个名额 / 234 人申请，竞争极强；英语 Higher（IELTS 7.5，各项 7.0），无需 GRE——生命科学/生物医学先修最齐（A），心理/化学/物理/数学等需补神经生物学与实验经历（B/C）。',
    'https://www.ox.ac.uk/admissions/graduate/courses/msc-neuroscience')
add('OXF-CTN', OXF, OXF_CN, 'MSc in Clinical and Therapeutic Neuroscience', '临床与治疗神经科学', '脑科学 / 神经科学', 'neuro_bio',
    '一等或强 2:1 荣誉学位（任何 science discipline）；卫生服务或健康相关领域专业培训/工作经历亦可计入；无需 GRE',
    '一等/强 2:1 科学学科（心理学属科学学科）', '一等或强 2:1；英语 Higher 档（IELTS 7.5，各项 7.0）；无需 GRE',
    '牛津精神病学系 MSc（12 个月）：神经精神/神经疾病、治疗研发、脑成像与行为研究，两个 12 周研究项目；官网 any science discipline、一等或强 2:1、英语 Higher（7.5/7.0），无需 GRE——心理学可申但需在 PS 中体现神经科学与疾病研究动机，非生命科学背景课程匹配多为 C。',
    'https://www.ox.ac.uk/admissions/graduate/courses/msc-clinical-and-therapeutic-neuroscience')
add('CAM-BTN', CAM, CAM_CN, 'MPhil in Biological Sciences (Basic & Translational Neuroscience) by advanced study', '生物科学（基础与转化神经科学）', '脑科学 / 神经科学', 'neuro_bio',
    'High II.i 荣誉学位；官网明确列出认可背景含 psychology、neuroscience、physiology、pharmacology、biochemistry、molecular biology、genetics、medicine、statistics 等',
    'High 2:1 + 神经/心理/生物等认可学科', 'High 2:1；IELTS 7.0（听力/写作/口语 7.0，阅读 6.5）',
    '剑桥基础与转化神经科学 MPhil（advanced study，授课型）：官网认可学科明列 psychology、neuroscience、physiology、pharmacology、biochemistry、molecular biology、genetics、medicine、statistics 等；要求 High 2:1，IELTS 7.0（听/写/说 7.0，读 6.5）——生命科学/生物医学先修最齐（A），心理学与统计学需补神经生物学深度（B）。',
    'https://www.postgraduate.study.cam.ac.uk/courses/directory/blpdmpbtn/requirements')
add('CAM-BHD', CAM, CAM_CN, 'MPhil in Brain Health and Disease: Clinical Neurosciences', '脑健康与疾病：临床神经科学', '脑科学 / 神经科学', 'neuro_open',
    'Good II.i 荣誉学位（英国 2:1 或同等）；官网明确欢迎不同学科背景、不要求神经科学先修（"regardless of their undergraduate discipline"）',
    '2:1 任何学科（无需神经科学先修）', 'Good 2:1；英语：剑桥 standard 档（以官网为准）',
    '剑桥临床神经科学系 1 年制 MPhil：以授课 + 研究项目为主，官网写明欢迎各学科背景、not only those with prior training in neuroscience，Good 2:1——不设神经科学先修门槛（不限背景模板）；但剑桥 2:1 与名额竞争仍需高均分，且需在 PS 体现对脑健康/临床研究的兴趣。',
    'https://www.clinical-neuroscience.cam.ac.uk/education/mphil-brain-health-and-disease-clinical-neurosciences')
add('CAM-CGNEU', CAM, CAM_CN, 'MPhil in Cognitive Neurosciences', '认知神经科学', '脑科学 / 神经科学', 'psych_cogneuro',
    '最低 2:1 学位（或国际同等）即可申请，不限本科专业；须提交 300 词 PS 说明对认知神经科学的兴趣；项目以 10 个月为主，含 9 个月实验室研究 + 神经营养/脑成像方法训练（MRI、EEG、MEG、计算建模）',
    '2:1 任何学科 + 研究兴趣陈述', '2:1；英语：剑桥 standard 档；2027 入学申请已关闭（截止 2026-12-02），下一轮预计 2027-09 开放',
    '剑桥 Mind and Brain Institute / MRC CBU 的 10 个月 MPhil（授课型）：官网最低 2:1 不限专业 + 300 词 PS；核心是 9 个月独立研究 + 神经影像方法（MRI/EEG/MEG/计算建模），需统计与编程基础——生命科学/生物信息/统计背景课程覆盖较好（A），心理学统计强但影像/计算无课（B），化学/物理/数学等缺生物心理基础（C）；2027 入学已截止（2026-12-02），下轮预计 2027-09 开放。',
    'https://www.postgraduate.study.cam.ac.uk/courses/directory/cvcmmpcns/study')
add('KCL-NEURO', KCL, KCL_CN, 'Neuroscience MSc', '神经科学', '脑科学 / 神经科学', 'neuro_bio',
    '2:1 生物学科（biological discipline）荣誉学位或医学学位（MBBS）；官网注明非生物学位或较低学位者会被考虑（case-by-case）',
    '2:1 生物学科（非生物学位个案考虑）', '2:1 生物学科；英语 Band D（IELTS 6.5，各项 6.0）',
    'KCL IoPPN 神经科学 MSc（1 年制）：常规门槛生物学科 2:1 或 MBBS，官网注明非生物学位或较低学位个案考虑（需相关经历）；偏精神病学、心理学与神经病学交叉；英语 Band D（IELTS 6.5，各项 6.0），首轮截止 2027-03-09——生物医学/生物/生物制药/生物信息等生物学科更对口（A/B），心理学属非生物学位需用生物心理/认知神经课程与成绩论证（B）。',
    'https://www.kcl.ac.uk/study/postgraduate-taught/courses/neuroscience-msc')
add('IMP-EXN', IMP, IMP_CN, 'MRes Experimental Neuroscience', '实验神经科学（研究硕士）', '脑科学 / 神经科学', 'neuro_bio',
    '2:1 合适学科（appropriate subject）；官网未单列 psychology，属 Department of Brain Sciences 的实验室研究型 MRes；2 个 18 周实验室项目 + 口头/海报汇报',
    '2:1 合适科学学科 + 实验室研究经历', '2:1；英语 standard 档（IELTS 6.5，各项 6.0）',
    '帝国理工脑科学系 MRes（实验神经科学）：2:1 合适学科，官网未像 Translational Neuroscience 那样单列 psychology；以细胞/分子/环路/影像实验室研究为主（2 个 18 周项目 + 汇报），英语 standard 档（IELTS 6.5，各项 6.0）——生物医学/生物等湿实验背景对口（A/B），心理学缺湿实验与细胞神经训练，属冲刺（B）。',
    'https://www.imperial.ac.uk/study/courses/postgraduate-taught/experimental-neuroscience/')

# 美国（2027-01-01 新增）
add('GU-NEURO', 'Georgetown University', '乔治城大学', 'MS in Neuroscience', '神经科学', '脑科学 / 神经科学', 'neuro_bio',
    '本科 GPA ≥3.0；本科须修过以下至少一个学科：生物化学、生物信息、细胞/分子生物学、认知科学、计算机、神经科学、物理或 psychology；不需 GRE/MCAT；WES/NACES 认证',
    'GPA 3.0 + 至少一门 psychology/cognitive science/neuroscience 等课程', 'GPA 3.0；无 GRE；国际生需 TOEFL/IELTS',
    '乔治城 MS Neuroscience：GPA 3.0，先修可从 biochemistry、bioinformatics、cell & molecular biology、cognitive science、计算机、神经科学、physics、psychology 中任选其一，无 GRE/MCAT；课程含细胞分子与系统神经科学——生命科学与心理学均可申（生命科学先修更齐 A，心理学 B 需补神经生物学），应用化学/物理仅满足先修门槛（C）。',
    'https://neuro.georgetown.edu/academic-programs/ms_neuroscience/ms_admissions/', country='美国')
add('JHU-NEURO', 'Johns Hopkins University', '约翰斯·霍普金斯大学', 'MS in Neuroscience', '神经科学', '脑科学 / 神经科学', 'neuro_bio_chem',
    '本科学位（不限专业），但官网建议修过 biology、inorganic chemistry、organic chemistry、physics、calculus，并推荐 cell biology 与 biochemistry；无须 GRE；9 个月课程 + 12 个月实验室研究 + 论文',
    '建议生物+无机/有机化学+物理+微积分+细胞生物学/生化', '本科（不限专业）；无 GRE；建议上述科学先修',
    'JHU 神经科学系研究型 MS（9 个月课程 + 12 个月实验室研究 + 论文）：官网不设专业限制，但建议修过 biology、无机/有机化学、physics、calculus，并推荐 cell biology 与 biochemistry，无 GRE——生物医学/生物/生物信息覆盖先修（A），药学/生物制药统计或化学/物理序列不全（B/C），心理学仅数学接近、缺化学物理细胞生物（C），数学/物理/金融数学等先修缺口大，匹配最低。',
    'https://neuroscience.jhu.edu/graduate/51', country='美国')
add('TC-NEUROED', 'Columbia University', '哥伦比亚大学', 'MS in Neuroscience and Education', '神经科学与教育', '脑科学 / 神经科学', 'psych_res',
    '学士学位（Teachers College 研究生院）；无特定本科专业或神经科学先修要求；需提交 PS、CV、成绩单、2 封推荐信；32 学分 + 硕士论文；TOEFL 100 / IELTS 7.0',
    '学士学位（无先修课程要求）', '本科；IELTS 7.0 / TOEFL 100；无 GRE（多数 TC 项目不要求）',
    '哥大 Teachers College 生物行为科学系 MS（神经科学与教育）：不限本科专业、无神经科学先修，32 学分 + 硕士论文；TOEFL 100 / IELTS 7.0，无 GRE——对心理学/教育/生命科学背景天然友好，匹配看统计与方法学（S=2）及研究训练：统计与研究强且生物类 B≥1 的专业匹配高（A/B），化学/工程等缺行为与统计训练（C/D）。',
    'http://www.tc.columbia.edu/biobehavioral-sciences/neuroscience-and-education/degrees--requirements/neuroscience-and-education-ms/', country='美国')
add('BU-ANAT', 'Boston University', '波士顿大学', 'MS in Anatomy & Neurobiology (Vesalius Program)', '解剖学与神经生物学', '脑科学 / 神经科学', 'neuro_bio',
    '本科学位；科学类 GPA ≥3.0；至少两门本科理科课程（Biology、Chemistry、Psychology、Physiology、Physics、Engineering 均可）；不要求 GRE；学制 2 年，含解剖/神经生物学课程与教学训练',
    'GPA 3.0 + 2 门理科课程（心理学可计入）', 'GPA 3.0；无 GRE；TOEFL/IELTS 按 BU GMS 要求',
    'BU 医学院解剖与神经生物学 MS（Vesalius）：GPA 3.0 + 至少两门本科理科课程（Biology、Chemistry、Psychology、Physiology、Physics、Engineering 均可），无 GRE，2 年制，含人体解剖与神经生物学；偏解剖教学与医学预科——生命科学背景覆盖最完整（A），生物制药/药学/心理（统计 S=1）为 B，化学/物理/数学等需补生物核心课（C）。',
    'https://www.bumc.bu.edu/anatneuro/apply-now/', country='美国')

# 中国香港 / 新加坡（2027-01-01 新增）
add('CITYU-NEURO', 'City University of Hong Kong', '香港城市大学', 'MSc in Neuroscience', '神经科学', '脑科学 / 神经科学', 'psych_cogneuro',
    '认可的本科学位：Life Science / Bioengineering / Psychology / Medicine / Dentistry / Veterinary Medicine / Biostatistics 或相关；偏好修过统计、神经科学、心理学、生理学、病理、药理等综合背景；健康科学背景薄弱者会被额外关注',
    '心理学等认可学位 + 统计/神经/生理背景（偏好项）', '心理学等认可学位；IELTS 6.5（或 CET-6 450）；1 年制',
    '港城大神经科学系 MSc（2027 入学 1 年制）：认可学位明列 Life Science / Bioengineering / Psychology / Medicine / Dentistry / Veterinary / Biostatistics，偏好修过统计、神经科学、心理、生理者；IELTS 6.5 或 CET-6 450——生命科学、生物信息、应用统计（生物统计）与心理可直接申（A/B），化学/工程/物理等缺生物心理基础、不在偏好范围。',
    'https://www.cityu.edu.hk/neuro/edu/msn.htm', country='中国香港')
add('NUS-HPP', 'National University of Singapore', '新加坡国立大学', 'MSc in Human Potential and Performance (Applied Neuroscience specialisation)', '人类潜能与表现（应用神经科学方向）', '脑科学 / 神经科学', 'psych_cogneuro',
    '相关荣誉学士（4 年制）学位，学科需涉及 psychology、physiology 或 neuroscience；3 年制学士须有至少 1 年工作经验；须通过项目面试；IELTS 6.0 / TOEFL 85',
    '心理学/生理学/神经科学等相关学士 + 入学面试', '相关学士（3 年制需 1 年工作）；IELTS 6.0；1 年制',
    'NUS 医学院 MSc HPP（应用神经科学方向）：面向 psychology / physiology / neuroscience 相关学士，须面试，IELTS 6.0 / TOEFL 85，3 年制学士需 1 年工作；含应用神经、表现心理与生理三方向——生物医学、生物科学、药学（生理）与心理均可申；课程偏表现与应用神经科学，分子神经深度有限。',
    'https://medicine.nus.edu.sg/graduatestudies/education/msc-in-human-potential-and-performance/', country='新加坡')

# ---- 准入名单（按学科边界，避免“只对模板打分”造成虚高）----
GROUPS = {
    'BIO': ['SHF-MBB', 'SHF-HMG', 'SHF-CBT', 'MAN-CELL', 'MAN-CRMB', 'KCL-BMSR', 'LEE-BBE'],
    'PHARM': ['SHF-DDS', 'MAN-MBDD'],
    'CHEM': ['SHF-CHEM', 'MAN-CHEM', 'SOT-CHEM'],
    'MAT': ['SHF-MSE'],
    'ENV': ['SHF-ESD', 'MAN-ENVMM', 'MAN-EIA', 'LEE-SED'],
    'STAT': ['SHF-STAT', 'SHF-SFM', 'SOT-STAT', 'SOT-ORDS', 'SOT-DS', 'SOT-ACT'],
    'MATH': ['SHF-MATH', 'WAR-MATH'],
    'PSY': ['SHF-PRM', 'SOT-PRM'],
    'PSY2': ['UCL-HCI', 'UCL-CMHS', 'UCL-MHSR', 'UCL-CNS', 'KCL-MHS', 'KCL-DPP', 'KCL-OPP', 'KCL-CAMH', 'KCL-CNEURO',
             'ED-PR', 'ED-COGS', 'ED-HCN', 'MAN-FPMH', 'LSE-OSP', 'LSE-BSC', 'LSE-PPC', 'LSE-SEP', 'LSE-SCP', 'WAR-BES',
             'OXF-EXPR', 'CAM-PSY', 'SOT-HP', 'HKU-MSPSY', 'HKU-CLPSY', 'HKU-APSY', 'NTU-MSCP', 'NTU-MAAPP',
             'CMU-MHCI', 'UW-MHCID', 'GT-MS-HCI', 'NYU-MA-PSY',
             'IMP-TN', 'UCL-LSN', 'OXF-PR', 'UCL-DEP', 'UCL-EDN', 'UCL-PSMH'],
    # 心理学转换型（BPS 认证，面向非心理学背景）：UPSY 已修心理学本科，按 X 处理；页面对 UPSY 给出专门说明
    'PSY_CONV': ['SHF-PEC', 'ED-PMH', 'NOT-PCONV', 'LEE-PCONV', 'BIR-PCONV', 'GLA-PCONV', 'GLA-PSC', 'BRI-PCONV', 'UCL-PSYSCI'],
    # 脑科学 / 神经科学（2027-01-01 新增 15 个；准入见下方 NEURO_ALLOW，按官网认可背景开放给生命科学/心理等专业）
    'PSY_NEURO': ['UCL-BMS', 'UCL-CLIN', 'OXF-NEU', 'OXF-CTN', 'CAM-BTN', 'CAM-BHD', 'CAM-CGNEU', 'KCL-NEURO', 'IMP-EXN',
                  'GU-NEURO', 'JHU-NEURO', 'TC-NEUROED', 'BU-ANAT', 'CITYU-NEURO', 'NUS-HPP'],
    # 英国 HCI / 交互设计（2026-12-31 新增：圣安德鲁斯、诺丁汉、约克、爱丁堡 Design Informatics）
    'PSY_HCI_UK': ['STA-HCI', 'NOT-HCI', 'YORK-HCIT', 'ED-DI'],
    'PHYS': ['SHF-PHYS', 'SHF-ASTRO'],
    'BIOINFO': ['MAN-BSYS', 'KCL-AB'],
    # —— G5 / 新港 / 美国 ——
    'BIO_SCI': ['HKU-FSTX', 'CUHK-BBS', 'CUHK-NFST', 'GTN-BIOCH', 'IMP-MULTI'],
    'BIO_BIOT2': ['JHU-BIOTECH'],
    'BIOINFO2': ['IMP-BIOINF'],
    'PHARM2': ['UCL-OCDD', 'UCL-DDD', 'UCL-DDPM', 'UCL-PHARM'],
    'CHEM2': ['CAM-CHEM', 'IMP-DCHEM', 'NUS-CHEM', 'HKU-CTHM', 'HKUST-ACHEM'],
    'MAT2': ['STAN-MSE', 'UIUC-MSE', 'UCSD-MSE', 'UCLA-MSE'],
    'ENV2': ['NTU-ENVENG', 'HKUST-EVEM', 'CUHK-BEMS'],
    'STAT2': ['OXF-STAT', 'LSE-DS', 'LSE-FS', 'LSE-STAT', 'NUS-STAT', 'STAN-STAT', 'BERK-MA', 'DUKE-MSS', 'JHU-SCM', 'UW-BIOSTAT', 'EMORY-MSPH'],
    'MATH2': ['OXF-MATH'],
    'PHYS2': ['NUS-PHYS', 'HKU-PHYS', 'HKU-SPACE'],
}
ALLOW = {
    'UBMS': GROUPS['BIO'] + ['SHF-DDS', 'MAN-MBDD'] + GROUPS['BIOINFO'] + GROUPS['BIO_SCI'] + GROUPS['BIO_BIOT2'] + GROUPS['BIOINFO2'] + GROUPS['PHARM2'],
    'UPHS': [t for t in GROUPS['BIO'] if t != 'SHF-HMG'] + GROUPS['PHARM'] + GROUPS['PHARM2'] + GROUPS['BIO_SCI'] + GROUPS['BIO_BIOT2'],  # SHF-HMG 要求修过遗传学，UPHS 无遗传学课程，官网认可学科亦不含药学
    'UMTS': ['SHF-MSE', 'SOT-ORDS', 'SHF-ESD', 'MAN-ENVMM', 'HKU-CTHM'] + GROUPS['MAT2'],
    'UENV': GROUPS['ENV'] + GROUPS['ENV2'] + ['HKU-FSTX'],
    'UBIP': GROUPS['BIO'] + ['SHF-DDS', 'MAN-MBDD'] + GROUPS['BIO_SCI'] + GROUPS['BIO_BIOT2'] + GROUPS['BIOINFO2'] + GROUPS['PHARM2'],
    'UCHM': GROUPS['CHEM'] + ['SHF-DDS', 'SHF-MSE', 'SHF-ESD', 'HKU-FSTX', 'HKUST-EVEM'] + GROUPS['CHEM2'] + GROUPS['PHARM2'],
    'UAST': GROUPS['STAT'] + GROUPS['BIOINFO'] + ['MAN-MBDD'] + GROUPS['STAT2'] + ['HKU-SPACE'],
    'UPSY': GROUPS['PSY'] + GROUPS['PSY2'] + GROUPS['PSY_HCI_UK'] + GROUPS['PSY_NEURO'],
    'UBIF': GROUPS['BIO'] + GROUPS['BIOINFO'] + ['MAN-MBDD'] + GROUPS['BIO_SCI'] + GROUPS['BIO_BIOT2'] + GROUPS['BIOINFO2'],
    'UBIO': GROUPS['BIO'] + GROUPS['BIOINFO'] + GROUPS['BIO_SCI'] + GROUPS['BIO_BIOT2'] + GROUPS['BIOINFO2'],
    'UAPH': GROUPS['PHYS'] + ['SHF-MSE'] + GROUPS['PHYS2'] + GROUPS['MAT2'],
    'UAMA': GROUPS['MATH'] + GROUPS['STAT'] + GROUPS['BIOINFO'] + ['MAN-MBDD'] + GROUPS['MATH2'] + GROUPS['STAT2'],
    'UASC': GROUPS['STAT'] + GROUPS['STAT2'],
    'UFMA': GROUPS['STAT'] + ['MAN-MBDD'] + GROUPS['STAT2'],
}
# 英国 HCI 项目的跨专业准入（按官网认可背景）
for _m in ALLOW:
    ALLOW[_m] += ['STA-HCI', 'NOT-HCI']          # 圣安德鲁斯任何学科 2:1；诺丁汉接受自然科学/社会科学等
ALLOW['UBIF'] += ['YORK-HCIT', 'ED-DI']
ALLOW['UAST'] += ['YORK-HCIT']
ALLOW['UAPH'] += ['ED-DI']

# ---- 脑科学 / 神经科学项目的跨专业准入（2027-01-02 复核官网「认可的本科背景」后修正）----
# 之前把 2027-01-01 新增的 15 个神经科学项目及 UCL-CNS / IMP-TN 只放进 UPSY 白名单，
# 导致生物医学科学（UBMS）、生物科学（UBIO）、生物信息（UBIF）、生物制药（UBIP）、药学（UPHS）、
# 应用化学（UCHM）、应用统计/数学/物理/材料/环境等 USB 理科专业全被判 X（不适用），与官网原文不符。
# 现按各项目官网原文逐个写明可申专业：
#   life_med = 生物/医学/生命科学类（生物医学、生物科学、生物制药、生物信息、药学、心理学）
#   science  = 官网写 any scientific/medical discipline 或 any subject（全部理科专业可申，课程缺口交由模板打分）
_LIFE6 = ['UBMS', 'UBIO', 'UBIP', 'UBIF', 'UPHS', 'UPSY']
_SCI_ALL = ['UBMS', 'UPHS', 'UMTS', 'UENV', 'UBIP', 'UCHM', 'UAST', 'UPSY', 'UBIF', 'UBIO', 'UAPH', 'UAMA', 'UASC', 'UFMA']
NEURO_ALLOW = {
    # 官网：neuroscience or related biological science（示例含 physiology/psychology/pharmacology/biochemistry）
    'UCL-BMS': _LIFE6, 'UCL-CLIN': _LIFE6, 'KCL-NEURO': _LIFE6,
    # 官网：any scientific discipline（Oxford 两个 MSc 均写 any science discipline）
    'OXF-NEU': _SCI_ALL, 'OXF-CTN': _SCI_ALL, 'IMP-TN': _SCI_ALL,
    # 官网认可学科明列 psychology、neuroscience、physiology、pharmacology、biochemistry、genetics、medicine、statistics 等
    'CAM-BTN': ['UBMS', 'UBIO', 'UBIP', 'UBIF', 'UPHS', 'UPSY', 'UAST'],
    # 官网：regardless of undergraduate discipline / any subject（不限本科背景）
    'CAM-BHD': _SCI_ALL, 'CAM-CGNEU': _SCI_ALL, 'JHU-NEURO': _SCI_ALL, 'TC-NEUROED': _SCI_ALL, 'BU-ANAT': _SCI_ALL,
    # 官网：2:1 in an appropriate subject（未单列，按生命科学/神经科学相关放行）
    'IMP-EXN': _LIFE6,
    # UCL 认知神经：官网 Welcome psychology, neuroscience, medicine, linguistics, biomedical science 等
    'UCL-CNS': _LIFE6,
    # Georgetown：先修可从 biochemistry/bioinformatics/cell & molecular biology/cognitive science/CS/neuroscience/physics/psychology 中任选
    'GU-NEURO': ['UBMS', 'UBIO', 'UBIP', 'UBIF', 'UPHS', 'UCHM', 'UPSY', 'UAPH'],
    # 港城大：Life Science / Bioengineering / Psychology / Medicine / Dentistry / Veterinary / Biostatistics or related
    'CITYU-NEURO': ['UBMS', 'UBIO', 'UBIP', 'UBIF', 'UPHS', 'UPSY', 'UAST'],
    # NUS HPP：psychology / physiology / neuroscience 相关学士
    'NUS-HPP': ['UBMS', 'UBIO', 'UPHS', 'UPSY'],
}
for _tid, _ms in NEURO_ALLOW.items():
    for _m in _ms:
        if _tid not in ALLOW[_m]:
            ALLOW[_m].append(_tid)

# ---- HCI / 行为科学项目的跨专业准入（2027-01-02 复核官网）----
# CMU MHCI：官网 “We do not require specific degrees or backgrounds … design, social sciences, business, CS and more” → 不限专业
# UW MHCID：研究生院最低要求仅本科学位 + GPA 3.0，不限专业
# Warwick BES (Science Track)：面向定量取向学科（Psychology、Sociology、Mathematics、Engineering、Physics 等），欢迎任何 2:1（但需数学不畏惧）
# Edinburgh Design Informatics：认可学科含 computer science, informatics, AI, physics, engineering, psychology, philosophy, linguistics, neuroscience
for _m in ALLOW:
    for _tid in ['CMU-MHCI', 'UW-MHCID']:
        if _tid not in ALLOW[_m]:
            ALLOW[_m].append(_tid)
for _m in ['UAST', 'UAMA', 'UASC', 'UFMA', 'UMTS', 'UAPH', 'UPSY']:
    if 'WAR-BES' not in ALLOW[_m]:
        ALLOW[_m].append('WAR-BES')
if 'ED-DI' not in ALLOW['UMTS']:
    ALLOW['UMTS'].append('ED-DI')
if 'GT-MS-HCI' not in ALLOW['UBIF']:
    ALLOW['UBIF'].append('GT-MS-HCI')   # GT MS-HCI 官网：设计/计算/行为研究（心理）等相关背景；生物信息含编程与数据方向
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
    'scope': '覆盖英国（谢菲尔德、曼彻斯特、南安普顿、国王学院、利兹、华威 + G5 五校：牛津、剑桥、帝国理工、LSE、UCL）、美国、中国香港、新加坡共 %d 所大学的 %d 个理科硕士项目，面向生命与自然科学学院（AoLNS）10 个专业与数学与物理学院（SMP）4 个专业。' % (len(set(t['uni'] for t in T)), len(T)),
    'method': '匹配度 = Σ(权重 × min(本科等级 / 要求等级, 1)) / Σ权重 × 100；A ≥85 且无重大缺口，B ≥70 且重大缺口 ≤1，C ≥55，其余 D。等级 0-2 仅表示本科课程覆盖，不代表录取概率。',
    'categories': CATS,
    'cat_order': CAT_ORDER,
    'majors': majors_out,
    'targets': targets_out,
}
# P1：画像学分化证据 + 成绩/语言门槛结构化
import p1_enrich as _P1
_P1.enrich('smasters', out['majors'], out['targets'])
with open(os.path.join(ROOT, 'data', 'smasters.json'), 'w', encoding='utf-8') as f:
    json.dump(out, f, ensure_ascii=False, indent=1)
with open(os.path.join(ROOT, 'data', 'smasters.js'), 'w', encoding='utf-8') as f:
    f.write('window.SMASTERS_DATA = ' + json.dumps(out, ensure_ascii=False) + ';')

print('targets', len(T), 'majors', len(MAJORS), 'unis', len(set(t['uni'] for t in T)))
for m in majors_out:
    print(m['code'], m['dist'])