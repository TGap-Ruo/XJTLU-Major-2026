# -*- coding: utf-8 -*-
"""从西浦 Programme Specification PDF 的 Section I. Modular Structure 解析 Stage 2-4 模块表。

用法：
    python3 parse_specs.py --out /tmp/parsed.json
"""
import argparse, glob, json, os, re

import pymupdf

CODE_RE = re.compile(r'^[A-Z]{2,4}\d{3}(?:[A-Z]{1,2})?$')
STAGE_RE = re.compile(r'Level\s+(\d)\s*[–\-—]\s*Stage\s+(\d)\s*\(FHEQ Level (\d)\)\s*[-–—]?\s*Total:\s*([\d.]+)\s*credits', re.I)
CREDIT_RE = re.compile(r'^\d+(?:\.\d+)?$')

GROUP_KEYS = ('Compulsory Modules', 'Optional Modules', 'Minor (', 'Major')


def norm(s):
    if s is None:
        return ''
    s = s.replace('\n', ' ')
    s = re.sub(r'\s+', ' ', s).strip()
    return s


def header_map(rows):
    head = [norm(c) for c in rows[0]]
    idx = {}
    for i, h in enumerate(head):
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


def parse_programme(path):
    doc = pymupdf.open(path)
    # 1) 找到 Modular Structure 起始页
    start = None
    for i, page in enumerate(doc):
        t = page.get_text()
        if 'Modular Structure' in t and 'Stage 2' in t:
            tabs = page.find_tables()
            if any('Module Code' in norm(tabs.tables[k].extract()[0][0]) for k in range(len(tabs.tables))):
                start = i
                break
    if start is None:
        return None

    stages = {}          # stage_no -> dict
    cur = None           # current stage no
    order = []

    for pi in range(start, doc.page_count):
        page = doc[pi]
        text = page.get_text()
        if pi > start and 'Modular Structure' not in text and 'Module Code' not in text and not page.find_tables().tables:
            break

        # 阶段标题位置
        markers = []
        for m in STAGE_RE.finditer(text.replace('\n', ' ')):
            markers.append(m)
        if markers:
            # 用文字块定位 y 无法精确对应，改为顺序假设：本页出现的标题按出现顺序生效
            pass

        blocks = page.get_text('blocks')
        stage_marks = []   # (y, stage_no, level, total, raw)
        for b in blocks:
            bt = norm(b[4])
            m = STAGE_RE.search(bt)
            if m:
                stage_marks.append((b[1], int(m.group(2)), int(m.group(1)), int(m.group(3)), float(m.group(4)), bt))
        stage_marks.sort()

        for tab in page.find_tables().tables:
            rows = tab.extract()
            if not rows:
                continue
            top = tab.bbox[1]
            # 该表归属于本页最后一个位于其上方（或前页遗留）的阶段标题
            cand = [s for s in stage_marks if s[0] < top]
            if cand:
                cur = cand[-1][1]
                st = stages.setdefault(cur, {'stage': cur, 'title': cand[-1][5], 'total': cand[-1][4],
                                             'fheq': cand[-1][3], 'modules': [], 'notes': []})
                st['title'] = cand[-1][5]
                st['total'] = cand[-1][4]
                st['fheq'] = cand[-1][3]
            if cur is None:
                continue

            st = stages[cur]
            has_header = 'Module Code' in norm(rows[0][0])
            idx = header_map(rows) if has_header else {'code': 0, 'title': 1, 'credit': 2, 'mandatory': 3,
                                                       'degree': 4, 'prereq': 5, 'sem': 6, 'shared': 7}
            body = rows[1:] if has_header else rows
            group = 'Compulsory Modules'
            gtype = 'compulsory'
            for r in body:
                cells = [norm(c) for c in r]
                code = cells[idx['code']] if idx['code'] < len(cells) else ''
                if code and CODE_RE.match(code):
                    if group.startswith('Minor'):
                        pass
                    mod = {
                        'code': code,
                        'title': cells[idx.get('title', 1)],
                        'credits': float(cells[idx['credit']]) if CREDIT_RE.match(cells[idx['credit']]) else None,
                        'mandatory': cells[idx.get('mandatory', 3)],
                        'degree': cells[idx.get('degree', 4)],
                        'prereq': cells[idx.get('prereq', 5)],
                        'semester': cells[idx.get('sem', 6)],
                        'shared': (cells[idx.get('shared', 7)].upper().startswith('S')),
                        'group': group,
                        'gtype': gtype,
                    }
                    st['modules'].append(mod)
                else:
                    joined = ' '.join([c for c in cells if c])
                    if not joined:
                        continue
                    if joined.startswith('Minor'):
                        group = 'Minor (Contemporary Entrepreneurialism)'
                        gtype = 'compulsory'
                    elif joined.startswith('Optional Modules'):
                        group = 'Optional Modules'
                        gtype = 'optional'
                        note = joined[len('Optional Modules'):].strip()
                        if note:
                            st['notes'].append(note)
                    elif joined.startswith('Compulsory Modules'):
                        # 若处于 Minor 段，保持 Minor 分组
                        if not group.startswith('Minor'):
                            group = 'Compulsory Modules'
                        gtype = 'compulsory'
                        extra = joined[len('Compulsory Modules'):].strip()
                        if extra:
                            st['notes'].append(extra)
                    elif joined.startswith('Major') or joined.startswith('Level ') or joined.startswith('Notes'):
                        continue
                    else:
                        # 其他说明文字，例如可选模块规则
                        if len(joined) > 25:
                            st['notes'].append(joined)

    if not stages:
        return None
    out = [stages[k] for k in sorted(stages)]
    for st in out:
        st['notes'] = list(dict.fromkeys(st['notes']))
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--root', default=os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    ap.add_argument('--out', default='/tmp/parsed.json')
    args = ap.parse_args()

    files = sorted(glob.glob(os.path.join(args.root, '*.pdf'))) + sorted(glob.glob(os.path.join(args.root, 'new', '*.pdf')))
    result = {}
    for f in files:
        base = os.path.basename(f)
        m = re.match(r'^([A-Z]{4})', base)
        if not m:
            continue
        code = m.group(1)
        if code in result:
            continue
        try:
            stages = parse_programme(f)
        except Exception as e:                     # noqa
            print('ERR', base, e)
            continue
        if stages:
            result[code] = {'file': os.path.relpath(f, args.root), 'stages': stages}
            print(f'{code:10s} stages={[ (s["stage"], len(s["modules"])) for s in stages ]}')
    with open(args.out, 'w', encoding='utf-8') as fh:
        json.dump(result, fh, ensure_ascii=False, indent=1)
    print('programmes', len(result), '->', args.out)


if __name__ == '__main__':
    main()