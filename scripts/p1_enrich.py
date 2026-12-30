# -*- coding: utf-8 -*-
"""P1 数据增强（三个 build 脚本共用）
1) evidence(page, major_code)：把 programmes.json 的模块列表按页内能力类别做关键词归类，
   输出每类「必修关联学分 r / 选修池上限学分 o / 关联课程清单 c（最多 12 门）」。
   说明：同一门课可同时被多类关键词命中（例如 Engineering Mathematics 同时计入 M 与统计类），
   因此学分是「关联学分（可重叠）」，不是排他学分；用途是给 0–2 画像是供课程级溯源与选修池上限。
   关键词支持负关键词排除（NEGKEYS），并按 2026-12-30 漂移复核结论修正了以下误命中：
   电磁/电磁学归 E 而非 S；smasters 的裸 'analysis' 收窄为各数学分析课（避免把 Pharmaceutical
   Analysis 类课程计入数学）；'physic'→'physics' 并对物理化学/药代动力学/bridging 通识课加负关键词；
   高分子/生物材料不计入生物类；FYP（毕业设计，含 BUS303/MTH301 二选一形式）按必修计且只计一次。
   已知盲区：programmes.json 的 stages 仅含 Stage 2–4，Stage 1（大一）的数学/物理等基础课
   不在扫描范围内（相关画像与 evidence 的差异在 audit_matches.py 的 DRIFT_ACK 中注明）。
2) parse_grade(gpa_lang)：把自由文本的成绩/语言门槛抽成结构化字段：
   cls（学位等级）/ ielts / toefl / gpa（仅摘录原文出现的数字）。
"""
import json, os, re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
with open(os.path.join(ROOT, 'data', 'programmes.json'), encoding='utf-8') as _f:
    _PDATA = json.load(_f)
BY_CODE = {p['code']: p for p in _PDATA['programmes']}

