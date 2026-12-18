# -*- coding: utf-8 -*-
"""重建 UENV（环境科学，3 条 Pathway）与 UIMS（信息管理与信息系统，2 个 Specialisation）的课程表。

数据全部来自 2026-12 版 Programme Specification 的 Modular Structure 一节：
  UENV p.14–16；UIMS p.11–13（Appendix 为 2025/26 级及之前的旧表，不收录）。
这两份培养方案按“方向 / 方向化”分别出表，同一模块会在多个方向重复出现，本脚本按 PDF 原表
逐块还原（每条方向完整列出），并在 stage.notes 写明方向规则。
"""
import json, os

ROOT = os.path.expanduser('~/Documents/Major')
SITE_JSON = os.path.join(ROOT, 'website', 'data', 'programmes.json')

ZH = {
    'ENV214': '水生生态学',
    'ENV219': '陆地生态学',
    'ENV209': '生物地球化学与全球变化',
    'ENV216': '微生物生态学',
    'ENV220': '可持续能源',
    'ENV223': '环境科学中的环境经济学',
    'ENV218': '环境政策与治理',
    'ENV224': '气候变化与风险',
}


def mod(code, title, credits, sem, prereq='', shared=False, degree='',
        gtype='compulsory', group='Compulsory Modules', zh=''):
    return {
        'code': code, 'title': title, 'credits': float(credits), 'mandatory': '',
        'degree': degree, 'prereq': prereq, 'semester': str(sem), 'shared': bool(shared),
        'group': group, 'gtype': gtype, 'zh': zh, 'key': code,
    }


# ---------------------------------------------------------------- UENV
ENV_COMMON_S3 = [
    ('ENV204', 'Remote Sensing of the Environment', 1, 'ENV101', False),
    ('ENV221', 'Introductory Statistics for Natural Sciences', 1, '', True),
    ('ENV201', 'Research Design', 2, 'ENV101', False),
    ('ENV222', 'Advanced Statistics for Natural Sciences', 2, '', True),
]
ENV_S3 = {
    'Environmental Pollution Pathway': [
        ('ENV213', 'Soil and the Environment', 1, '', False),
        ('ENV217', 'Water and the Environment', 1, '', False),
        ('ENV212', 'Air and the Environment', 2, '', False),
        ('ENV215', 'Environmental Instrumental Analysis', 2, 'ENV114 AND ENV116', False),
    ],
    'Ecology Pathway': [
        ('ENV214', 'Aquatic Ecology', 1, '', False),
        ('ENV219', 'Terrestrial Ecology', 1, 'ENV113', False),
        ('ENV209', 'Biogeochemistry and global change', 2, '', False),
        ('ENV216', 'Microbial Ecology', 2, 'ENV113 AND ENV115', False),
    ],
    'Environmental, Social and Governance Pathway': [
        ('ENV220', 'Sustainable Energy', 1, '', False),
        ('ENV223', 'Environmental Economics for Environmental Sciences', 1, '', False),
        ('ENV218', 'Environmental Policy and Governance', 2, '', False),
        ('ENV224', 'Climate Change and Risk', 2, '', False),
    ],
}
ENV_COMMON_S4 = [
    ('ENV312', 'Environmental Impact Assessment', 5, 1, '', True, ''),
    ('SCI301', 'Critical Thinking and Applied Skills in Science Research', 5, 1, '', True, ''),
    ('ENV301', 'Final Year Project', 15, 2, '', False, 'D1'),
]
ENV_S4_PATH = {
    'Environmental Pollution Pathway': ('ENV316', 'Environmental Engineering', 1, 'ENV217 AND ENV214', True),
    'Ecology Pathway': ('ENV314', 'Managed ecosystems', 1, '', True),
    'Environmental, Social and Governance Pathway': ('ENV317', 'Environment and Society', 1, '', True),
}
ENV_POOL_COMMON = [
    ('ENV311', 'Environmental Management', 1, True),
    ('ENV313', 'Environmental Restoration and Remediation - Field Class', 1, False),
    ('ENV315', 'Critical Reading, Reviewing & Writing Scientific Environmental & Ecology Papers', 1, False),
    ('ENV317', 'Environment and Society', 1, True),
    ('ENV319', 'Humans and environmental pollution', 1, True),
    ('IOM207', 'Qualitative Research Methods in Management Research', 1, True),
    ('SMO201', 'Corporate Social Responsibility', 1, True),
]
ENV_POOL_ESG = [
    ('ENV311', 'Environmental Management', 1, True),
    ('ENV313', 'Environmental Restoration and Remediation - Field Class', 1, False),
    ('ENV315', 'Critical Reading, Reviewing & Writing Scientific Environmental & Ecology Papers', 1, False),
    ('ENV319', 'Humans and environmental pollution', 1, True),
    ('FIN305', 'Risk Management for Business', 1, True),
    ('IOM207', 'Qualitative Research Methods in Management Research', 1, True),
    ('IOM303', 'International Marketing', 1, True),
    ('SMO201', 'Corporate Social Responsibility', 1, True),
    ('SMO305', 'Business in the Asia - Pacific Region', 1, True),
]

