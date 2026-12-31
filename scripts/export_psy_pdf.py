# -*- coding: utf-8 -*-
"""把心理学（UPSY）的理科硕士匹配与本科课程表导出为可打印 HTML（再由 Edge 无头打印成 PDF）。
用法：python3 scripts/export_psy_pdf.py
"""
import json, os, html

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
OUT = '/tmp/psy_pdf'
os.makedirs(OUT, exist_ok=True)

SM = json.load(open(os.path.join(ROOT, 'data', 'smasters.json'), encoding='utf-8'))
PR = json.load(open(os.path.join(ROOT, 'data', 'programmes.json'), encoding='utf-8'))
major = [m for m in SM['majors'] if m['code'] == 'UPSY'][0]
prog = [p for p in PR['programmes'] if p['code'] == 'UPSY'][0]
CATS = SM['categories']; ORDER = SM['cat_order']
TG = {t['id']: t for t in SM['targets']}
M = {m['id']: m for m in major['matches']}

def e(s): return html.escape(str(s if s is not None else ''))

CSS = """
@page { size: A4; margin: 14mm 13mm 14mm 13mm; }
* { box-sizing: border-box; }
body { font-family: "PingFang SC","Hiragino Sans GB","Songti SC",-apple-system,sans-serif; color:#1b2430; font-size:10.2pt; line-height:1.55; margin:0; }
h1 { font-size:21pt; margin:0 0 4px; letter-spacing:.5px; }
h2 { font-size:13.5pt; margin:20px 0 8px; padding-bottom:4px; border-bottom:2px solid #14213d; }
h3 { font-size:11.4pt; margin:14px 0 6px; }
.sub { color:#5b6675; font-size:9.4pt; }
.eyebrow { font-size:8.4pt; letter-spacing:.16em; text-transform:uppercase; color:#b45309; font-weight:700; margin-bottom:6px; }
.hero { border-bottom:3px solid #14213d; padding-bottom:10px; margin-bottom:6px; }
.note { background:#f5f7fa; border-left:3px solid #14213d; padding:8px 10px; font-size:9.4pt; color:#333c4a; margin:8px 0; }
.grid4 { display:flex; gap:8px; margin:10px 0 2px; }
.stat { flex:1; border:1px solid #d8dee7; border-radius:6px; padding:7px 9px; }
.stat .k { font-size:8pt; color:#6b7686; letter-spacing:.08em; }
.stat .v { font-size:15pt; font-weight:700; color:#14213d; }
table { width:100%; border-collapse:collapse; font-size:9.2pt; }
th { background:#14213d; color:#fff; text-align:left; padding:5px 6px; font-weight:600; }
td { padding:5px 6px; border-bottom:1px solid #e3e8ef; vertical-align:top; }
tr { page-break-inside: avoid; }
.card { border:1px solid #d8dee7; border-radius:7px; padding:9px 11px; margin:8px 0; page-break-inside: avoid; }
.card .top { display:flex; justify-content:space-between; align-items:baseline; gap:8px; }
.card .nm { font-weight:700; font-size:10.8pt; }
.card .en { color:#5b6675; font-size:8.8pt; }
.card .meta { color:#5b6675; font-size:8.8pt; margin:2px 0 5px; }
.card .row { margin:3px 0; font-size:9.4pt; }
.card .k { color:#6b7686; font-weight:600; }
.badge { display:inline-block; padding:1px 7px; border-radius:4px; font-size:8.6pt; font-weight:700; border:1px solid transparent; white-space:nowrap; }
.lA { background:#e6f4ea; color:#1e6b3a; border-color:#b7dcc3; }
.lB { background:#eaf0fb; color:#1d4ed8; border-color:#bcd0f3; }
.lC { background:#fdf3e3; color:#a05a00; border-color:#f0d3a2; }
.lX { background:#f1f3f5; color:#5b6675; border-color:#d8dee7; }
.bar { display:flex; align-items:center; gap:8px; margin:4px 0; font-size:9.4pt; }
.bar .lb { width:86px; } .bar .tr { flex:1; display:flex; gap:4px; }
.bar i { display:block; height:10px; flex:1; background:#e6eaf0; border-radius:2px; }
.bar i.on { background:#14213d; }
.bar .vv { width:34px; text-align:right; font-family:ui-monospace,Menlo,monospace; }
.pb { page-break-before: always; }
.avoid { page-break-inside: avoid; }
.small { font-size:8.6pt; color:#5b6675; }
.url { word-break: break-all; color:#1d4ed8; font-size:8.4pt; }
.two { display:flex; gap:16px; }
.two > div { flex:1; }
"""