KEYWORDS = {
    'masters': {
        'M': ['mathematics', 'calculus', 'linear algebra', 'probability', 'statistics', 'statistical',
              'numerical', 'optimisation', 'optimization', 'discrete math', 'quantitative method',
              '工程数学', '数学', '微积分', '线性代数', '概率', '统计', '数值', '优化', '最优化', '运筹'],
        'P': ['programming', 'python', 'java', 'c++', 'object-oriented', 'software engineering',
              '程序设计', '编程', '面向对象', '软件工程'],
        'D': ['data structure', 'algorithm', 'operating system', 'computer architecture', 'computer system',
              'database', 'networking', 'network', 'compiler',
              '数据结构', '算法', '操作系统', '体系结构', '数据库', '网络', '编译'],
        'A': ['artificial intelligence', 'machine learning', 'deep learning', 'neural', 'computer vision',
              'natural language', 'generative', 'data mining', 'big data', 'data analytics', 'data science',
              'pattern recognition', 'reinforcement learning',
              '人工智能', '机器学习', '深度学习', '计算机视觉', '自然语言', '生成式', '数据挖掘',
              '大数据', '数据分析', '模式识别', '强化学习'],
        'E': ['circuit', 'electronics', 'electronic', 'electrical', 'electromagnet', '电路', '电子', '电磁'],
        'S': ['signal', 'communication', 'antenna', 'microwave', 'wireless', 'dsp',
              '信号', '通信', '微波', '天线'],
        'R': ['mechanical', 'robot', 'control', 'manufacturing', 'mechatronic', 'thermodynamics',
              'fluid', 'automotive', 'vibration',
              '机械', '机器人', '控制', '制造', '机电', '热力学', '流体', '振动'],
        'I': ['vlsi', 'integrated circuit', 'semiconductor', 'microelectronics', 'cmos', 'fpga',
              'ic design', 'ic technology', '集成电路', '半导体', '微电子', '芯片', '超大规模'],
        'C': ['chemical', 'chemistry', 'cataly', 'polymer', 'chem', 'process engineering',
              '化学', '化工', '催化', '高分子', '反应工程', '过程设备'],
        'B': ['embedded', 'microprocessor', 'microcontroller', 'real-time', 'plc',
              '嵌入式', '微处理器', '单片机', '实时', '可编程逻辑'],
    },
    'bmasters': {
        'Q': ['quantitative', 'statistic', 'econometric', 'mathematics', 'calculus', 'linear algebra',
              'probability', 'analytical', 'forecasting', 'modelling', 'modeling',
              'optimisation', 'optimization',
              '定量', '统计', '数学', '计量', '概率', '运筹', '预测', '建模', '量化'],
        'E': ['econom', '经济'],
        'F': ['financ', 'investment', 'banking', 'asset', 'portfolio', 'valuation', 'risk',
              '金融', '投资', '银行', '证券', '估值', '风险', '财务'],
        'A': ['accounting', 'audit', 'tax', '会计', '审计', '税务', '财务报告', '财务报表'],
        'M': ['management', 'organisation', 'organization', 'leadership', 'entrepreneur', 'strategy', 'strategic',
              'supply chain', 'logistics', 'operations',
              '管理', '战略', '运营', '供应链', '物流', '创业', '组织'],
        'K': ['marketing', 'consumer', 'brand', 'advertis', 'retail',
              '市场', '营销', '消费者', '品牌', '广告', '零售'],
        'D': ['data', 'analytics', 'programming', 'python', 'machine learning', 'artificial intelligence',
              'information system', 'database', 'digital',
              '数据', '分析', '编程', '信息系统', '数字化', '人工智能'],
        'R': ['research', 'dissertation', 'final year project', 'methodology', 'thesis',
              '研究', '论文', '毕业设计', '方法论', '调研'],
    },
    'smasters': {
        'B': ['biolog', 'biomed', 'biochem', 'cell', 'molecul', 'genetic', 'genom', 'physiolog', 'anatomy',
              'microbiolog', 'immunolog', 'pharmacolog', 'neuro', 'cancer', 'disease', 'zoolog', 'botan',
              '生物', '细胞', '分子', '遗传', '基因', '生理', '解剖', '微生物', '免疫', '药理',
              '神经', '疾病', '医学', '蛋白'],
        'C': ['chem', 'cataly', 'polymer', 'spectro', 'synthes',
              '化学', '催化', '高分子', '合成', '光谱', '分析化学'],
        'P': ['physics', 'quantum', 'mechanics', 'electromagnet', 'thermodynam', 'optic', 'laser',
              'semiconductor', 'astronom',
              '物理', '量子', '力学', '电磁', '热力学', '光学', '激光', '半导体', '天文'],
        'M': ['mathematic', 'calculus', 'linear algebra', 'algebra', 'geometry', 'number theory',
              'real analysis', 'complex analysis', 'functional analysis', 'mathematical analysis',
              '数学', '微积分', '线性代数', '几何', '代数', '概率论', '数论', '方程', '优化',
              '实分析', '复分析', '泛函分析', '数学分析'],
        'S': ['statistic', 'probability', 'regression', 'data analysis', 'data science', 'machine learning',
              'bayesian', 'stochastic', 'actuarial', 'experimental design',
              '统计', '概率', '回归', '数据分析', '数据科学', '机器学习', '贝叶斯', '随机', '精算', '计量',
              '实验设计'],
        'D': ['programming', 'python', 'java', 'c++', 'algorithm', 'data structure', 'database',
              'comput', 'informatic',
              '编程', '程序设计', '算法', '数据结构', '数据库', '计算机', '信息学', '软件'],
        'E': ['environment', 'ecology', 'climate', 'geograph', 'earth', 'sustainab', 'pollution',
              'conservation', 'biodiversity',
              '环境', '生态', '气候', '地理', '地球', '可持续', '污染', '保护', '生物多样'],
        'R': ['research', 'experimental', 'laboratory', 'dissertation', 'final year project',
              '实验', '研究方法', '论文', '毕业设计', '科研'],
    },
}