ENV_PATHS = ['Environmental Pollution Pathway', 'Ecology Pathway',
             'Environmental, Social and Governance Pathway']
ENV_PATH_CN = {
    'Environmental Pollution Pathway': '环境污染方向',
    'Ecology Pathway': '生态学方向',
    'Environmental, Social and Governance Pathway': '环境、社会与治理（ESG）方向',
}


def build_uenv(p):
    zh = {m['code']: m['zh'] for s in p['stages'] for m in s['modules'] if m.get('zh')}
    zh.update(ZH)

    s2 = next(s for s in p['stages'] if s['stage'] == 2)
    s3 = next(s for s in p['stages'] if s['stage'] == 3)
    s4 = next(s for s in p['stages'] if s['stage'] == 4)

    # Stage 3：三个方向各自 8 门，逐方向按 PDF 原表行序（UENV p.14–15）
    seq = {
        'Environmental Pollution Pathway': [
            ('ENV204', 'Remote Sensing of the Environment', 1, 'ENV101', False),
            ('ENV213', 'Soil and the Environment', 1, '', False),
            ('ENV217', 'Water and the Environment', 1, '', False),
            ('ENV221', 'Introductory Statistics for Natural Sciences', 1, '', True),
            ('ENV201', 'Research Design', 2, 'ENV101', False),
            ('ENV212', 'Air and the Environment', 2, '', False),
            ('ENV215', 'Environmental Instrumental Analysis', 2, 'ENV114 AND ENV116', False),
            ('ENV222', 'Advanced Statistics for Natural Sciences', 2, '', True),
        ],
        'Ecology Pathway': [
            ('ENV204', 'Remote Sensing of the Environment', 1, 'ENV101', False),
            ('ENV214', 'Aquatic Ecology', 1, '', False),
            ('ENV219', 'Terrestrial Ecology', 1, 'ENV113', False),
            ('ENV221', 'Introductory Statistics for Natural Sciences', 1, '', True),
            ('ENV201', 'Research Design', 2, 'ENV101', False),
            ('ENV209', 'Biogeochemistry and global change', 2, '', False),
            ('ENV216', 'Microbial Ecology', 2, 'ENV113 AND ENV115', False),
            ('ENV222', 'Advanced Statistics for Natural Sciences', 2, '', True),
        ],
        'Environmental, Social and Governance Pathway': [
            ('ENV204', 'Remote Sensing of the Environment', 1, 'ENV101', False),
            ('ENV220', 'Sustainable Energy', 1, '', False),
            ('ENV221', 'Introductory Statistics for Natural Sciences', 1, '', True),
            ('ENV223', 'Environmental Economics for Environmental Sciences', 1, '', False),
            ('ENV201', 'Research Design', 2, 'ENV101', False),
            ('ENV218', 'Environmental Policy and Governance', 2, '', False),
            ('ENV222', 'Advanced Statistics for Natural Sciences', 2, '', True),
            ('ENV224', 'Climate Change and Risk', 2, '', False),
        ],
    }
    s3_mods = []
    for k in ENV_PATHS:
        for code, title, sem, prereq, shared in seq[k]:
            s3_mods.append(mod(code, title, 5, sem, prereq, shared, '',
                               'compulsory', 'Compulsory Modules · ' + k, zh.get(code, '')))

    # Stage 4：每个方向 4 门必修 + 方向选修池（任选 2 门）
    s4_mods = []
    for k in ENV_PATHS:
        pc = ENV_S4_PATH[k]
        for code, title, credits, sem, prereq, shared, degree in ENV_COMMON_S4:
            s4_mods.append(mod(code, title, credits, sem, prereq, shared, degree,
                               'compulsory', 'Compulsory Modules · ' + k, zh.get(code, '')))
            if code == 'ENV312':
                s4_mods.append(mod(pc[0], pc[1], 5, pc[2], pc[3], pc[4], '',
                                   'compulsory', 'Compulsory Modules · ' + k, zh.get(pc[0], '')))
    for k in ENV_PATHS:
        pool = ENV_POOL_ESG if k.startswith('Environmental, Social') else ENV_POOL_COMMON
        for code, title, sem, shared in pool:
            s4_mods.append(mod(code, title, 5, sem, '', shared, '',
                               'optional', 'Optional Modules · ' + k + '（任选 2 门）', zh.get(code, '')))

    s3['modules'] = s3_mods
    s4['modules'] = s4_mods
    s3['notes'] = [
        'Stage 3–4 分三条 Pathway：Environmental Pollution Pathway（环境污染）、Ecology Pathway（生态学）、'
        'Environmental, Social and Governance Pathway（ESG，自 2023/24 级起）。学生修读其中一条，三条方向分别列表，'
        '同一模块可能同时出现在多条方向中。每条方向 Stage 3 为 8 门必修（40 学分），无选修。',
    ]
    s4['notes'] = [
        '每条方向 Stage 4 = 必修 4 门（ENV312、方向必修课、SCI301、ENV301，共 30 学分）+ 选修 2 门（10 学分，从该方向选修池中任选）：'
        'Environmental Pollution 与 Ecology 方向可从 ENV311 / ENV313 / ENV315 / ENV317 / ENV319 / IOM207 / SMO201 中选；'
        'ESG 方向可从 ENV311 / ENV313 / ENV315 / ENV319 / FIN305 / IOM207 / IOM303 / SMO201 / SMO305 中选。',
    ]
    for s in (s2, s3, s4):
        s['compulsory_count'] = sum(1 for m in s['modules'] if m['gtype'] == 'compulsory')
        s['optional_count'] = sum(1 for m in s['modules'] if m['gtype'] == 'optional')
        s['compulsory_credits'] = sum(m['credits'] for m in s['modules'] if m['gtype'] == 'compulsory')
        s['optional_credits'] = sum(m['credits'] for m in s['modules'] if m['gtype'] == 'optional')
        s['total_credits'] = s['compulsory_credits'] + s['optional_credits']