def lvl_badge(lv, sc=None):
    tag = {'A': 'A · 直接匹配', 'B': 'B · 基本匹配', 'C': 'C · 有条件匹配', 'D': 'D · 跨度较大', 'X': 'X · 不适用'}[lv]
    s = ('%s' % tag) + (' · %s' % sc if sc not in (None, '') else '')
    return '<span class="badge l%s">%s</span>' % (lv, e(s))

# ======================= PDF 1：心理学硕士匹配 =======================
def pdf_master():
    rows = [(m['id'], m['level'], m['score']) for m in major['matches'] if m['level'] != 'X']
    rows.sort(key=lambda r: (-(r[2] or 0), TG[r[0]]['uni_cn']))
    dist = major['dist']
    g5 = [r for r in rows if any(k in TG[r[0]]['uni_cn'] for k in ('牛津', '剑桥', '帝国理工', '伦敦政治经济', '伦敦大学学院'))]
    h = []
    h.append('<div class="hero"><div class="eyebrow">XJTLU Psychology (UPSY) · Master\'s Pathway Report</div>'
             '<h1>心理学（UPSY）硕士申请匹配报告</h1>'
             '<div class="sub">西交利物浦大学 · 数学与物理学院（SMP）· BSc Psychology · 数据核对 2026-12-31</div></div>')
    h.append('<div class="grid4">'
             '<div class="stat"><div class="k">可申项目</div><div class="v">%d 个</div></div>'
             '<div class="stat"><div class="k">A 直接匹配</div><div class="v">%d</div></div>'
             '<div class="stat"><div class="k">B 基本匹配</div><div class="v">%d</div></div>'
             '<div class="stat"><div class="k">C 有条件匹配</div><div class="v">%d</div></div>'
             '<div class="stat"><div class="k">G5 五校</div><div class="v">%d 个</div></div></div>'
             % (len(rows), dist['A'], dist['B'], dist['C'], len(g5)))
    h.append('<div class="note"><b>方法：</b>%s<br><b>定位：</b>分数是“本科课程覆盖度”，不是录取概率；语言/均分门槛见每张卡片「成绩/语言门槛」一栏，一切以官网当年页面为准。</div>'
             % e(SM['method']))
    # 画像
    h.append('<h2>一、课程能力画像（0–2 级）</h2>')
    h.append('<div class="two"><div>')
    for k in ORDER:
        lv = major['profile'].get(k, 0)
        h.append('<div class="bar"><span class="lb">%s</span><span class="tr"><i class="%s"></i><i class="%s"></i></span><span class="vv">%d/2</span></div>'
                 % (e(CATS[k]), 'on' if lv >= 1 else '', 'on' if lv >= 2 else '', lv))
    h.append('</div><div><div class="row"><span class="k">画像依据：</span>%s</div><div class="row small" style="margin-top:6px">%s</div></div></div>'
             % (e(major['note']), e(major['summary'])))
    # 汇总表
    h.append('<h2>二、可申项目总表（%d 个，按分数降序）</h2>' % len(rows))
    h.append('<table><thead><tr><th style="width:15%%">学校</th><th>项目</th><th style="width:17%%">方向</th><th style="width:9%%">地区</th><th style="width:15%%">评级 / 分数</th></tr></thead><tbody>')
    for tid, lv, sc in rows:
        t = TG[tid]
        h.append('<tr><td>%s</td><td><b>%s</b><br><span class="small">%s</span></td><td>%s</td><td>%s</td><td>%s</td></tr>'
                 % (e(t['uni_cn']), e(t['name_cn']), e(t['name']), e(t['field']), e(t['country']), lvl_badge(lv, sc)))
    h.append('</tbody></table>')
    # 逐项目卡片（按学校）
    h.append('<h2 class="pb">三、逐项目详情（按学校）</h2>')
    order = []
    for tid, lv, sc in rows:
        u = TG[tid]['uni_cn']
        if u not in order: order.append(u)
    # 按地区排序：英国 → 中国香港 → 新加坡 → 美国
    reg_order = {'英国': 0, '中国香港': 1, '新加坡': 2, '美国': 3}
    order.sort(key=lambda u: reg_order.get(TG[[r[0] for r in rows if TG[r[0]]['uni_cn'] == u][0]]['country'], 9))
    for u in order:
        h.append('<h3>%s</h3>' % e(u))
        for tid, lv, sc in rows:
            t = TG[tid]
            if t['uni_cn'] != u: continue
            g = t.get('grade') or {}
            gtxt = []
            if g.get('cls'): gtxt.append('学位等级 ' + g['cls'])
            if g.get('ielts'): gtxt.append('IELTS ' + g['ielts'])
            if g.get('toefl'): gtxt.append('TOEFL ' + g['toefl'])
            if g.get('gpa'): gtxt.append('GPA ' + g['gpa'])
            h.append('<div class="card"><div class="top"><span class="nm">%s</span>%s</div>'
                     '<div class="en">%s</div>'
                     '<div class="meta">%s · %s · %s</div>'
                     '<div class="row"><span class="k">官方背景：</span>%s</div>'
                     '<div class="row"><span class="k">先修要求：</span>%s</div>'
                     '<div class="row"><span class="k">成绩/语言门槛：</span>%s%s</div>'
                     '<div class="row"><span class="k">匹配提示：</span>%s</div>'
                     '<div class="row"><span class="k">GRE/GMAT：</span>%s</div>'
                     '<div class="row url"><span class="k">官网：</span>%s</div></div>'
                     % (e(t['name_cn']), lvl_badge(lv, sc), e(t['name']), e(t['uni_cn']), e(t['country']), e(t['field']),
                        e(t['background']), e(t['prereq']), e(t['gpa_lang']),
                        ('（' + e('；'.join(gtxt)) + '）') if gtxt else '', e(t['note']), e(t['gre']), e(t['url'])))
    # 转换型
    conv = [m for m in major['matches'] if TG[m['id']]['tpl'] == 'psych_conv']
    h.append('<h2>四、说明：BPS 心理学转换课程（对 UPSY 不适用，%d 个）</h2>' % len(conv))
    h.append('<table><thead><tr><th style="width:22%%">学校</th><th>项目</th><th style="width:30%%">官方背景</th><th style="width:22%%">成绩/语言</th></tr></thead><tbody>')
    for m in conv:
        t = TG[m['id']]
        h.append('<tr><td>%s</td><td><b>%s</b><br><span class="small">%s</span></td><td>%s</td><td>%s</td></tr>'
                 % (e(t['uni_cn']), e(t['name_cn']), e(t['name']), e(t['background']), e(t['gpa_lang'])))
    h.append('</tbody></table>')
    h.append('<div class="note">转换课程（Conversion）是 BPS 认证的“转心理学”路径，面向非心理学背景；UPSY 已修心理学本科，无需也不建议申请，请优先申请上面的 %d 个可申项目。</div>' % len(rows))
    h.append('<div class="small" style="margin-top:10px">数据来源：西浦 2026–27 Programme Specification（ programmes.json ）与各校官网项目页/入学要求页，核对日期 2026-12-31。完整交互式页面见网站「理科硕士匹配」页。</div>')
    doc = '<!doctype html><html lang="zh-CN"><head><meta charset="utf-8"><title>心理学（UPSY）硕士申请匹配报告</title><style>%s</style></head><body>%s</body></html>' % (CSS, ''.join(h))
    open(os.path.join(OUT, 'psy_masters.html'), 'w', encoding='utf-8').write(doc)

