# -*- coding: utf-8 -*-
"""把审计发现的缺失模块合并回 programmes.json（只处理指定专业），并更新 stats。

用法： python3 merge_curricula.py --dry-run
"""
import argparse, json, os, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from audit_curricula import scan, stage_for           # noqa: E402

ROOT = os.path.expanduser('~/Documents/Major')
SITE_JSON = os.path.join(ROOT, 'website', 'data', 'programmes.json')

TARGETS = ['UAIT-TC', 'UDSB', 'UMSE', 'URBE', 'UIME', 'UINT', 'USCM']

ZH = {
    'DTS207TC': '数据库开发与设计',
    'DTS201TC': '模式识别与计算机视觉',
    'DTS202TC': '并行计算基础',
    'DTS209TC': '信号与图像处理',
    'DTS208TC': '数据分析与可视化',
    'DTS206TC': '应用线性统计模型',
    'AIP301TC': '机器学习',
    'ENT301TC': '顶点项目',
    'ENT302TC': '创新创业前沿实践',
    'MES208TC': '射频工程与应用电磁学',
    'MES210TC': '连续与离散时间信号与系统',
    'MES211TC': '半导体存储器件与电路',
    'RBE207TC': '微处理器与嵌入式计算机系统',
    'RBE211TC': '动态系统',
    'RBE208TC': '人工智能控制系统的理论与实践',
    'RBE210TC': '机器学习的数学基础',
    'MFE208TC': '增材制造',
    'IOT213TC': '射频工程与 RFID',
    'IOT214TC': '嵌入式系统',
    'IFB219TC': '数字营销',
    'ADS204TC': '最优化方法',
    'CSI205TC': '网络与分布式计算',
    'ISA202TC': '多智能体系统',
    'ISA203TC': '自动驾驶中的人工智能',
    'ISA204TC': '医疗健康与生物医学工程中的人工智能',
    'ISA205TC': '人工智能在 XR、游戏与娱乐产业中的应用',
    'ISA206TC': '多模态数据人工智能',
    'ENT208TC': '行业准备度',
}

# 补录说明（写进 stage.notes）
STAGE_NOTES = {
    ('URBE', 3): ['可选模块仅需从下列三门中选 1 门（5 学分）：MFE201TC / RBE208TC / RBE210TC；具体路径以学院公告为准。'],
}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--dry-run', action='store_true')
    args = ap.parse_args()

    data = json.load(open(SITE_JSON, encoding='utf-8'))
    progs = {p['code']: p for p in data['programmes']}

    # 全局中文词典
    zh = dict(ZH)
    for p in data['programmes']:
        for st in p.get('stages', []):
            for m in st.get('modules', []):
                if m.get('zh'):
                    zh.setdefault(m['code'], m['zh'])

    report = []
    for code in TARGETS:
        p = progs.get(code)
        if not p:
            continue
        path = os.path.join(ROOT, next(f for f in os.listdir(ROOT)
                                       if f.startswith(code) and f.endswith('.pdf')))
        rows, headings = scan(path)
        pos = {}
        for i, r in enumerate(rows):
            pos.setdefault(r['code'], i)
        rows_by_code = {}
        for r in rows:
            rows_by_code.setdefault(r['code'], r)

        known = {m['code'] for st in p['stages'] for m in st['modules']}
        added = []
        for r in rows:
            if r['code'] in known or not r['credit']:
                continue
            st_no = stage_for(r, headings)
            if st_no is None:
                continue
            stage = next((s for s in p['stages'] if s['stage'] == st_no), None)
            if stage is None:
                continue
            mod = {
                'code': r['code'],
                'title': r['title'],
                'credits': float(r['credit']),
                'mandatory': r['mandatory'],
                'degree': r['degree'],
                'prereq': r['prereq'],
                'semester': r['semester'],
                'shared': r['shared'].upper().startswith('S'),
                'group': 'Compulsory Modules' if r['gtype'] == 'compulsory' else 'Optional Modules',
                'gtype': r['gtype'],
                'zh': zh.get(r['code'], ''),
                'key': r['code'],
            }
            # 去重（同一代码在本专业多张表中重复出现）
            if any(m['code'] == mod['code'] for m in stage['modules']):
                continue
            if any(m['code'] == mod['code'] for sn, m in added if sn == st_no):
                continue
            added.append((st_no, mod))

        for st_no, mod in added:
            stage = next(s for s in p['stages'] if s['stage'] == st_no)
            stage['modules'].append(mod)
            stage.setdefault('notes', [])
        # 按 PDF 顺序稳定排序
        for stage in p['stages']:
            if not stage.get('modules'):
                continue
            stage['modules'] = [m for _, m in sorted(
                enumerate(stage['modules']),
                key=lambda im: (pos.get(im[1]['code'], 10 ** 6), im[0]))]
            stage['notes'] = [n for n in stage.get('notes', []) if n]

        for (c, sn), notes in STAGE_NOTES.items():
            if c == code:
                stage = next((s for s in p['stages'] if s['stage'] == sn), None)
                if stage is not None:
                    stage['notes'] = list(dict.fromkeys(stage.get('notes', []) + notes))

        mods = sum(len(s['modules']) for s in p['stages'])
        comp = sum((m['credits'] or 0) for s in p['stages'] for m in s['modules']
                   if m['gtype'] == 'compulsory')
        p.setdefault('stats', {})
        p['stats']['modules'] = mods
        p['stats']['compulsory_credits'] = round(comp, 2)
        report.append((code, len(added), mods, comp))

    for r in report:
        print(f'{r[0]}: 新增 {r[1]} 门，共 {r[2]} 门，必修 {r[3]} 学分')

    # 统一分组标题：选修沿用该阶段最长的带规则 group；ENT 模块归入 Minor
    for code in TARGETS:
        p = progs.get(code)
        if not p:
            continue
        for stage in p['stages']:
            groups = [m['group'] for m in stage['modules'] if m['gtype'] == 'optional']
            if groups:
                g = max(groups, key=len)
                for m in stage['modules']:
                    if m['gtype'] == 'optional' and len(m['group']) < len(g):
                        m['group'] = g
            for m in stage['modules']:
                if m['code'].startswith('ENT') and m.get('degree') == 'D2' and m['gtype'] == 'compulsory':
                    m['group'] = 'Minor (Contemporary Entrepreneurialism)'
            stage['notes'] = [n for n in stage.get('notes', [])
                              if n != 'Minor (Contemporary Entrepreneurialism)']

    if not args.dry_run:
        data['generated'] = '2026-12-18'
        with open(SITE_JSON, 'w', encoding='utf-8') as fh:
            json.dump(data, fh, ensure_ascii=False, indent=1)
        js = os.path.join(os.path.dirname(SITE_JSON), 'programmes.js')
        with open(js, 'w', encoding='utf-8') as fh:
            fh.write('window.MAJOR_DATA = ' + json.dumps(data, ensure_ascii=False) + ';')
        print('written', SITE_JSON, 'and', js)


if __name__ == '__main__':
    main()