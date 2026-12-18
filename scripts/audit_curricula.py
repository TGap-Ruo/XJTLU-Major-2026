# -*- coding: utf-8 -*-
"""审计：把培养方案 PDF 里的模块行与网站 programmes.json 对照，找出“PDF 有、网站缺”的模块。

不做全量重建，只输出候选（含原文各列），便于逐条核对后合并。
"""
import argparse, glob, json, os, re

import pymupdf

CODE_RE = re.compile(r'^([A-Z]{2,4}\d{3}(?:[A-Z]{1,2})?)(?:\s*/\s*[A-Z]{2,4}\d{3}(?:[A-Z]{1,2})?)*$')
STAGE_RE = re.compile(r'Stage\s*([234])\s*\(FHEQ', re.I)
CREDIT_RE = re.compile(r'^\d+(?:\.\d+)?$')


def norm(s):
    if s is None:
        return ''
    return re.sub(r'\s+', ' ', str(s).replace('\n', ' ')).strip()


def header_map(rows):
    idx = {}
    for i, h in enumerate([norm(c) for c in rows[0]]):
        hl = h.lower()
        if 'module code' in hl:
            idx['code'] = i
        elif 'module title' in hl:
            idx['title'] = i
        elif hl.startswith('credit'):
            idx['credit'] = i
        elif 'mandatory' in hl:
            idx['mandatory'] = i
        elif 'degree' in hl:
            idx['degree'] = i
        elif 'pre-requisite' in hl or 'prerequisite' in hl:
            idx['prereq'] = i
        elif 'semester' in hl:
            idx['sem'] = i
        elif 'shared' in hl:
            idx['shared'] = i
    return idx


DEFAULT_IDX = {'code': 0, 'title': 1, 'credit': 2, 'mandatory': 3, 'degree': 4,
               'prereq': 5, 'sem': 6, 'shared': 7}


def scan(path):
    """返回 (rows, headings)；rows 元素含 page/y/各列。"""
    doc = pymupdf.open(path)
    start = None
    for i, page in enumerate(doc):
        t = page.get_text()
        if ('Modular Structure' in t or 'Modular structure' in t) and 'Module Code' in t:
            start = i
            break
    if start is None:
        return [], []

    # 附录（旧年级培养方案）不属于当前学年课程表，需排除
    stop = doc.page_count
    for i in range(start, doc.page_count):
        if re.search(r'^\s*Appendix\s*$', doc[i].get_text(), re.M):
            stop = i
            break

    def stage_of(y, page_idx):
        cand = [h for h in headings if h['page'] < page_idx or (h['page'] == page_idx and h['y'] < y)]
        return max(cand, key=lambda h: (h['page'], h['y']))['stage'] if cand else None

    group_state = {}      # stage -> (group, gtype)，跨页延续分组
    rows_out, headings = [], []
    for pi in range(start, stop):
        page = doc[pi]
        for b in page.get_text('blocks'):
            m = STAGE_RE.search(norm(b[4]))
            if m:
                headings.append({'page': pi, 'y': b[1], 'stage': int(m.group(1))})
        try:
            tables = page.find_tables().tables
        except Exception:
            tables = []
        for tab in tables:
            rows = tab.extract()
            if not rows:
                continue
            has_header = 'Module Code' in norm(rows[0][0])
            idx = header_map(rows) if has_header else DEFAULT_IDX
            st = stage_of(tab.bbox[1], pi)
            group, gtype = group_state.get(st, ('Compulsory Modules', 'compulsory'))
            for r_i, r in enumerate(rows[1:] if has_header else rows):
                cells = [norm(c) for c in r]
                code_raw = cells[idx['code']] if idx['code'] < len(cells) else ''
                if code_raw and CODE_RE.match(code_raw):
                    rows_out.append({
                        'page': pi, 'y': tab.bbox[1],
                        'code': code_raw,
                        'title': cells[idx.get('title', 1)],
                        'credit': cells[idx['credit']] if CREDIT_RE.match(cells[idx['credit']]) else '',
                        'mandatory': cells[idx.get('mandatory', 3)],
                        'degree': cells[idx.get('degree', 4)],
                        'prereq': cells[idx.get('prereq', 5)],
                        'semester': cells[idx.get('sem', 6)],
                        'shared': cells[idx.get('shared', 7)],
                        'group': group, 'gtype': gtype,
                    })
                    continue
                joined = ' '.join([c for c in cells if c]).strip()
                if not joined:
                    continue
                if joined.startswith('Minor'):
                    group, gtype = 'Minor (Contemporary Entrepreneurialism)', 'compulsory'
                elif joined.startswith('Optional Modules'):
                    group, gtype = 'Optional Modules', 'optional'
                elif joined.startswith('Compulsory Modules'):
                    group, gtype = ('Minor (Contemporary Entrepreneurialism)' if group.startswith('Minor')
                                    else 'Compulsory Modules'), 'compulsory'
                if st is not None:
                    group_state[st] = (group, gtype)
    return rows_out, headings


def stage_for(row, headings):
    cand = [h for h in headings
            if h['page'] < row['page'] or (h['page'] == row['page'] and h['y'] < row['y'])]
    if not cand:
        return None
    best = max(cand, key=lambda h: (h['page'], h['y']))
    return best['stage']


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--root', default=os.path.expanduser('~/Documents/Major'))
    ap.add_argument('--site', default=os.path.expanduser('~/Documents/Major/website/data/programmes.json'))
    ap.add_argument('--out', default='/tmp/missing.json')
    args = ap.parse_args()

    site = {p['code']: p for p in json.load(open(args.site, encoding='utf-8'))['programmes']}
    files = sorted(glob.glob(os.path.join(args.root, '*.pdf'))) + \
            sorted(glob.glob(os.path.join(args.root, 'new', '*.pdf')))
    report = {}
    for f in files:
        base = os.path.basename(f)
        m = re.match(r'^([A-Z]{4}(?:-[A-Z]{2,4})?)', base)
        if not m or m.group(1) not in site:
            continue
        code = m.group(1)
        if code in report:
            continue
        try:
            rows, headings = scan(f)
        except Exception as e:                     # noqa
            print('ERR', base, e)
            continue
        known = {mod['code'] for st in site[code].get('stages', []) for mod in st.get('modules', [])}
        missing = []
        for r in rows:
            if r['code'] in known or not r['credit']:
                continue
            r2 = dict(r)
            r2['stage'] = stage_for(r, headings)
            missing.append(r2)
        if missing:
            report[code] = {'file': os.path.relpath(f, args.root), 'missing': missing}

    with open(args.out, 'w', encoding='utf-8') as fh:
        json.dump(report, fh, ensure_ascii=False, indent=1)

    for code, v in report.items():
        print(f"\n## {code}  ({v['file']})  缺 {len(v['missing'])} 条")
        for m in v['missing']:
            print(f"  S{m['stage']} {m['code']:10s} {m['credit']:>4s}cr sem{m['semester']:<8s} "
                  f"{m['degree'] or '-':>2s} {m['gtype'][:4]}  {m['title'][:52]}")
    print('\n共', len(report), '个专业存在缺口 ->', args.out)


if __name__ == '__main__':
    main()