#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""把《26-27 全专业导览图》PDF 的 OCR / 文本层提取结果整合为 data/guide.json。

原始中间文件放在 scripts/guide_raw/：
  stats_tables_all.json  52 张「25-26 学年均分情况」统计表（PDF 文本层精确解析）
  cards_final.json       52 张专业卡片的 先修课 / 额外录取要求 / 2+利物浦可选专业 / 往年录取分数
  mm_blocks4.json        53 个思维导图块（掌握知识 / 对应行业 / 常见职业 / 申研方向 / 所需特质）
"""
import json, os, re, unicodedata

HERE = os.path.dirname(os.path.abspath(__file__))
RAW = os.path.join(HERE, 'guide_raw')
OUT = os.path.join(HERE, '..', 'data')

# 统计表 / 卡片索引（按 PDF 版面 page, y, x 排序 0..51）→ programmes.json 专业代码
TABLE_CODES = {
    0: 'UHRP', 1: 'UACC', 2: 'UBAD', 3: 'UDIM', 4: 'UASC', 5: 'UAMA', 6: 'UFMA', 7: 'UAPH',
    8: 'UECO', 9: 'UECF', 10: 'UIMS', 11: 'UIBL', 13: 'UIDS', 14: 'UARC', 15: 'UUPD',
    16: 'UCEN-CEE', 17: 'UCEN-IAEM', 18: 'UCST', 19: 'UEST', 20: 'UTEL', 21: 'UEEA', 22: 'UBMS',
    23: 'UBIO', 24: 'UBIF', 25: 'UENV', 26: 'UMTS', 27: 'UDMT', 28: 'UMRS', 29: 'UICS',
    30: 'UAST', 31: 'UCHM', 32: 'UPHS', 33: 'UBIP', 34: 'UAIT-SIP', 35: 'UDMA', 36: 'UIME',
    37: 'UMSE', 38: 'UDSB', 39: 'UINT', 40: 'USCM', 41: 'UATE', 42: 'UFLM', 43: 'URBE',
    44: 'UAIT-TC', 45: 'UIRL', 46: 'UCHS', 47: 'UEAL', 48: 'UCAM', 49: 'UENF', 50: 'UTRI', 51: 'UENC',
}
# 土木两张方向卡片共用同一条「大三 / 大四」统计表（索引 12）
SHARED_TAIL = {12: ['UCEN-CEE', 'UCEN-IAEM']}

# 思维导图块索引 → 专业代码（20 为土木两方向共用）
MM_CODES = {
    0: 'UFDA', 1: 'UACC', 2: 'UECO', 3: 'UDIM', 4: 'UIBL', 5: 'UBAD', 6: 'UHRP', 7: 'UECF',
    8: 'UIMS', 9: 'UTEL', 10: 'UDMA', 11: 'UDMT', 12: 'UFLM', 13: 'UCST', 14: 'UMRS',
    15: 'UEST', 16: 'UICS', 17: 'UEEA', 18: 'UAIT-SIP', 19: 'UARC', 21: 'UIDS', 22: 'UUPD',
    23: 'UATE', 24: 'URBE', 25: 'USCM', 26: 'UINT', 27: 'UIME', 28: 'UMSE', 29: 'UDSB',
    30: 'UAIT-TC', 31: 'UTRI', 32: 'UCAM', 33: 'UASC', 34: 'UAPH', 35: 'UCHS', 36: 'UAMA',
    37: 'UFMA', 38: 'UENC', 39: 'UEAL', 40: 'UIRL', 41: 'UENF', 42: 'UESG', 43: 'UPSY',
    44: 'UPHS', 45: 'UCHM', 46: 'UENV', 47: 'UBIO', 48: 'UBIP', 49: 'UBIF', 50: 'UMTS',
    51: 'UAST', 52: 'UBMS',
}
MM_SHARED = {20: ['UCEN-CEE', 'UCEN-IAEM']}

CJK = r'\u3000-\u303f\u4e00-\u9fff\uff00-\uffef'


def clean(s):
    if not s:
        return ''
    s = str(s).replace('\x01', '').replace('Al', 'AI').replace('決', '决')
    s = re.sub(r'\s+', ' ', s).strip()
    s = re.sub(r'(?<=[' + CJK + r']) (?=[' + CJK + r'])', '', s)
    if re.search(r'[\u4e00-\u9fff]', s):
        s = s.replace(',', '，').replace(';', '；').replace(':', '：')
        s = s.replace('(', '（').replace(')', '）')
    return s


# 少量 OCR 识别错误的定点修正（已对照原图核对）
FIX_TEXT = [
    ('算法与优 络安全方向', '算法与优化方向）/（网络安全方向'),
    ('BEng土木工程', 'BEng 土木工程'),
    ('BEng智能建筑', 'BEng 智能建筑'),
    ('CLTO21', 'CLT021'),
    ('对于母语为非汉语的国际生及港澳台学生,需要通过翻译专业安 语水平考试6级',
     '母语非汉语的国际生及港澳台学生需通过翻译专业安排的能力测试,或汉语水平考试 HSK 6 级'),
    ('2+1+1利物浦可选专业:', '2+1+1 利物浦可选专业'),
    ('2+利物浦可选专业:', '2+利物浦可选专业'),
]


def fix_text(s):
    for a, b in FIX_TEXT:
        s = s.replace(a, b)
    return s


# 卡片字段人工校订（对照原图）
CARD_PATCH = {
    'UCEN-CEE': {'liverpool': 'BEng 土木工程（土木与环境工程方向）/ BEng 智能建筑（智能建筑与工程管理方向）'},
    'UCEN-IAEM': {'liverpool': 'BEng 土木工程（土木与环境工程方向）/ BEng 智能建筑（智能建筑与工程管理方向）'},
    'UDSB': {'liverpool': 'BEng 数据科学与大数据技术（当代创业学）'},
    'USCM': {'liverpool': 'BSc 智能供应链与当代创业学'},
    'UAIT-TC': {'liverpool': 'BEng 人工智能（高级工业人工智能）'},
    'UTRI': {'extra': '母语非汉语的国际生及港澳台学生需通过翻译专业安排的能力测试，或汉语水平考试 HSK 6 级'},
    'UBIO': {'liverpool': 'BSc 微生物学与感染理学 / BSc 生物科学 / BSc 生物化学'},
    'UAST': {'liverpool': '无'},
    'UDMA': {'liverpool': '无'}, 'UIME': {'liverpool': '无'}, 'UMSE': {'liverpool': '无'},
    'UATE': {'liverpool': '无'}, 'UFLM': {'liverpool': '无'}, 'UCHS': {'liverpool': '无'},
}

# 思维导图块补充（原图该块缺少对应字段，或 OCR 未能识别）
MM_PATCH = {
    'UAIT-TC': {
        'knowledge': '“技术+商业”双核驱动的 AI 体系：核心 AI 算法层（机器学习/深度学习/计算机视觉/NLP）；工业级实战应用（企业导师带队的真实项目研发）；技术商业化落地与创业者管理思维',
        'industry': 'AI 大模型与 AIGC 独角兽企业、头部互联网大厂（核心业务化线）、智能制造与自动驾驶产业、智慧医疗、金融科技、以及高科技创投领域（VC/PE）',
        'career': '',
        'postgrad': '',
        'traits': '前沿导向的 AI 技术敏锐度；顶级的跨学科协同与产业落地能力；在数智化产业变局中创新破局的技术领导力',
    },
}

FIELD_MAP = {
    '掌握知识': 'knowledge', '对应行业': 'industry', '常见职业': 'career',
    '申研方向': 'postgrad', '所需特质': 'traits',
}
SCORE_KEYS = {'25-6': '25-26', '24-5': '24-25', '23-4': '23-24', '22-3': '22-23'}


def norm_scores(sc):
    out = {}
    for k, v in (sc or {}).items():
        k2 = SCORE_KEYS.get(k, k)
        try:
            v2 = float(v)
        except (TypeError, ValueError):
            v2 = None
        out[k2] = v2
    for k in ('25-26', '24-25', '23-24', '22-23'):
        out.setdefault(k, None)
    return out


def main():
    stats = json.load(open(os.path.join(RAW, 'stats_tables_all.json'), encoding='utf-8'))
    cards = json.load(open(os.path.join(RAW, 'cards_final.json'), encoding='utf-8'))
    blocks = json.load(open(os.path.join(RAW, 'mm_blocks4.json'), encoding='utf-8'))

    T = sorted(stats, key=lambda t: (t['page'], t['y'], t['x']))
    out = {'source': '《26-27 全专业导览图》PDF', 'generated': '2027-01-01', 'programmes': {}}

    def P(code):
        return out['programmes'].setdefault(code, {})

    # 1) 统计表
    for i, t in enumerate(T):
        rows = [{'year': r['year'], 'avg': r.get('avg'), 'n': r.get('n'),
                 'bands': r.get('bands'), 'fail': r.get('fail')} for r in t['rows']]
        if i in SHARED_TAIL:
            for c in SHARED_TAIL[i]:
                P(c)['stats_tail'] = rows
        elif i in TABLE_CODES:
            P(TABLE_CODES[i])['stats'] = rows
    for c, d in out['programmes'].items():
        if d.get('stats_tail'):
            d['stats'] = (d.get('stats') or []) + d.pop('stats_tail')

    # 2) 卡片字段
    for i, code in TABLE_CODES.items():
        c = cards.get(str(i), {})
        d = P(code)
        d['prereq'] = clean(fix_text(c.get('prereq', ''))) or '无'
        d['extra'] = clean(fix_text(c.get('extra', ''))) or '无'
        liv = clean(fix_text(c.get('liver', '')))
        d['liverpool'] = liv if liv and liv != '无' else '无'
        d['scores'] = norm_scores(c.get('scores'))
        for k, v in CARD_PATCH.get(code, {}).items():
            d[k] = v
        # 土木两个方向合并：先修/额外/往年均共用，统计表上半段来自各自方向卡片
        if code == 'UCEN-CEE':
            # 无独立 24-25 分数（原卡片为空），保持 None
            pass

    # 3) 思维导图
    for j, b in enumerate(blocks):
        codes = [MM_CODES[j]] if j in MM_CODES else MM_SHARED.get(j, [])
        if not codes:
            continue
        f = b.get('fields', {})
        mm = {en: clean(f.get(cn, '')) for cn, en in FIELD_MAP.items()}
        for code in codes:
            P(code)['mm'] = dict(mm)
    for code, patch in MM_PATCH.items():
        P(code).setdefault('mm', {}).update(patch)

    # 清理空字段、规范键
    for code, d in list(out['programmes'].items()):
        mm = d.get('mm')
        if mm is not None:
            mm2 = {k: v for k, v in mm.items() if v}
            if mm2:
                d['mm'] = mm2
            else:
                d.pop('mm', None)

    os.makedirs(OUT, exist_ok=True)
    with open(os.path.join(OUT, 'guide.json'), 'w', encoding='utf-8') as f:
        json.dump(out, f, ensure_ascii=False, indent=1)
    with open(os.path.join(OUT, 'guide.js'), 'w', encoding='utf-8') as f:
        f.write('window.GUIDE_DATA = ' + json.dumps(out, ensure_ascii=False, separators=(',', ':')) + ';\n')
    print('codes with card/stats:', len(out['programmes']))
    print('with stats:', sum(1 for d in out['programmes'].values() if d.get('stats')))
    print('with mm:', sum(1 for d in out['programmes'].values() if d.get('mm')))
    missing = set(p['code'] for p in json.load(open(os.path.join(OUT, 'programmes.json'), encoding='utf-8'))['programmes']) - set(out['programmes'])
    print('no guide data:', sorted(missing))


if __name__ == '__main__':
    main()