# ---------------------------------------------------------------- UIMS
def build_uims(p):
    zh = {m['code']: m['zh'] for s in p['stages'] for m in s['modules'] if m.get('zh')}
    zh.update(ZH)

    s2 = next(s for s in p['stages'] if s['stage'] == 2)
    for m in s2['modules']:
        m['group'] = 'Compulsory Modules'
    s2['notes'] = [
        '会计入门课二选一（原文）：选择 2+2 或利物浦大学 BSc Financial Computing 的学生修 ACC107 Foundations of Financial Accounting；'
        '其余学生修 ACC105 Introduction to Financial Accounting and Accountability。',
        'Local students take: SMO106；国际学生按 HSK 等级修读下列 CLT 中文模块之一，详见培养方案 Notes 6。',
    ]

    IS = 'Information Systems Specialisation (Cohort 2026/27+)'
    IT = 'Information Technology Specialisation (Cohort 2026/27+)'

    def mk(codes, group, gtype='compulsory'):
        return [mod(code, title, credits, sem, prereq, shared, degree, gtype, group, zh.get(code, ''))
                for code, title, credits, sem, prereq, shared, degree in codes]

    S3_IS = [
        ('IOM201', 'E-Business Systems', 5, 1, '', False, ''),
        ('IOM205', 'Advanced Database Management', 5, 1, 'IOM109', False, ''),
        ('IOM210', 'Digitalization for Sustainability', 5, 1, '', True, ''),
        ('IOM211', 'Applications of Agentic AI in Business', 5, 1, 'IOM103', False, ''),
        ('IOM209', 'Business Intelligence', 5, 2, '', False, ''),
        ('IOM216', 'Project Management for Information Systems', 5, 2, 'IOM201', False, ''),
        ('IOM218', 'Cybersecurity Management', 5, 2, 'IOM201', False, ''),
    ]
    S3_IT = [
        ('IOM201', 'E-Business Systems', 5, 1, '', False, ''),
        ('IOM205', 'Advanced Database Management', 5, 1, 'IOM109', False, ''),
        ('IOM210', 'Digitalization for Sustainability', 5, 1, '', True, ''),
        ('SOE203', 'Software Engineering I', 5, 1, 'CPT105 OR CPT111 OR SOE102 OR SOE104', True, ''),
        ('IOM209', 'Business Intelligence', 5, 2, '', False, ''),
        ('IOM218', 'Cybersecurity Management', 5, 2, 'IOM201', False, ''),
        ('SOE202', 'Software Engineering Group Project', 5, 2, 'CPT203 OR SOE203', True, ''),
    ]
    S3_OPT_IS = [
        ('FIN208', 'Fundamentals of Financial Technology', 5, 2, '', True, ''),
        ('IOM202', 'e-Marketing: Strategies and Techniques', 5, 2, '', True, ''),
    ]
    S3_OPT_IT = [
        ('CSI202', 'Human-Centric Computing', 5, 2, 'CPT105 OR CPT111 OR SOE102 OR SOE104', True, ''),
        ('SOE204', 'Advanced OO Programming', 5, 2, 'CPT105 OR CPT111 OR SOE102 OR SOE104', True, ''),
    ]
    S4_IS = [
        ('IOM314', 'Big Data Analytics in Business', 5, 1, 'IOM103', False, ''),
        ('IOM315', 'Contemporary Social Commerce', 5, 1, 'IOM201', False, ''),
        ('IOM301', 'Computer-Based Trading in Financial Markets', 5, 2, '', False, ''),
        ('IOM302', 'E-Business Models and Strategies', 5, 2, '', True, ''),
    ]
    S4_IT = [
        ('ADS305', 'Big Data Analytics', 5, 1, '', True, ''),
        ('CSI302', 'Technologies for E-Commerce', 5, 2, '', True, ''),
    ]
    S4_OPT_IS = [
        ('BUS303', 'Final Year Project', 10, '1 and 2', '', True, 'D1'),
        ('PSP305', 'Final Year Project', 10, '1 and 2', '', True, 'D1'),
        ('FIN301', 'Business Finance', 5, 1, '', True, ''),
        ('FIN305', 'Risk Management for Business', 5, 1, '', True, ''),
        ('SMO305', 'Business in the Asia - Pacific Region', 5, 1, '', True, ''),
        ('FIN302', 'Finance and Markets', 5, 2, '', True, ''),
        ('SMO304', 'Diversity in Organisations', 5, 2, '', True, ''),
        ('SMO306', 'Business Strategy', 5, 2, '', True, ''),
    ]
    S4_OPT_IT = [
        ('BUS303', 'Final Year Project', 10, '1 and 2', '', True, 'D1'),
        ('PSP305', 'Final Year Project', 10, '1 and 2', '', True, 'D1'),
        ('AIP304', 'Machine Learning', 5, 1, 'MTH013/019/023/025/027/029 AND MTH007 OR MTH015 OR MTH017', True, ''),
        ('CSI301', 'Mobile Computing', 5, 1, '', True, ''),
        ('FIN305', 'Risk Management for Business', 5, 1, '', True, ''),
        ('IOM303', 'International Marketing', 5, 1, '', True, ''),
        ('CSI303', 'Computer Systems Security', 5, 2, '', True, ''),
        ('IOM301', 'Computer-Based Trading in Financial Markets', 5, 2, '', False, ''),
        ('IOM302', 'E-Business Models and Strategies', 5, 2, '', True, ''),
        ('SOE301', 'Software Engineering II', 5, 2, '', True, ''),
    ]

    s3 = next(s for s in p['stages'] if s['stage'] == 3)
    s4 = next(s for s in p['stages'] if s['stage'] == 4)

    s3['modules'] = (
        mk(S3_IS, 'Compulsory Modules · Information Systems Specialisation') +
        mk(S3_IT, 'Compulsory Modules · Information Technology Specialisation') +
        mk(S3_OPT_IS, 'Optional Modules · Information Systems Specialisation（二选一）', 'optional') +
        mk(S3_OPT_IT, 'Optional Modules · Information Technology Specialisation（二选一）', 'optional')
    )
    s3['notes'] = [
        'Stage 3–4 分两个 Specialisation（2026/27 级起）：Information Systems（信息系统）与 Information Technology（信息技术），学生修读其一。'
        '两方向 Stage 3 均为 7 门必修（35 学分）+ 方向内二选一选修（5 学分）= 40 学分。'
        'Financial Computing 与 E-Commerce Computing 两个旧方向自 2025/26 级起停招，其课表见培养方案 Appendix，不在此列出。',
    ]

    s4['modules'] = (
        mk(S4_IS, 'Compulsory Modules · Information Systems Specialisation') +
        mk(S4_IT, 'Compulsory Modules · Information Technology Specialisation') +
        mk(S4_OPT_IS, 'Optional Modules · Information Systems Specialisation', 'optional') +
        mk(S4_OPT_IT, 'Optional Modules · Information Technology Specialisation', 'optional')
    )
    s4['notes'] = [
        'Stage 4 选课规则（原文）：In Semester 1&2: Choose 1 from BUS303 and PSP305；In Semester 1: Choose 2；In Semester 2: Choose 1。'
        'Information Systems 方向：必修 4 门（20 学分）+ 毕业设计 10 学分 + 第一学期 3 选 2（FIN301 / FIN305 / SMO305）+ 第二学期 3 选 1（FIN302 / SMO304 / SMO306）= 40 学分。'
        'Information Technology 方向：必修 2 门（10 学分）+ 毕业设计 10 学分 + 第一学期 4 选 2（AIP304 / CSI301 / FIN305 / IOM303）+ 第二学期 4 选 1（CSI303 / IOM301 / IOM302 / SOE301）'
        '；按培养方案原表合计 35 学分，与 Stage 4 标注总量 40 学分相差 5 学分，以学院当年公告与选课系统为准。',
    ]
    for s in (s2, s3, s4):
        s['compulsory_count'] = sum(1 for m in s['modules'] if m['gtype'] == 'compulsory')
        s['optional_count'] = sum(1 for m in s['modules'] if m['gtype'] == 'optional')
        s['compulsory_credits'] = sum(m['credits'] for m in s['modules'] if m['gtype'] == 'compulsory')
        s['optional_credits'] = sum(m['credits'] for m in s['modules'] if m['gtype'] == 'optional')
        s['total_credits'] = s['compulsory_credits'] + s['optional_credits']