# 负关键词：命中正关键词但同时命中负关键词的模块不计入该类。
# 来源：2026-12-30 漂移复核（data/match_audit.md）确认的误命中案例。
NEGKEYS = {
    'smasters': {
        # P（物理）：物理化学属化学；药代动力学（"力学"字面）属药学；bridging 通识课不构成物理能力
        'P': ['物理化学', '药剂物理化学', 'pharmacokinetic', 'pharmacodynam', '药代动力学',
              'bridging', 'entrepreneurship'],
        # B（生物/医学）：高分子/聚合物/生物材料属材料类
        'B': ['高分子', 'polymer', '生物材料', 'biomaterial'],
    },
}


def _modules(pcode):
    p = BY_CODE.get(pcode)
    if not p:
        return []
    out = []
    seen_fyp = False
    for st in p.get('stages', []):
        for m in st.get('modules', []):
            code = m.get('code') or ''
            if code.startswith('CLT'):
                continue  # 中文语言课不计入能力
            title = m.get('title') or ''
            zh = m.get('zh') or ''
            text = (title + ' ' + zh).lower()
            is_fyp = ('final year project' in text) or ('毕业设计' in text)
            if is_fyp:
                # FYP 是毕业必做（部分专业以 BUS303/MTH301 二选一形式出现）：
                # 视为必修、只计一次，避免"二选一"结构把 FYP 误判为纯选修。
                if seen_fyp:
                    continue
                seen_fyp = True
                out.append(dict(code=code, name=zh or title, en=title, text=text,
                                credits=float(m.get('credits') or 0),
                                opt=False, stage=st.get('stage')))
                continue
            out.append(dict(code=code, name=zh or title, en=title,
                            text=text,
                            credits=float(m.get('credits') or 0),
                            opt=(m.get('gtype') == 'optional'),
                            stage=st.get('stage')))
    return out


def evidence(page, pcode):
    """返回 {cat: {r: 必修关联学分, o: 选修池关联学分, c: [[code, 中文名, 学分, 'C'|'O'], ...]}}"""
    mods = _modules(pcode)
    kws = KEYWORDS[page]
    negs = NEGKEYS.get(page, {})
    ev = {}
    for cat, ks in kws.items():
        neg = negs.get(cat, [])
        comp, opt = [], []
        for m in mods:
            if any(k in m['text'] for k in ks) and not any(nk.lower() in m['text'] for nk in neg):
                (opt if m['opt'] else comp).append(m)
        ev[cat] = dict(
            r=round(sum(m['credits'] for m in comp), 1),
            o=round(sum(m['credits'] for m in opt), 1),
            c=[[m['code'], m['name'], m['credits'], ('O' if m['opt'] else 'C')] for m in (comp + opt)][:12],
        )
    return ev


_CLS_PATTERNS = [
    (r'High 2:1', 'High 2:1'), (r'2:1', '2:1'), (r'2:2', '2:2'), (r'一等', '一等'),
    (r'First[- ]class', 'First'), (r'Good II\.i', 'Good II.i'), (r'Upper Second', '2:1'),
    (r'2\s*等', '2 等'), (r'second[- ]class', '2 等'), (r'II\.i', 'II.i'),
]


def parse_grade(text):
    t = text or ''
    g = {}
    for pat, norm in _CLS_PATTERNS:
        if re.search(pat, t, flags=re.I):
            g['cls'] = norm
            break
    ielts = re.findall(r'(?:IELTS|雅思)\s*(?:overall\s*)?([0-9](?:\.[0-9])?)', t)
    if ielts:
        g['ielts'] = max(ielts, key=float)
    toefl = re.findall(r'(?:TOEFL|托福)\s*(?:iBT\s*)?(\d{2,3})', t)
    if toefl:
        g['toefl'] = str(max(int(x) for x in toefl))
    gpa = re.findall(r'GPA\s*([0-9](?:\.[0-9]+)?)', t)
    if gpa:
        g['gpa'] = gpa[0]
    return g


def enrich(page, majors, targets):
    """就地给 majors 加 evidence、给 targets 加 grade。"""
    for m in majors:
        m['evidence'] = evidence(page, m['code'])
    for t in targets:
        g = parse_grade(t.get('gpa_lang') or '')
        if g:
            t['grade'] = g
    return majors, targets