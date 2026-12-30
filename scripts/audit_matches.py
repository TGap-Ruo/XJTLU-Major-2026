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

# 人工已复核的画像漂移项（页面, 专业, 能力类 → 结论）。
# 这些是经培养方案 PDF / 课程表逐条核对的裁决结果，审计时不再列入待复核清单。
DRIFT_ACK = {
    # —— 工科（masters）——
    ('masters', 'UAIT-TC', 'B'): '画像 B=1 来自 IOT214 嵌入系统（2.5 学分选修），画像含选修路径，保留',
    ('masters', 'UINT', 'B'): '同 UAIT-TC：嵌入式仅 IOT214 单门 2.5 学分选修（B=1），保留',
    ('masters', 'UMRS', 'D'): 'D=1 来自 CSI306 嵌入式计算机系统等选修，画像含选修路径，保留',
    ('masters', 'UEEA', 'D'): 'D=1 来自 CSI306 选修，保留',
    ('masters', 'UTEL', 'D'): 'D=1 来自 COS307/CSI306 选修，保留',
    ('masters', 'UCST', 'R'): 'MEC208 测试仪表与控制系统为 Level 1 服务课，不构成机械/机器人能力，R=0 保留',
    # —— 商科（bmasters）——
    ('bmasters', 'UACC', 'K'): 'ECO104 为商科共享基础课，不构成营销能力，K=0 保留',
    ('bmasters', 'UMKT', 'E'): 'E=1 来自 ECO312 选修，保留',
    ('bmasters', 'USCM', 'K'): 'K=1 来自 IFB219 数字营销选修，保留',
    # —— 理科（smasters）——
    ('smasters', 'UMTS', 'E'): 'E=1 来自环境化学类选修，保留',
    ('smasters', 'UENV', 'D'): 'D=1 来自编程/计算类选修，保留',
    ('smasters', 'UBIP', 'D'): 'D=1 来自自动化类课程，保留',
    ('smasters', 'UCHM', 'B'): 'B=1 来自生物化学选修，保留',
    ('smasters', 'UCHM', 'P'): 'P=1 来自物理化学支撑（物理为工具级），保留',
    ('smasters', 'UCHM', 'M'): 'M=1 主要来自 Stage 1 数学课（Stage 1 不在 programmes.json stages 内，evidence 有系统性盲区）',
    ('smasters', 'UCHM', 'D'): 'D=1 来自计算化学选修，保留',
    ('smasters', 'UCHM', 'E'): 'E=1 来自环境化学选修，保留',
    ('smasters', 'UPSY', 'M'): 'M=1 来自心理统计等方法课（数学为工具级），保留',
    ('smasters', 'UPSY', 'D'): 'D=1 来自行为数据分析，保留',
    ('smasters', 'UBIF', 'P'): 'BIO110 Physics for Life Sciences 为服务课，物理为工具级，P=0 保留',
    ('smasters', 'UBIO', 'M'): 'M=1 主要来自 Stage 1 数学课（evidence 盲区同上），保留',
}