def main():
    data = json.load(open(SITE_JSON, encoding='utf-8'))
    progs = {p['code']: p for p in data['programmes']}
    build_uenv(progs['UENV'])
    build_uims(progs['UIMS'])

    for code in ('UENV', 'UIMS'):
        p = progs[code]
        seen = {}
        for s in p['stages']:
            for m in s['modules']:
                seen.setdefault(m['code'], m)
        p['stats']['modules'] = len(seen)
        p['stats']['compulsory_credits'] = round(
            sum(m['credits'] for m in seen.values() if m['gtype'] == 'compulsory'), 2)
        rows = sum(len(s['modules']) for s in p['stages'])
        print(code, 'rows', rows, 'unique', len(seen), 'stats', p['stats'])
        for s in p['stages']:
            print('  S%d rows=%d uniq=%d' % (s['stage'], len(s['modules']),
                                             len({m['code'] for m in s['modules']})))

    with open(SITE_JSON, 'w', encoding='utf-8') as fh:
        json.dump(data, fh, ensure_ascii=False, indent=1)
    js = os.path.join(os.path.dirname(SITE_JSON), 'programmes.js')
    with open(js, 'w', encoding='utf-8') as fh:
        fh.write('window.MAJOR_DATA = ' + json.dumps(data, ensure_ascii=False) + ';')
    print('written')


if __name__ == '__main__':
    main()