# ======================= PDF 2：课程表 =======================
def pdf_curriculum():
    h = []
    h.append('<div class="hero"><div class="eyebrow">XJTLU Psychology (UPSY) · Curriculum</div>'
             '<h1>心理学（UPSY）本科课程表</h1>'
             '<div class="sub">%s · %s · %s · 授予 %s · 西浦 Programme Specification 2026–27</div></div>'
             % (e(prog['school_cn']), e(prog['degree']), e(prog['cn']), e(prog['uol_award'])))
    h.append('<div class="note"><b>培养定位：</b>%s<br><b>缩写：</b>%s</div>' % (e(prog['intro']), e(prog['tagline'])))
    # 大一（Stage 1 预备模块）
    s1 = prog.get('stage1_req') or {}
    if s1:
        h.append('<h2>大一（Stage 1）预备与先修模块</h2>')
        h.append('<table><thead><tr><th style="width:26%">类别</th><th>模块</th></tr></thead><tbody>')
        labels = {'readiness': '学科预备（Readiness）', 's1_math': '数学先修', 's2_math_phy': '大二数学/物理', 'seminar': '研讨课'}
        for k, v in s1.items():
            if v and v != '—':
                h.append('<tr><td>%s</td><td>%s</td></tr>' % (e(labels.get(k, k)), e(v)))
        h.append('</tbody></table>')
        h.append('<div class="small" style="margin-top:4px">注：西浦大一侧重语言与通识，专业课程表从 Stage 2（FHEQ Level 4）开始列出；以上为培养方案标注的大一预备/先修模块。</div>')
    # Stage 2-4
    stage_cn = {2: '大二（Stage 2 · FHEQ Level 4）', 3: '大三（Stage 3 · FHEQ Level 5）', 4: '大四（Stage 4 · FHEQ Level 6）'}
    total_all = 0
    for s in prog['stages']:
        st = s.get('stage')
        mods = s.get('modules', [])
        comp = [m for m in mods if m.get('gtype') == 'compulsory']
        opt = [m for m in mods if m.get('gtype') != 'compulsory']
        h.append('<h2>%s</h2>' % e(stage_cn.get(st, 'Stage %s' % st)))
        h.append('<table><thead><tr><th style="width:14%">代码</th><th>英文名称</th><th style="width:24%">中文名称</th><th style="width:8%">学分</th><th style="width:8%">学期</th><th style="width:10%">性质</th></tr></thead><tbody>')
        for m in mods:
            kind = '必修' if m.get('gtype') == 'compulsory' else '选修'
            h.append('<tr><td>%s</td><td>%s</td><td>%s</td><td>%s</td><td>%s</td><td>%s</td></tr>'
                     % (e(m['code']), e(m['title']), e(m.get('zh')), e(m.get('credits')), e(m.get('semester')), kind))
        ccred = sum(float(m.get('credits') or 0) for m in comp)
        ocred = sum(float(m.get('credits') or 0) for m in opt)
        h.append('</tbody></table>')
        h.append('<div class="small" style="margin-top:4px">必修 %d 门 / %.1f 学分；选修 %d 门 / %.1f 学分（选修池上限）；培养方案标注本阶段合计 %s 学分。</div>'
                 % (len(comp), ccred, len(opt), ocred, e(s.get('total_credits', s.get('total')))))
        total_all += float(s.get('total_credits') or s.get('total') or 0)
    # 汇总
    h.append('<div class="avoid">')
    h.append('<h2>学分与模块统计</h2>')
    h.append('<table><thead><tr><th>阶段</th><th>必修门数</th><th>选修门数</th><th>方案标注总学分</th></tr></thead><tbody>')
    for s in prog['stages']:
        mods = s.get('modules', [])
        comp = [m for m in mods if m.get('gtype') == 'compulsory']; opt = [m for m in mods if m.get('gtype') != 'compulsory']
        h.append('<tr><td>%s</td><td>%d</td><td>%d</td><td>%s</td></tr>' % (e(stage_cn.get(s.get('stage'), s.get('stage'))), len(comp), len(opt), e(s.get('total_credits', s.get('total')))))
    h.append('<tr><td><b>合计</b></td><td colspan="2"></td><td><b>%s</b></td></tr>' % e(('%g' % total_all)))
    h.append('</tbody></table>')
    h.append('</div>')
    h.append('<div class="small" style="margin-top:8px">数据来源：西浦 2026–27 Programme Specification 模块表（programmes.json，核对 2026-12-31）；学分与学期以官方 programme specification PDF 为准。大一语言课（CLT 系列）按方案列入大二必修。</div>')
    doc = '<!doctype html><html lang="zh-CN"><head><meta charset="utf-8"><title>心理学（UPSY）本科课程表</title><style>%s</style></head><body>%s</body></html>' % (CSS, ''.join(h))
    open(os.path.join(OUT, 'psy_curriculum.html'), 'w', encoding='utf-8').write(doc)

pdf_master(); pdf_curriculum()
print('html written to', OUT)
