# -*- coding: utf-8 -*-
"""匹配质量审计脚本
- 用与前端一致的公式复算三页（工科 masters / 商科 bmasters / 理科 smasters）的等级与分数
- 输出 data/match_audit.md：
  1) 各页规模、A 等级饱和率、100 分组合占比
  2) A/B 等级但 note 含负面措辞（跨度大/不建议/不匹配…）的「乐观矛盾」组合
  3) C/D 等级但 note 含强正面措辞（最对口/完全对口/直接匹配…）的「悲观矛盾」组合
  4) 学分门槛（ECTS）项目、CONV 转换型项目清单
用法：python3 scripts/audit_matches.py
"""
import json, os, re
from collections import defaultdict

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(ROOT, 'data')

# 与 masters.html / bmasters.html / smasters.html 的 COMP 保持一致（仅 NEU-CS 特判使用）
COMP = ['UCST', 'UICS', 'UAIT-TC', 'UAIT-SIP', 'UDSB', 'UDMT', 'UINT']

NEG = ['跨度大', '不建议', '不匹配', '不适用', '很难', '难度大', '慎申', '不适合', '需谨慎']
POS = ['最对口', '完全对口', '直接匹配', '最匹配', '首选', '最强', '完全匹配']

PAGES = [
    ('masters', '工科硕士匹配', 'masters.json'),
    ('bmasters', '商科硕士匹配', 'bmasters.json'),
    ('smasters', '理科硕士匹配', 'smasters.json'),
]


def evaluate(m, t):
    """复刻前端 evaluate()：返回 (level, score)。exclude→X；NEU-CS 特判；workexp → 降级。"""
    if m['code'] in (t.get('exclude') or []):
        return 'X', None
    if t.get('restrict') and m['code'] not in t['restrict']:
        return 'D', None
    if t['id'] == 'NEU-CS':
        is_comp = m['code'] in COMP
        return ('B', 85) if is_comp else ('A', 98)
    req, w = t.get('req') or {}, t.get('weights') or {}
    acc = 0.0
    wsum = 0.0
    severe = 0
    for k, wt in w.items():
        r = req.get(k, 0) or 0
        if not r:
            continue
        lv = m['profile'].get(k, 0) or 0
        acc += wt * min(lv / r, 1.0)
        wsum += wt
        if lv < r and wt >= 15 and lv <= r - 1:
            severe += 1
    score = round(acc / wsum * 100) if wsum else 0
    if score >= 85 and severe == 0:
        lv = 'A'
    elif score >= 70 and severe <= 1:
        lv = 'B'
    elif score >= 55:
        lv = 'C'
    else:
        lv = 'D'
    extra = []
    if t.get('workexp_noncomputing') and m['code'] not in t['workexp_noncomputing']:
        extra.append('workexp')
        if lv in ('A', 'B'):
            lv = 'C'
    if lv == 'A' and extra:
        lv = 'B'
    return lv, score


def has_any(text, kws):
    return [k for k in kws if k in text]