# 人工已复核的句级矛盾（页面, 项目, 专业 → 结论）。
# 2026-12-30 复核结论：以下均为「仅 X 可冲/接近，其余（或纯商科）不建议」句式——
# 被标记专业属于句中"可冲/接近"名单，模型等级与 note 一致，"不建议"指向其他专业，非真矛盾。
CONFLICT_ACK = {
    ('masters', 'UPENN-CIS', 'UAIT-TC'): 'note：名单内可冲；"不建议"指其他工科',
    ('masters', 'UPENN-CIS', 'UCST'): '同上',
    ('masters', 'UPENN-CIS', 'UICS'): '同上',
    ('masters', 'NTU-SPML', 'UAIT-SIP'): 'note：AI 学院内相对最对口且已注明模型判 C 需补，等级与 note 一致',
    ('bmasters', 'HKUST-MSCECON', 'UECO'): '"不建议"指纯商科专业，UECO 属对口名单',
    ('bmasters', 'LSE-EME', 'UECO'): '"仅 UECO/UECF 可冲，其余不建议"——名单内',
    ('bmasters', 'LSE-EME', 'UECF'): '同上',
    ('bmasters', 'LSE-FINMATH', 'UECF'): '"仅 UFDA/UECF 接近，商科普遍不建议主申"——名单内',
    ('bmasters', 'IMP-RMFE', 'UECF'): '同上',
    ('bmasters', 'GLA-FE', 'UECF'): '同上',
    ('bmasters', 'LSE-FINMATH', 'UFDA'): '名单内（同 UECF）',
    ('bmasters', 'IMP-RMFE', 'UFDA'): '同上',
    ('bmasters', 'GLA-FE', 'UFDA'): '同上',
    ('bmasters', 'WAR-ACCS', 'UIBL'): '"最对口"修饰 UACC；UIBL 仅为 CSR 补充，D 合理',
    ('smasters', 'SHF-PRM', 'UPSY'): '"完全对口"即 UPSY；"不建议"指其他专业跨申',
}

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


def _sentences(note):
    import re
    return [s for s in re.split(r'[。；;！!？?\n]', note or '') if s.strip()]


def targeting(note, major_code, major_cn, words):
    """矛盾指向判定：
    - 同句：同一句中既提及该专业又出现触发词 → 真矛盾候选（优先复核）
    - 同段：note 提及该专业且含触发词，但不在同一句 → 多为针对其他专业的表述被误伤
    - 泛述：note 未明确提及该专业
    """
    sents = _sentences(note)
    hit_sents = [s for s in sents if (major_code in s) or (major_cn and major_cn in s)]
    if not hit_sents:
        return '泛述'
    for s in hit_sents:
        if any(w in s for w in words):
            return '同句'
    if any(any(w in s for w in words) for s in sents):
        return '同段'
    return '泛述'