def audit():
    lines = []
    lines.append('# 匹配质量审计报告（自动生成）\n')
    lines.append('> 由 `scripts/audit_matches.py` 生成；公式与前端 `evaluate()` 一致（score = Σ w·min(学生档/要求档,1)/Σw×100）。\n> 说明：矛盾清单基于 note 关键词扫描 + 复算等级自动生成，note 常同时覆盖多个专业（例如「A 最对口；B 跨度大」），因此清单是**人工复核候选**，不等于已确认错误。\n')
    summary = []
    for key, title, fn in PAGES:
        d = json.load(open(os.path.join(DATA, fn), encoding='utf-8'))
        majors, targets = d['majors'], d['targets']
        pairs = []
        score_hist = defaultdict(int)
        for m in majors:
            for t in targets:
                lv, sc = evaluate(m, t)
                pairs.append((m, t, lv, sc))
                if sc is not None:
                    score_hist[round(sc / 10) * 10] += 1
        eligible = [p for p in pairs if p[2] != 'X']
        a_cnt = sum(1 for p in eligible if p[2] == 'A')
        b_cnt = sum(1 for p in eligible if p[2] == 'B')
        c_cnt = sum(1 for p in eligible if p[2] == 'C')
        d_cnt = sum(1 for p in eligible if p[2] == 'D')
        x_cnt = sum(1 for p in pairs if p[2] == 'X')
        hundred = sum(1 for p in eligible if p[3] == 100)

        # —— 矛盾扫描 ——
        opt = []
        pes = []
        for m, t, lv, sc in eligible:
            note = t.get('note') or ''
            neg = has_any(note, NEG)
            pos = has_any(note, POS)
            if lv in ('A', 'B') and neg:
                opt.append((t['id'], m['code'], lv, sc, '、'.join(neg)))
            if lv in ('C', 'D') and pos:
                pes.append((t['id'], m['code'], lv, sc, '、'.join(pos)))

        # —— 饱和项目：≥ 80% 可申专业都是 A ——
        saturated = []
        for t in targets:
            rows = [p for p in pairs if p[1]['id'] == t['id'] and p[2] != 'X']
            if not rows:
                continue
            a = sum(1 for p in rows if p[2] == 'A')
            if len(rows) >= 3 and a / len(rows) >= 0.8:
                saturated.append((t['id'], t['name_cn'], t['uni_cn'], a, len(rows)))

        credit_gate = [t['id'] for t in targets if t.get('credit_gate')]
        conv = [t['id'] for t in targets if t.get('is_conv') or t.get('tpl') == 'CONV']

        # —— 画像-学分漂移扫描（P1 evidence：必修关联学分 vs 画像等级）——
        drift = []
        for m in majors:
            evd = m.get('evidence') or {}
            for k, v in (m.get('profile') or {}).items():
                e = evd.get(k) or {}
                if v >= 1 and (e.get('r') or 0) == 0:
                    drift.append((m['code'], k, '画像 %d 但必修关联学分 0' % v))
                if v == 0 and (e.get('r') or 0) >= 5:
                    drift.append((m['code'], k, '画像 0 但有必修关联学分 %.1f' % e.get('r')))

        summary.append(dict(key=key, title=title, majors=len(majors), targets=len(targets),
                            eligible=len(eligible), a=a_cnt, b=b_cnt, c=c_cnt, d=d_cnt, x=x_cnt,
                            hundred=hundred, opt=len(opt), pes=len(pes), sat=len(saturated),
                            credit=len(credit_gate), conv=len(conv), drift=len(drift)))

        lines.append('\n## %s（`%s`）\n' % (title, fn))
        lines.append('- 专业 %d × 项目 %d；可申组合 %d（X 不适用 %d）' % (len(majors), len(targets), len(eligible), x_cnt))
        lines.append('- 等级分布：A %d（占可申 %.0f%%）/ B %d / C %d / D %d' % (
            a_cnt, (a_cnt / len(eligible) * 100 if eligible else 0), b_cnt, c_cnt, d_cnt))
        lines.append('- 100 分组合 %d 个（占可申 %.0f%%）；≥80%% 可申专业为 A 的饱和项目 %d 个' % (
            hundred, (hundred / len(eligible) * 100 if eligible else 0), len(saturated)))
        lines.append('- 学分门槛(credit_gate) 项目 %d 个；CONV 转换型 %d 个' % (len(credit_gate), len(conv)))
        if credit_gate:
            lines.append('  - credit_gate：%s' % '、'.join(credit_gate))
        if conv:
            lines.append('  - CONV：%s' % '、'.join(conv))
        lines.append('\n### 1) 乐观矛盾：A/B 等级但选校提示含负面措辞（%d 组，需人工裁决）\n' % len(opt))
        lines.append('| 项目 | 专业 | 等级 | 分数 | 提示中的措辞 |')
        lines.append('|---|---|---|---|---|')
        for r in opt[:200]:
            lines.append('| %s | %s | %s | %s | %s |' % r)
        if len(opt) > 200:
            lines.append('| … | 另有 %d 组，见脚本输出 | | | |' % (len(opt) - 200))
        lines.append('\n### 2) 悲观矛盾：C/D 等级但选校提示含强正面措辞（%d 组，需人工裁决）\n' % len(pes))
        lines.append('| 项目 | 专业 | 等级 | 分数 | 提示中的措辞 |')
        lines.append('|---|---|---|---|---|')
        for r in pes[:200]:
            lines.append('| %s | %s | %s | %s | %s |' % r)
        lines.append('\n### 3) 画像等级 vs 必修关联学分漂移（%d 条，自动归类关键词表见 scripts/p1_enrich.py，需人工复核）\n' % len(drift))
        lines.append('| 专业 | 能力类 | 漂移描述 |')
        lines.append('|---|---|---|')
        for r in drift[:120]:
            lines.append('| %s | %s | %s |' % r)
        if len(drift) > 120:
            lines.append('| … | 另有 %d 条 | |' % (len(drift) - 120))
        lines.append('\n### 4) 饱和项目（≥80%% 可申专业判 A，%d 个）\n' % len(saturated))
        lines.append('| 项目 | 中文名 | 大学 | A 数 / 可申数 |')
        lines.append('|---|---|---|---|')
        for r in saturated:
            lines.append('| %s | %s | %s | %d / %d |' % r)
        lines.append('\n分数分布（按 10 分一档，可申组合）：' + '，'.join('%d–%d: %d' % (k, k + 9, v) for k, v in sorted(score_hist.items()) if k >= 50))
    out = os.path.join(DATA, 'match_audit.md')
    with open(out, 'w', encoding='utf-8') as f:
        f.write('\n'.join(lines) + '\n')
    print('wrote', out)
    for s in summary:
        print('%-9s majors %2d targets %3d eligible %4d A %4d B %3d C %3d D %3d X %4d | 100分 %3d | 乐观矛盾 %3d 悲观矛盾 %3d 饱和 %2d credit %2d conv %2d drift %3d' % (
            s['key'], s['majors'], s['targets'], s['eligible'], s['a'], s['b'], s['c'], s['d'], s['x'],
            s['hundred'], s['opt'], s['pes'], s['sat'], s['credit'], s['conv'], s['drift']))


if __name__ == '__main__':
    audit()