def audit():
    lines = []
    lines.append('# 匹配质量审计报告（自动生成）\n')
    lines.append('> 由 `scripts/audit_matches.py` 生成；公式与前端 `evaluate()` 一致（score = Σ w·min(学生档/要求档,1)/Σw×100）。\n> 说明：矛盾清单基于 note 关键词扫描 + 复算等级自动生成，note 常同时覆盖多个专业（例如「A 最对口；B 跨度大」），因此清单是**人工复核候选**，不等于已确认错误；「指向」列为该专业时优先复核。\n> 已知盲区：`programmes.json` 的 stages 仅含 Stage 2–4，Stage 1（大一）的数学/物理等基础课不在 evidence 关键词扫描范围内，相关漂移已在 DRIFT_ACK 中注明。\n')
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

        # —— 矛盾扫描（句级指向判定：同句=真矛盾候选；同段/泛述多为误伤；CONFLICT_ACK 为已复核项）——
        opt = []
        pes = []
        opt_ack = pes_ack = 0
        for m, t, lv, sc in eligible:
            note = t.get('note') or ''
            neg = has_any(note, NEG)
            pos = has_any(note, POS)
            acked = (key, t['id'], m['code']) in CONFLICT_ACK
            if lv in ('A', 'B') and neg:
                tag = targeting(note, m['code'], m.get('cn'), NEG)
                if acked and tag == '同句':
                    opt_ack += 1
                    continue
                opt.append((t['id'], m['code'], lv, sc, '、'.join(neg), tag))
            if lv in ('C', 'D') and pos:
                tag = targeting(note, m['code'], m.get('cn'), POS)
                if acked and tag == '同句':
                    pes_ack += 1
                    continue
                pes.append((t['id'], m['code'], lv, sc, '、'.join(pos), tag))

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

        # —— 画像-学分漂移扫描（P1 evidence：必修关联学分 vs 画像等级；DRIFT_ACK 内为已人工复核项）——
        drift = []
        acked = []
        for m in majors:
            evd = m.get('evidence') or {}
            for k, v in (m.get('profile') or {}).items():
                e = evd.get(k) or {}
                item = (key, m['code'], k)
                desc = None
                if v >= 1 and (e.get('r') or 0) == 0:
                    desc = '画像 %d 但必修关联学分 0' % v
                elif v == 0 and (e.get('r') or 0) >= 5:
                    desc = '画像 0 但有必修关联学分 %.1f' % e.get('r')
                if not desc:
                    continue
                if item in DRIFT_ACK:
                    acked.append((m['code'], k, DRIFT_ACK[item]))
                else:
                    drift.append((m['code'], k, desc))

        summary.append(dict(key=key, title=title, majors=len(majors), targets=len(targets),
                            eligible=len(eligible), a=a_cnt, b=b_cnt, c=c_cnt, d=d_cnt, x=x_cnt,
                            hundred=hundred, opt=len(opt), pes=len(pes), sat=len(saturated),
                            credit=len(credit_gate), conv=len(conv), drift=len(drift), ack=len(acked)))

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
        lines.append('\n### 1) 乐观矛盾：A/B 等级但选校提示含负面措辞（待复核 %d 组；另有 %d 组句级矛盾已复核为误伤，见 CONFLICT_ACK）\n' % (len(opt), opt_ack))
        lines.append('\n> 「同句」= note 同一句中既提及该专业又含负面措辞，**真矛盾候选，优先复核**；「同段/泛述」多为 note 针对其他专业的表述被关键词误伤。\n')
        lines.append('| 项目 | 专业 | 等级 | 分数 | 提示中的措辞 | 指向 |')
        lines.append('|---|---|---|---|---|---|')
        for r in opt[:200]:
            lines.append('| %s | %s | %s | %s | %s | %s |' % r)
        if len(opt) > 200:
            lines.append('| … | 另有 %d 组，见脚本输出 | | | | |' % (len(opt) - 200))
        lines.append('\n### 2) 悲观矛盾：C/D 等级但选校提示含强正面措辞（待复核 %d 组；另有 %d 组句级矛盾已复核为误伤，见 CONFLICT_ACK）\n' % (len(pes), pes_ack))
        lines.append('| 项目 | 专业 | 等级 | 分数 | 提示中的措辞 | 指向 |')
        lines.append('|---|---|---|---|---|---|')
        for r in pes[:200]:
            lines.append('| %s | %s | %s | %s | %s | %s |' % r)
        lines.append('\n### 3) 画像等级 vs 必修关联学分漂移（待复核 %d 条；已人工复核并保留 %d 条见 DRIFT_ACK）\n' % (len(drift), len(acked)))
        if drift:
            lines.append('| 专业 | 能力类 | 漂移描述 |')
            lines.append('|---|---|---|')
            for r in drift[:120]:
                lines.append('| %s | %s | %s |' % r)
            if len(drift) > 120:
                lines.append('| … | 另有 %d 条 | |' % (len(drift) - 120))
        else:
            lines.append('\n（无待复核漂移。）')
        if acked:
            lines.append('\n<details><summary>已人工复核保留（%d 条，见脚本 DRIFT_ACK）</summary>\n' % len(acked))
            lines.append('| 专业 | 能力类 | 复核结论 |')
            lines.append('|---|---|---|')
            for r in acked:
                lines.append('| %s | %s | %s |' % r)
            lines.append('\n</details>')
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
        print('%-9s majors %2d targets %3d eligible %4d A %4d B %3d C %3d D %3d X %4d | 100分 %3d | 乐观矛盾 %3d 悲观矛盾 %3d 饱和 %2d credit %2d conv %2d drift %3d ack %2d' % (
            s['key'], s['majors'], s['targets'], s['eligible'], s['a'], s['b'], s['c'], s['d'], s['x'],
            s['hundred'], s['opt'], s['pes'], s['sat'], s['credit'], s['conv'], s['drift'], s['ack']))


if __name__ == '__main__':
    audit()