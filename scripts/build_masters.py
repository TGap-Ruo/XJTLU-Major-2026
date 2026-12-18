# -*- coding: utf-8 -*-
import json, os

TEMPLATES = {
  'conversion_cs': ({'M':1,'P':1}, {'M':45,'P':35,'D':10,'A':5,'R':5}),
  'cs_se': ({'M':1,'P':1,'D':1}, {'M':40,'P':35,'D':15,'A':5,'E':5}),
  'ai_adv': ({'M':2,'P':2,'D':1,'A':2}, {'M':25,'P':20,'D':15,'A':40}),
  'cs_adv': ({'M':1,'P':2,'D':2,'A':1}, {'M':15,'P':20,'D':45,'A':20}),
  'cs_strict_math': ({'M':2,'P':2,'D':2}, {'M':30,'P':20,'D':50}),
  'ds': ({'M':2,'P':1,'D':1,'A':2}, {'M':30,'P':15,'D':15,'A':40}),
  'robotics': ({'M':2,'P':1,'D':1,'E':1,'R':2}, {'M':25,'P':15,'D':10,'E':15,'R':35}),
  'robotics_cmu': ({'M':2,'P':2,'D':1,'E':1,'R':2}, {'M':20,'P':25,'D':15,'E':10,'R':30}),
  'robotics_ai': ({'M':2,'P':2,'D':1,'A':1,'E':1,'R':1}, {'M':25,'P':25,'D':10,'A':15,'E':10,'R':15}),
  'eee': ({'M':2,'P':1,'D':1,'E':2,'S':1,'R':1}, {'M':20,'P':5,'D':5,'E':55,'S':10,'R':5}),
  'comm': ({'M':2,'P':1,'E':2,'S':2}, {'M':20,'P':5,'E':25,'S':50}),
  'ic': ({'M':2,'P':1,'E':1,'I':2}, {'M':15,'P':10,'E':15,'I':60}),
  'mech': ({'M':1,'R':2}, {'M':25,'R':75}),
  'hku_cs': ({'M':1,'P':2,'D':2,'A':1}, {'M':10,'P':20,'D':40,'A':30}),
  'hkust_it': ({'M':1,'P':2,'D':2}, {'M':10,'P':25,'D':65}),
  'align': ({'M':1,'P':1,'D':1,'A':1,'E':1,'R':1}, {'M':10,'P':10,'D':10,'A':10,'E':30,'R':30}),
}

MAJORS = [
 {'code':'UAIT-TC','cn':'人工智能（先进工业人工智能）','school':'人工智能与先进技术学院','campus':'太仓','profile':{'M':1,'P':2,'D':2,'A':2,'E':0,'S':0,'R':0},
  'note':'AI 课程覆盖最广（ML/DL/CV/NLP/生成式 AI/数据分析），编程与 DSA 扎实；数学集中在 1 门 5 学分“Mathematics for AI and Data Science”，电子/机械与控制核心较弱。'},
 {'code':'UAIT-SIP','cn':'人工智能（智能系统）','school':'人工智能与先进技术学院','campus':'苏州','profile':{'M':1,'P':2,'D':2,'A':2,'E':2,'S':1,'R':1},
  'note':'AI + 电子/信号/嵌入式双核心（电路、电子、信号处理、HDL、工业自动化与机器人控制），是 AI 学院里最适合“AI+机器人/电子”交叉申请的方向；数学仍只有 1 门工程数学 + 1 门 ML 数学。'},
 {'code':'UDMT','cn':'数字媒体技术','school':'人工智能与先进技术学院','campus':'苏州','profile':{'M':1,'P':2,'D':2,'A':1,'E':1,'S':1,'R':0},
  'note':'编程、数据结构、数据库、网络、嵌入式齐全，另有 AI/图像处理/计算机视觉；共享大量电子核心课，但机械/控制几乎空白。适合 CS/HCI/多媒体/图形/转换型 CS。'},
 {'code':'UDSB','cn':'数据科学与大数据技术','school':'人工智能与先进技术学院','campus':'太仓','profile':{'M':1,'P':1,'D':2,'A':2,'E':0,'S':0,'R':0},
  'note':'统计建模、数值方法、DSA、数据库/分布式、数据挖掘、ML/DL/NLP/强化学习覆盖强；但编程核心只有 C++ 一门，数学学分偏少（5 学分 AI 数学 + 2.5 数值方法）。'},
 {'code':'UMRS','cn':'机械电子工程','school':'人工智能与先进技术学院','campus':'苏州','profile':{'M':2,'P':1,'D':1,'A':1,'E':2,'S':1,'R':2},
  'note':'机电一体化的“万金油”：数学 I/II + 优化、电子核心 47.5 学分、机械/机器人/控制 60 学分，另有 ML 与机器视觉；编程只有 C 与软件工程，缺独立 DSA/OS 课程。'},
 {'code':'UEST','cn':'电子科学与技术','school':'人工智能与先进技术学院','campus':'苏州','profile':{'M':2,'P':1,'D':1,'A':0,'E':2,'S':2,'R':1,'I':2},
  'note':'电子/半导体/IC 最纯：模拟/数字电路、CMOS、集成电路设计、微纳制造、信号与通信；数学 I–III 完整。编程仅 C，AI 与机械几乎为零。'},
 {'code':'UEEA','cn':'电气工程及其自动化','school':'人工智能与先进技术学院','campus':'苏州','profile':{'M':2,'P':1,'D':1,'A':0,'E':2,'S':2,'R':1,'I':1},
  'note':'强电 + 控制：电路、电子、信号、电力电子、电力系统、自动控制、PLC/仪器；数学 I–III + 优化。编程仅 C，缺机械设计与 AI。'},
 {'code':'UCST','cn':'计算机科学与技术','school':'人工智能与先进技术学院','campus':'苏州','profile':{'M':1,'P':2,'D':2,'A':1,'E':1,'S':1,'R':0},
  'note':'标准 CS 核心：Java/OOP/软件工程、DSA、数据库、网络、体系结构、OS、安全；AI 只有大数据分析与机器视觉两门，数学为工程数学 I/II。'},
 {'code':'UTEL','cn':'通信工程','school':'人工智能与先进技术学院','campus':'苏州','profile':{'M':2,'P':1,'D':1,'A':0,'E':2,'S':2,'R':1,'I':1},
  'note':'通信/信号/电磁/光通信核心完整，数学 I–III；编程仅 C，嵌入式/网络基础有但无 DSA/OS，AI 弱。'},
 {'code':'UICS','cn':'信息与计算科学','school':'人工智能与先进技术学院','campus':'苏州','profile':{'M':1,'P':2,'D':2,'A':1,'E':0,'S':0,'R':0},
  'note':'课程表偏 CS：Java/OOP/软件工程、DSA、算法复杂度、OS、网络、数据库、安全、图形、AI/ML/大数据；数学仅离散数学与统计（1 门 5 学分），申请重数学项目需补微积分/线代。'},
 {'code':'URBE','cn':'机器人工程（智能机器人）','school':'智能机器人学院','campus':'太仓','profile':{'M':1,'P':2,'D':1,'A':1,'E':1,'S':0,'R':2},
  'note':'机器人核心强：C/C++、ROS、DSA、机器人建模与控制、机电、移动机器人、机器视觉/深度学习；数学 7.5 学分偏少，电子仅 15 学分。'},
 {'code':'UIME','cn':'智能制造工程','school':'智能制造学院','campus':'太仓','profile':{'M':1,'P':0,'D':0,'A':1,'E':1,'S':0,'R':2},
  'note':'机械/制造/机电/热流/传感器/工业系统强，含 AI 数据分析与 NLP/深度学习；编程仅 2.5 学分基础，无 DSA/OS，数学 5 学分。'},
 {'code':'UINT','cn':'物联网工程','school':'物联网学院','campus':'太仓','profile':{'M':1,'P':1,'D':2,'A':1,'E':1,'S':1,'R':1},
  'note':'物联网系统栈：C/C++、DSA、网络、计算机体系/OS、无线传感网、IoT 安全、移动应用；电子/传感器/控制各有一组，数学 5 学分。'},
 {'code':'UMSE','cn':'微电子科学与工程','school':'芯片学院','campus':'苏州','profile':{'M':1,'P':1,'D':0,'A':0,'E':2,'S':0,'R':1,'I':2},
  'note':'半导体/IC 最专：IC 设计制造、CMOS、模拟 IC、数字 VLSI/EDA、光子学、传感器；编程仅 C，CS 核心与 AI 基本空白，数学 5 学分。'},
]

T = []
def add(**kw):
  tmpl = kw.pop('tmpl', None)
  if tmpl:
    req, w = TEMPLATES[tmpl]
    kw['req'] = dict(req); kw['weights'] = dict(w)
  T.append(kw)

# ---------- UK ----------
add(tmpl='conversion_cs', id='ICL-CS', uni='Imperial College London', uni_cn='帝国理工学院', country='英国',
 name='MSc Computing', name_cn='计算机科学硕士（转专业）', field='CS转换',
 background='非计算机背景 upper second (2:1) 学位；数学/定量能力，编程非必需。',
 prereq='官方不要求计算机学位；面向非计算背景，A-level/同等数学背景有帮助。CS 学位不建议申此项目，应申 Advanced Computing/AI。',
 gpa_lang='2:1；语言按 Imperial 官网当年标准', gre='不需要',
 note='XJTLU 工程类非 CS 学位可申；CS/软工/AI/数据科学等计算背景不适用。',
 url='https://www.imperial.ac.uk/computing/prospective-students/courses/pg/msc-computing/',
 exclude=['UCST','UICS','UAIT-TC','UAIT-SIP','UDSB','UDMT','UINT'])
add(tmpl='ai_adv', id='ICL-AI', uni='Imperial College London', uni_cn='帝国理工学院', country='英国',
 name='MSc Artificial Intelligence', name_cn='人工智能硕士', field='AI',
 background='数学、物理、工程、经济等强定量 STEM 2:1；要求扎实数学，编程经验非必须。',
 prereq='线性代数、微积分、概率统计；不要求 CS 学位，但需定量课程成绩；小班高竞争。',
 gpa_lang='2:1（数学/定量课程成绩重要）；语言按官网', gre='不需要',
 note='适合数学基础强、少编程的工程/理科背景；CS 背景可申但需证明数学深度。',
 url='https://www.imperial.ac.uk/computing/prospective-students/courses/pg/msc-artificial-intelligence/')
add(tmpl='cs_adv', id='ICL-AIML', uni='Imperial College London', uni_cn='帝国理工学院', country='英国',
 name='MSc Computing (Artificial Intelligence and Machine Learning)', name_cn='计算机（AI 与机器学习）硕士', field='CS/AI',
 background='计算机或含大量计算机内容的 2:1 学位；“substantial computing”背景。',
 prereq='至少两年大学计算机课程：编程、数据结构/算法、CS 核心；AI/ML 方向。',
 gpa_lang='2:1；语言按官网', gre='不需要',
 note='CS/AI/数据科学背景主申；非 CS 工程背景通常需先修大量 CS 课程。',
 url='https://www.imperial.ac.uk/computing/prospective-students/courses/pg/msc-computing-artificial-intelligence-machine-learning/')
add(tmpl='robotics', id='ICL-ROBO', uni='Imperial College London', uni_cn='帝国理工学院', country='英国',
 name='MSc Human and Biological Robotics', name_cn='人类与生物机器人硕士', field='机器人',
 background='工程、物理科学或数学 2:1；偏好有一定数学和动手工程能力。',
 prereq='数学与工程基础；机器人/生物医学/机械/电子交叉课程；不要求单一专业。',
 gpa_lang='2:1；语言按官网', gre='不需要',
 note='机械电子/机器人/电子/机械背景主申；AI 背景需补机械或控制基础。',
 url='https://www.imperial.ac.uk/study/courses/postgraduate-taught/human-biological-robotics/')
add(tmpl='comm', id='ICL-COMM', uni='Imperial College London', uni_cn='帝国理工学院', country='英国',
 name='MSc Communications and Signal Processing', name_cn='通信与信号处理硕士', field='EEE/通信',
 background='电气/电子工程或相关 2:1；强数学与信号处理基础。',
 prereq='信号与系统、通信、数字信号处理、概率/数学；电子工程核心。',
 gpa_lang='2:1；语言按官网', gre='不需要',
 note='通信/电子/电气背景对口；CS/AI 背景缺信号与通信核心。',
 url='https://www.imperial.ac.uk/study/courses/postgraduate-taught/communications-signal-processing/')
add(tmpl='ic', id='ICL-IC', uni='Imperial College London', uni_cn='帝国理工学院', country='英国',
 name='MSc Analogue and Digital Integrated Circuit Design', name_cn='模拟与数字集成电路设计硕士', field='微电子/IC',
 background='电气/电子工程或相关 2:1；模拟与数字 IC 设计背景。',
 prereq='模拟电子、数字电子、半导体器件、VLSI/IC 设计；强电子工程核心。',
 gpa_lang='2:1；语言按官网', gre='不需要',
 note='微电子/电子科学与技术最对口；偏控制/电力/通信者需证明 IC 课程与项目。',
 url='https://www.imperial.ac.uk/study/courses/postgraduate-taught/analogue-digital-integrated-circuit-design/')
add(tmpl='conversion_cs', id='UCL-CS', uni='University College London', uni_cn='伦敦大学学院', country='英国',
 name='MSc Computer Science', name_cn='计算机科学硕士（转专业）', field='CS转换',
 background='非计算机学科 upper second；需数学/分析能力，不要求编程背景。',
 prereq='面向非 CS 学位；本科含数学或定量内容；CS 背景不适合。',
 gpa_lang='2:1；语言按 UCL 当年标准', gre='不需要',
 note='工程/理科非 CS 可申；CS/软工/AI/数据科学等背景不适用。',
 url='https://www.ucl.ac.uk/prospective-students/graduate/taught-degrees/computer-science-msc',
 exclude=['UCST','UICS','UAIT-TC','UAIT-SIP','UDSB','UDMT','UINT'])
add(tmpl='robotics_ai', id='UCL-ROBOAI', uni='University College London', uni_cn='伦敦大学学院', country='英国',
 name='MSc Robotics and Artificial Intelligence', name_cn='机器人与人工智能硕士', field='机器人/AI',
 background='计算机、机器人、工程、数学、物理等相关 2:1；要求较强数学与编程能力。',
 prereq='数学（线性代数、微积分、概率）、编程（Python/C++）、AI/机器人基础；CS/工程交叉。',
 gpa_lang='2:1；语言按 UCL 当年标准', gre='不需要',
 note='CS 与机器人交叉项目；机器人/机电/AI+电子背景匹配，纯机械需补编程与 AI。',
 url='https://www.ucl.ac.uk/prospective-students/graduate/taught-degrees/robotics-and-artificial-intelligence-msc')
add(tmpl='ai_adv', id='ED-AI', uni='University of Edinburgh', uni_cn='爱丁堡大学', country='英国',
 name='MSc Artificial Intelligence', name_cn='人工智能硕士', field='AI',
 background='信息学、AI、CS、语言学、数学、哲学、物理、心理学或工程等 2:1；需扎实编程基础。',
 prereq='官方明确要求 solid programming foundation；数学/逻辑基础；接受工程背景但需证明编程与算法能力。',
 gpa_lang='2:1；语言按 Edinburgh 官网（通常 IELTS 6.5–7.0）', gre='不需要',
 note='AI 学院/CS 背景直接匹配；电子/机电/制造需补编程与算法证明，申请文书要写编程项目。',
 url='https://postgraduate.degrees.ed.ac.uk/index.php?r=site/view&id=1033')
add(tmpl='cs_adv', id='MAN-ACS', uni='University of Manchester', uni_cn='曼彻斯特大学', country='英国',
 name='MSc Advanced Computer Science', name_cn='高级计算机科学硕士', field='CS',
 background='CS 或含至少 50% CS 内容的相关 2:1；强编程与算法能力。',
 prereq='CS 核心（数据结构、算法、体系结构、OS、网络/数据库）、编程；非 CS 需大量计算机课程。',
 gpa_lang='high 2:1；语言按官网', gre='不需要',
 note='CS/信息计算背景主申；电子/机电等仅修过少量 CS 课程者跨度大。',
 url='https://www.manchester.ac.uk/study/masters/courses/list/09805/msc-advanced-computer-science/')
add(tmpl='robotics', id='MAN-ROBO', uni='University of Manchester', uni_cn='曼彻斯特大学', country='英国',
 name='MSc Robotics', name_cn='机器人学硕士', field='机器人',
 background='电子、电气、机电、机械、航空、生物机械、CS、物理、数学 2:1（均分约 65%）；需证明编程能力。',
 prereq='工程/CS/物理/数学背景 + programming ability；机器人/控制/机械/电子课程加分。',
 gpa_lang='2:1 with 65% average（偏重相关课程成绩）', gre='不需要',
 note='机器人/机电/电子/机械背景匹配；AI/CS 背景需补机械/控制，制造背景需补编程与电子。',
 url='https://www.manchester.ac.uk/study/masters/courses/list/20967/msc-robotics/')
add(tmpl='ai_adv', id='SOT-AI', uni='University of Southampton', uni_cn='南安普顿大学', country='英国',
 name='MSc Artificial Intelligence', name_cn='人工智能硕士', field='AI',
 background='计算机、工程、数学或理科 2:1；需编程/数学基础。',
 prereq='官方对中国高校设 X1–X4 院校名单；课程要求数学、编程、AI/算法基础。',
 gpa_lang='2:1 且须在认可中国院校名单（X1–X4）；语言按官网', gre='不需要',
 note='注意中国院校名单限制；XJTLU 是否在名单需邮件确认；AI/CS 背景匹配，电子/制造需补编程与 AI。',
 url='https://www.southampton.ac.uk/courses/artificial-intelligence-masters-msc')
add(tmpl='eee', id='SOT-EE', uni='University of Southampton', uni_cn='南安普顿大学', country='英国',
 name='MSc Electronic Engineering', name_cn='电子工程硕士', field='EEE',
 background='电子/电气工程或相关 2:1；电子核心课程。',
 prereq='电路、电子、信号/系统；官方对中国高校按 Tier A/B/C 名单审核。',
 gpa_lang='2:1 且按中国高校 Tier A/B/C 名单；语言按官网', gre='不需要',
 note='注意中国院校名单限制；电子/电气/通信/机电对口；XJTLU 需确认名单。',
 url='https://www.southampton.ac.uk/courses/electronic-engineering-masters-msc')
add(tmpl='conversion_cs', id='BRIST-CS', uni='University of Bristol', uni_cn='布里斯托大学', country='英国',
 name='MSc Computer Science (Conversion)', name_cn='计算机科学硕士（转专业）', field='CS转换',
 background='任何非计算机学科 2:1；需证明数学/分析能力，不要求编程背景。',
 prereq='非 CS 学位；数学能力；编程零基础可，CS 背景不适合。',
 gpa_lang='2:1；语言按 Bristol 官网', gre='不需要',
 note='工程类非 CS 可申；CS/AI/数据科学等计算背景不适用。',
 url='https://www.bristol.ac.uk/study/postgraduate/taught/msc-computer-science-conversion/',
 exclude=['UCST','UICS','UAIT-TC','UAIT-SIP','UDSB','UDMT','UINT'])
add(tmpl='ai_adv', id='KCL-AI', uni="King's College London", uni_cn='伦敦国王学院', country='英国',
 name='MSc Artificial Intelligence', name_cn='人工智能硕士', field='AI',
 background='计算机、数学、工程或相关 2:1；要求编程能力与数学基础。',
 prereq='编程（Python/Java/C++）、数学/统计、AI/ML 基础；相关工程背景可考虑。',
 gpa_lang='2:1；语言按 KCL 官网', gre='不需要',
 note='AI/CS 背景主申；工程背景需通过成绩单与项目证明编程和数学。',
 url='https://www.kcl.ac.uk/study/postgraduate-taught/courses/artificial-intelligence-msc')
add(tmpl='cs_adv', id='SHEF-ACS', uni='University of Sheffield', uni_cn='谢菲尔德大学', country='英国',
 name='MSc Advanced Computer Science', name_cn='高级计算机科学硕士', field='CS',
 background='CS 或相关 2:1；需编程、算法与 CS 核心背景。',
 prereq='编程、数据结构/算法、CS 核心课程；非 CS 背景需先修转换项目。',
 gpa_lang='2:1；语言按 Sheffield 官网', gre='不需要',
 note='CS 背景主申；其他工程背景跨度大，建议先申转换型 CS。',
 url='https://www.sheffield.ac.uk/postgraduate/taught/courses/2026/advanced-computer-science-msc')

# ---------- HK / SG ----------
add(tmpl='hku_cs', id='HKU-CS', uni='The University of Hong Kong', uni_cn='香港大学', country='中国香港',
 name='MSc Computer Science', name_cn='计算机科学硕士', field='CS',
 background='相关领域学士（计算机/工程/理科等），官方表述为 relevant field；竞争激烈。',
 prereq='官方未列逐门先修课，但要求相关学位与计算机基础；CS/CE 背景占优。',
 gpa_lang='学士学位；语言 IELTS 6.0 / TOEFL 80（官网）', gre='不需要',
 note='课程匹配按 CS 核心评估；非 CS 工程背景需证明编程、算法和 CS 课程。',
 url='https://www.cs.hku.hk/teaching-learning/postgraduate-programmes/master-of-science-in-computer-science')
add(tmpl='robotics', id='HKU-ROBO', uni='The University of Hong Kong', uni_cn='香港大学', country='中国香港',
 name='MSc(Eng) in Robotics and Intelligent Systems', name_cn='机器人学与智能系统工程硕士', field='机器人',
 background='工程或相关理科（相关领域）学士；偏好电子/机械/机电/机器人/CS 背景。',
 prereq='工程/理科背景；控制、机械、电子或编程基础；无统一逐门先修清单。',
 gpa_lang='学士学位；语言 IELTS 6.0 / TOEFL 80', gre='不需要',
 note='机电/机器人/电子/机械匹配；AI 背景需补机械/控制。',
 url='https://admissions.hku.hk/tpg/programme/master-science-engineering-robotics-and-intelligent-systems')
add(tmpl='eee', id='HKU-EEE', uni='The University of Hong Kong', uni_cn='香港大学', country='中国香港',
 name='MSc(Eng) in Electrical and Electronic Engineering', name_cn='电气与电子工程硕士', field='EEE',
 background='工程或计算机科学相关学士；EEE/电子/电气/通信背景。',
 prereq='电路、电子、信号/通信、电力或计算机系统等 EEE 核心；设 General/Communications/Power 方向。',
 gpa_lang='学士学位；语言 IELTS 6.0 / TOEFL 80', gre='不需要',
 note='电气/电子/通信/机电匹配；CS 背景仅适合计算机系统相关选修，跨度需说明。',
 url='https://admissions.hku.hk/tpg/programme/master-science-engineering-electrical-and-electronic-engineering')
add(tmpl='ic', id='HKU-MICRO', uni='The University of Hong Kong', uni_cn='香港大学', country='中国香港',
 name='MSc(Eng) in Microelectronics Science and Technology', name_cn='微电子科学与技术工程硕士', field='微电子/IC',
 background='工程或相关科学学士；偏好电子/微电子/半导体背景。',
 prereq='电子/半导体/IC 器件与设计基础；官方要求 Engineering or related Science degree。',
 gpa_lang='学士学位；语言 IELTS 6.0 / TOEFL 80', gre='不需要',
 note='微电子/电子科学与技术最对口；电气/通信需补半导体与 IC 设计。',
 url='https://admissions.hku.hk/tpg/programme/master-science-engineering-microelectronics-science-and-technology')
add(tmpl='hkust_it', id='HKUST-IT', uni='HKUST', uni_cn='香港科技大学', country='中国香港',
 name='MSc in Information Technology', name_cn='信息技术硕士', field='CS/IT',
 background='计算机工程、计算机科学或相关领域学士；需编程与算法基础。',
 prereq='CS/CE 背景；编程、数据结构/算法、计算机系统；非 CS 需相关学位与课程。',
 gpa_lang='学士学位；语言 IELTS 6.5（单项 5.5）/ TOEFL 80', gre='不需要',
 note='CS/物联网/数据科学较匹配；纯电子/机械跨度大。',
 url='https://prog-crs.hkust.edu.hk/pgprog/2026-27/mscit')
add(tmpl='ds', id='HKUST-BDT', uni='HKUST', uni_cn='香港科技大学', country='中国香港',
 name='MSc in Big Data Technology', name_cn='大数据技术硕士', field='DS',
 background='计算机、数学或相关领域学士；或相关工作经验；偏好 CS/数学/统计背景。',
 prereq='数学（微积分/线性代数/概率统计）、编程、数据结构/数据库；非 CS 需证明定量与编程能力。',
 gpa_lang='学士学位；语言 IELTS 6.5（单项 5.5）/ TOEFL 80', gre='不需要',
 note='数据科学/AI/CS 主申；电子/机电需补数据库/编程与统计，数学分高者有机会。',
 url='https://prog-crs.hkust.edu.hk/pgprog/2026-27/mscbdt')
add(tmpl='eee', id='HKUST-ECE', uni='HKUST', uni_cn='香港科技大学', country='中国香港',
 name='MSc in Electronic and Computer Engineering', name_cn='电子与计算机工程硕士', field='EEE/ECE',
 background='电气、电子、计算机工程或相关学士。',
 prereq='电子/电气/计算机工程核心；电路、信号、嵌入式/计算机系统。',
 gpa_lang='学士学位；语言 IELTS 6.5（单项 5.5）/ TOEFL 80', gre='不需要',
 note='电子/电气/通信/机电/物联网匹配；CS 背景需电子课程基础。',
 url='https://prog-crs.hkust.edu.hk/pgprog/2026-27/mscece')
add(tmpl='cs_adv', id='CUHK-CS', uni='CUHK', uni_cn='香港中文大学', country='中国香港',
 name='MSc in Computer Science', name_cn='计算机科学硕士', field='CS',
 background='计算机科学、计算机工程或相关学士，且含大量计算机内容；或相关资格。',
 prereq='CS 核心课程与编程；非 CS 背景需证明 substantial computer science content。',
 gpa_lang='B 平均 / 二等荣誉；语言 IELTS 6.5 / TOEFL 79', gre='不需要',
 note='CS/信息计算/AI 主申；其他工程背景需较多 CS 课程证明。',
 url='https://www.cse.cuhk.edu.hk/programmes/postgraduate/msc-in-computer-science/')
add(tmpl='eee', id='CUHK-EE', uni='CUHK', uni_cn='香港中文大学', country='中国香港',
 name='MSc in Electronic Engineering', name_cn='电子工程硕士', field='EEE',
 background='电子/电气/信息/计算机工程学士；物理/机械等需有电子工程背景或经验。',
 prereq='电子工程核心；物理/机械背景需补齐电子背景。',
 gpa_lang='B 平均；语言 IELTS 6.5 / TOEFL 79', gre='不需要',
 note='电子/电气/通信/微电子对口；机械/制造需补电子课程。',
 url='https://www.ee.cuhk.edu.hk/en-gb/curriculum/msc-programme/admission')
add(tmpl='mech', id='CUHK-MAE', uni='CUHK', uni_cn='香港中文大学', country='中国香港',
 name='MSc in Mechanical and Automation Engineering', name_cn='机械与自动化工程硕士', field='机械/自动化',
 background='工程或理科（机械/机电/自动化等）学士；其他背景需相关行业经历。',
 prereq='机械、机电、自动化、能源环境等工程背景；非工程背景需相关工作经验。',
 gpa_lang='B 平均；语言 IELTS 6.5 / TOEFL 79', gre='不需要',
 note='机械/机电/机器人/智能制造对口；电子/电气/CS 需补机械设计与热流基础。',
 url='https://www4.mae.cuhk.edu.hk/msc-in-mae/')
add(tmpl='ai_adv', id='NUS-AI', uni='National University of Singapore', uni_cn='新加坡国立大学', country='新加坡',
 name='Master of Computing (Artificial Intelligence Specialisation)', name_cn='计算硕士（AI 方向）', field='AI',
 background='计算机或相关荣誉学位；非计算荣誉学位需 2 年 IT 相关工作经验；GRE 320+3.5。',
 prereq='计算/IT 相关学位；数学、编程、AI/算法基础；非计算背景硬性要求 2 年 IT 工作经历。',
 gpa_lang='荣誉学位；IELTS 6.0 / TOEFL 90；GRE 320+3.5', gre='强制（320, AW 3.5）',
 note='应届生仅计算类学位可直接申；其他工科需先工作 2 年 IT 岗位。',
 url='https://www.nus.edu.sg/registrar/education-at-nus/graduate-education/master-of-computing/',
 workexp_noncomputing=['UCST','UICS','UAIT-TC','UAIT-SIP','UDSB','UDMT','UINT'])
add(tmpl='eee', id='NUS-EE', uni='National University of Singapore', uni_cn='新加坡国立大学', country='新加坡',
 name='MSc in Electrical Engineering', name_cn='电气工程硕士', field='EEE',
 background='电气/电子/计算机或相关工程学士；偏好 EEE 背景。',
 prereq='电路、电子、信号/系统、通信/电力等 EEE 核心；非 EEE 需证明相关课程。',
 gpa_lang='学士学位；语言 IELTS 6.0 / TOEFL 85', gre='不需要',
 note='电气/电子/通信/机电匹配；机械/制造/AI 跨度较大。',
 url='https://cde.nus.edu.sg/ece/graduate/graduate-programmes-by-coursework/msc-electrical-engineering/')
add(tmpl='mech', id='NUS-ME', uni='National University of Singapore', uni_cn='新加坡国立大学', country='新加坡',
 name='MSc in Mechanical Engineering', name_cn='机械工程硕士', field='机械',
 background='机械工程或相关工程学士；偏好机械/制造/热能等背景。',
 prereq='机械工程核心（力学、热流、材料、设计/制造）；非机械需补核心课程。',
 gpa_lang='学士学位；语言 IELTS 6.0 / TOEFL 85', gre='不需要',
 note='机械/机电/智能制造/机器人（机械方向）对口；电子/电气/CS 跨度大。',
 url='https://cde.nus.edu.sg/me/graduate/graduate-programmes-by-coursework/msc-mechanical-engineering/')
add(tmpl='robotics', id='NUS-ROBO', uni='National University of Singapore', uni_cn='新加坡国立大学', country='新加坡',
 name='MSc in Robotics', name_cn='机器人学硕士', field='机器人',
 background='工程、计算机、数学或物理等相关学士；需数学、编程与机器人/控制基础。',
 prereq='数学（微积分、线代、概率）、编程、控制/机器人/机械/电子基础；跨学科。',
 gpa_lang='学士学位；语言 IELTS 6.0 / TOEFL 85', gre='不需要',
 note='机器人/机电/电子/机械/AI 均可申，但需在文书中证明数学+编程+控制组合。',
 url='https://cde.nus.edu.sg/me/graduate/graduate-programmes-by-coursework/msc-robotics/')
add(tmpl='ai_adv', id='NTU-AI', uni='Nanyang Technological University', uni_cn='南洋理工大学', country='新加坡',
 name='Master of Science in Artificial Intelligence', name_cn='人工智能硕士', field='AI',
 background='计算机/计算机工程/相关工程荣誉学位；要求扎实数学（线代、微积分、概率统计）与编程。',
 prereq='数学（线阵、微积分、概率统计）、编程（Python/C++/Java）、AI/ML 基础；工程背景可接受但数学要强。',
 gpa_lang='学士学位；IELTS 6.5 / TOEFL 100；GRE 可选', gre='可选（高分加分）',
 note='AI/数据科学/CS 主申；电子/机电需证明数学与编程/AI 课程；制造需补编程与数学。',
 url='https://www.ntu.edu.sg/education/graduate-programme/master-of-science-in-artificial-intelligence')
add(tmpl='eee', id='NTU-EE', uni='Nanyang Technological University', uni_cn='南洋理工大学', country='新加坡',
 name='Master of Science in Electronics', name_cn='电子学硕士', field='EEE',
 background='电气/电子工程或相关领域学士。',
 prereq='电子/电气工程核心；偏好 EEE 背景，非 EEE 需相关课程或经验。',
 gpa_lang='学士学位；IELTS 6.5 / TOEFL 100', gre='不需要',
 note='电子/电气/通信/微电子对口；CS/机械需补电子核心。',
 url='https://www.ntu.edu.sg/education/graduate-programme/master-of-science-in-electronics')
add(tmpl='robotics', id='NTU-ROBO', uni='Nanyang Technological University', uni_cn='南洋理工大学', country='新加坡',
 name='Master of Science in Robotics and Intelligent Systems', name_cn='机器人与智能系统硕士', field='机器人',
 background='工程学士（航空、机械、电子等）或相关领域。',
 prereq='工程背景；机械/电子/控制/编程基础；偏好机械、航空、电子。',
 gpa_lang='学士学位；IELTS 6.0 / TOEFL 85', gre='不需要',
 note='机器人/机电/机械/电子对口；AI 背景需补机械/控制，制造需补电子/编程。',
 url='https://www.ntu.edu.sg/engineering/coe-programmes/graduate/coe-programme-detail/master-of-science-(robotics-and-intelligent-systems)')

# ---------- US ----------
add(tmpl='robotics_cmu', id='CMU-ROBO', uni='Carnegie Mellon University', uni_cn='卡内基梅隆大学', country='美国',
 name='MS in Robotics (MSR)', name_cn='机器人学硕士', field='机器人',
 background='工程、CS、物理科学或应用数学学士；研究型，2 年，竞争极强。',
 prereq='本科水平：微积分、线性代数、数值分析、概率统计；编程、数据结构、算法；力学、动力学、电磁、光学。',
 gpa_lang='本科；TOEFL 100 / IELTS 7.0（官网）', gre='按项目官网当年政策（往年要求 GRE）',
 note='硬先修覆盖数学+CS+物理/机械三块；推荐信/科研重要。URBE/UMRS 强机电但需补概率/数值/DSA 深度。',
 url='https://www.ri.cmu.edu/education/academic-programs/master-of-science-robotics/')
add(tmpl='eee', id='CMU-ECE', uni='Carnegie Mellon University', uni_cn='卡内基梅隆大学', country='美国',
 name='MS in Electrical and Computer Engineering', name_cn='电气与计算机工程硕士', field='EEE/ECE',
 background='电气、计算机工程或密切相关 4 年学士；偏好工程/CS 背景，也接受其他能驾驭课程者。',
 prereq='核心 ECE：电路、电子、信号与系统、通信、控制、嵌入式；数学（线代、概率统计）+ Python/C/C++。',
 gpa_lang='本科；TOEFL 84（各项 22/22/18/22）或 IELTS 7.0', gre='可选（2026 入学周期）',
 note='电子/电气/通信/机电匹配；CS 需补电路/信号；制造需补电子与编程。',
 url='https://www.ece.cmu.edu/academics/ms-ece/requirements.html')
add(tmpl='robotics', id='UPENN-ROBO', uni='University of Pennsylvania', uni_cn='宾夕法尼亚大学', country='美国',
 name='MSE in Robotics (ROBO)', name_cn='机器人学硕士', field='机器人',
 background='CS、电气工程、机械工程或密切相关学士；跨 CIS/ME/ESE 联合。',
 prereq='微积分、线性代数、概率统计、编程（C++/Python）、数据结构/算法；至少一门机器人相关课（控制/视觉/机械设计）。',
 gpa_lang='本科；语言按 Penn 官网', gre='不需要/按官网',
 note='机电/机器人/电子/机械匹配；AI/CS 需补机械或控制；制造需补编程与数学。',
 url='https://www.grasp.upenn.edu/academics/masters-degree-program/robotics-masters-faqs/')
add(tmpl='robotics', id='UMICH-ROBO', uni='University of Michigan', uni_cn='密歇根大学安娜堡分校', country='美国',
 name='MS in Robotics', name_cn='机器人学硕士', field='机器人',
 background='工程背景推荐但非强制；偏好机械/电子/CS；重视科研与推荐信。',
 prereq='微积分、线性代数、概率、编程与工程/定量基础；机器人/控制/感知课程加分。',
 gpa_lang='本科；语言按 Rackham 官网', gre='可选',
 note='跨学科机器人；机电/机器人/电子/机械匹配；CS/AI 需补机械/控制。',
 url='https://robotics.umich.edu/academics/graduate/admissions/')
add(tmpl='eee', id='UIUC-ECE', uni='University of Illinois Urbana-Champaign', uni_cn='伊利诺伊大学厄巴纳-香槟分校', country='美国',
 name='MS in Electrical and Computer Engineering', name_cn='电气与计算机工程硕士', field='EEE/ECE',
 background='电气或计算机工程课程（或密切相关）；物理/数学/CS 背景需证明足够 ECE 基础；GPA 3.0，实际 3.5+ 常见。',
 prereq='电磁场与波、电子电路/物理电子、网络与系统（傅里叶/拉普拉斯）、能量转换、概率论；缺项需补本科课程。',
 gpa_lang='GPA ≥3.0（近两年），TOEFL 96 / IELTS 6.5（单项 6.0）', gre='可选',
 note='电子/电气/通信/机电（电子部分）强匹配；CS/制造/微电子需补电磁/能量/系统。',
 url='https://ece.illinois.edu/academics/grad/msphd-manual/backreq')
add(tmpl='eee', id='GT-ECE', uni='Georgia Institute of Technology', uni_cn='佐治亚理工学院', country='美国',
 name='MS in Electrical and Computer Engineering', name_cn='电气与计算机工程硕士', field='EEE/ECE',
 background='工程/理科相关学士；偏好电气/计算机工程，其他工程/CS/物理也会考虑。',
 prereq='数学（微积分、线代、概率）、物理、电路/电子/信号/通信；编程与数据结构/算法；部分方向要求电磁/DSP/半导体。',
 gpa_lang='本科；IELTS 7.0 / TOEFL 90（单项 19）', gre='可选',
 note='电子/电气/通信/机电匹配；CS 需补电路与信号；制造需补电子核心。',
 url='https://www.ece.gatech.edu/future-students/graduate-admissions')
add(tmpl='robotics', id='GT-ROBO', uni='Georgia Institute of Technology', uni_cn='佐治亚理工学院', country='美国',
 name='MS in Robotics', name_cn='机器人学硕士', field='机器人',
 background='六学院联合；欢迎多样工程/理科背景；按申请入口学院审核；一般 GPA 3.3+。',
 prereq='数学、编程、工程/计算基础；按 home school（ECE/ME/CS/AE/BME/Physics）要求；控制/感知/机械/AI 基础。',
 gpa_lang='GPA 约 3.3+；语言 IELTS 7.0 / TOEFL 90', gre='可选',
 note='机器人/机电/电子/机械/CS 均可按方向申请；制造需补编程与机器人/控制。',
 url='https://catalog.gatech.edu/programs/robotics-ms/robotics-ms.pdf')
add(tmpl='cs_se', id='USC-CS', uni='University of Southern California', uni_cn='南加州大学', country='美国',
 name='MS in Computer Science – Scientists and Engineers', name_cn='计算机科学硕士（理工科背景）', field='CS转换',
 background='工程或定量学科（科学/数学）学士，CS 背景有限；2 年制，含 USC 校内编程与基础课。',
 prereq='面向工程/理科背景；推荐 CS 与数学基础；编程预备课 CSCI 455 与基础课必须在 USC 修，不可转学分。',
 gpa_lang='本科；语言按 USC 官网', gre='不需要（2027 申请）',
 note='非 CS 工程背景非常友好；CS/AI/数据科学背景应申常规 MS CS，不建议此方向。',
 url='https://viterbigradadmission.usc.edu/programs/masters/msprograms/computer-science/ms-cs-scientists-engineers/',
 exclude=['UCST','UICS','UAIT-TC','UAIT-SIP','UDSB','UDMT','UINT'])
add(tmpl='align', id='NEU-CS', uni='Northeastern University', uni_cn='东北大学', country='美国',
 name='MS in Computer Science – Align', name_cn='计算机科学硕士（Align，转专业）', field='CS转换',
 background='任何学科本科；无需技术背景，先修 2 学期 bridge 课程；GPA 3.0。',
 prereq='无 CS 先修要求；任何本科专业均可；2 学期桥梁课程打基础。',
 gpa_lang='GPA 3.0；TOEFL 90 / IELTS 6.5（官网建议）', gre='可选',
 note='非 CS 工程/制造/电子背景零门槛转码；CS 背景可申但更适合常规 MSCS；注意 2+2/3+1 不豁免语言。',
 url='https://www.khoury.northeastern.edu/programs/align-masters-of-science-in-computer-science/')

# ---------- Europe ----------
add(tmpl='cs_strict_math', id='ETH-CS', uni='ETH Zurich', uni_cn='苏黎世联邦理工学院', country='瑞士',
 name='MSc in Computer Science', name_cn='计算机科学硕士', field='CS',
 background='CS 或密切相关的数学/物理/EE/机械等学士；竞争极强。',
 prereq='强数学（微积分、线代、离散、概率）、算法、数据结构、编程；CS 核心（OS、体系结构、理论）；相关背景可能带条件录取。',
 gpa_lang='优秀本科成绩；语言 C1（雅思 7.0/托福 100）', gre='不需要',
 note='CS/信息计算背景 + 数学证明可冲；工程背景跨度大，建议先申相关方向如 DS/EEIT。',
 url='https://ethz.ch/en/studies/master/degree-programmes/engineering-sciences/computer-science.html')
add(tmpl='ds', id='ETH-DS', uni='ETH Zurich', uni_cn='苏黎世联邦理工学院', country='瑞士',
 name='MSc in Data Science', name_cn='数据科学硕士', field='DS',
 background='CS/数学/物理/EE/机械等相关学士；强数学与编程。',
 prereq='数学/概率统计、编程、算法、数据建模；工程背景需证明数学与编程深度。',
 gpa_lang='优秀本科成绩；语言 C1', gre='不需要',
 note='数据科学/AI/CS 匹配；UDSB 数学/统计强但编程仅 C++ 与数学学分需核实；电子/机电需补编程与统计。',
 url='https://ethz.ch/en/studies/master/degree-programmes/engineering-sciences/data-science.html')
add(tmpl='robotics', id='ETH-ROBO', uni='ETH Zurich', uni_cn='苏黎世联邦理工学院', country='瑞士',
 name='MSc in Robotics, Systems and Control', name_cn='机器人、系统与控制硕士', field='机器人',
 background='EE、机械、CS、机器人或相关学士；可能带条件录取。',
 prereq='数学、机械/控制、电子、编程；机器人/系统控制核心；可补学分。',
 gpa_lang='优秀本科成绩；语言 C1', gre='不需要',
 note='机器人/机电/电子/机械强匹配；AI/CS 需补机械/控制与数学；制造需补编程与电子。',
 url='https://ethz.ch/en/studies/master/degree-programmes/engineering-sciences/robotics-systems-and-control.html')
add(tmpl='mech', id='ETH-ME', uni='ETH Zurich', uni_cn='苏黎世联邦理工学院', country='瑞士',
 name='MSc in Mechanical Engineering', name_cn='机械工程硕士', field='机械',
 background='机械工程学士或密切相关；偏好机械/制造/航空/机电。',
 prereq='力学、热流、材料、设计/制造、数学；跨专业需补机械核心。',
 gpa_lang='优秀本科成绩；语言 C1', gre='不需要',
 note='机械/智能制造/机电匹配；电子/电气/CS 不在 qualifying disciplines 内。',
 url='https://ethz.ch/en/studies/master/degree-programmes/engineering-sciences/mechanical-engineering.html',
 restrict=['UMRS','URBE','UIME'])
add(tmpl='eee', id='ETH-ETIT', uni='ETH Zurich', uni_cn='苏黎世联邦理工学院', country='瑞士',
 name='MSc in Electrical Engineering and Information Technology', name_cn='电气工程与信息技术硕士', field='EEE',
 background='EEIT 或密切相关学士；优秀成绩，可能条件录取。',
 prereq='数学、电路/电子、信号/系统、通信/控制、编程；EE 核心。',
 gpa_lang='优秀本科成绩；语言 C1', gre='不需要',
 note='电气/电子/通信/机电匹配；CS/制造需补 EE 核心。',
 url='https://ethz.ch/en/studies/master/degree-programmes/engineering-sciences/electrical-engineering-and-information-technology.html')
add(tmpl='cs_strict_math', id='EPFL-CS', uni='EPFL', uni_cn='洛桑联邦理工学院', country='瑞士',
 name='MSc in Computer Science', name_cn='计算机科学硕士', field='CS',
 background='CS 或通信系统学士（或密切相关理工科，成绩优秀）；竞争极强。',
 prereq='数学（微积分、离散、线代、概率）、算法、数据结构、数据库、编程（Python/Java/C++）、OS/体系结构/理论；缺课可要求补学分。',
 gpa_lang='优秀本科成绩；英语 C1', gre='不需要',
 note='CS 背景主申；EPFL 对数学/CS 核心要求明确，UICS 与 UCST 数学学分需核实；其他工程跨度大。',
 url='https://www.epfl.ch/schools/ic/education/master/computer-science/education-master-computer-science-admission-criteria/')
add(tmpl='robotics', id='EPFL-ROBO', uni='EPFL', uni_cn='洛桑联邦理工学院', country='瑞士',
 name='MSc in Robotics', name_cn='机器人学硕士', field='机器人',
 background='CS、EEE、机械或相关交叉学士；要求在 CS/EEE/ME 三个领域中至少两个领域优秀。',
 prereq='至少两个领域（CS/EEE/ME）优秀；数学、编程、控制、机电基础；可补学分。',
 gpa_lang='优秀本科成绩；英语 C1', gre='不需要',
 note='最看重跨学科双领域：URBE/UMRS（ME+EEE/CS）、UAIT-SIP（CS+EEE）、UINT（CS+EEE）较有特色；纯 EE/ME 缺第二领域需补。',
 url='https://www.epfl.ch/education/master/programs/robotics/')
add(tmpl='cs_strict_math', id='TUD-CS', uni='Delft University of Technology', uni_cn='代尔夫特理工大学', country='荷兰',
 name='MSc Computer Science', name_cn='计算机科学硕士', field='CS',
 background='计算机相关学士，需满足 120 EC 计算机类课程与数学要求；非 EU/EEA 需 GRE。',
 prereq='至少 120 EC 计算机相关：数学 15 EC、软件 30 EC（含 15 EC 项目）、系统 10 EC、CS 基础 15 EC、数据 15 EC、研究 15 EC；GPA ≥75%。',
 gpa_lang='CGPA ≥75%（双一流/211 可 80%，详见官网）；IELTS 6.5（6.0）/ TOEFL 90', gre='非 EU/EEA 需 GRE',
 note='严格按 120 EC 计算机课程审核；仅 CS/信息计算/数据科学/AI/物联网/数字媒体部分匹配，其他工科学分结构不满足。',
 url='https://www.tudelft.nl/en/education/programmes/masters/cs/msc-computer-science/admission-and-application',
 restrict=['UCST','UICS','UAIT-TC','UAIT-SIP','UDSB','UDMT','UINT'])
add(tmpl='robotics', id='TUD-ROBO', uni='Delft University of Technology', uni_cn='代尔夫特理工大学', country='荷兰',
 name='MSc Robotics', name_cn='机器人学硕士', field='机器人',
 background='国际生要求机械工程或航空航天工程或密切相关的学士；荷兰桥梁课程不对国际生开放。',
 prereq='Python、线性代数、统计、控制理论、机电、刚体动力学；需在动机信中逐门对应课程代码与成绩。',
 gpa_lang='CGPA ≥75%；IELTS 6.5（6.0）', gre='不需要',
 note='国际生无桥梁课程！仅机械/航空航天/密切相关（机器人、机电）可申；CS/电子/电气不属密切相关，不建议。',
 url='https://www.tudelft.nl/en/education/programmes/masters/robotics/msc-robotics/admission-and-application',
 restrict=['UMRS','URBE','UIME'])

# add template fields
for t in T:
  if t.get('tmpl') == 'align':
    t['req'] = {'M':1,'P':1,'D':1,'A':1,'E':1,'R':1}
    t['weights'] = {'M':10,'P':10,'D':10,'A':10,'E':30,'R':30}
  t.pop('tmpl', None)

out = {
  'updated': '2026-12-18',
  'scope': '西浦人工智能与先进技术学院（AIAT）10 个工科专业 + 太仓工科（URBE/UIME/UINT/UMSE，含已在 AIAT 的 UAIT-TC/UDSB），共 14 个本科专业。',
  'method': '基于各校官网公布的 degree background / prerequisite courses，抽象为 7 类先修能力（数学、编程、CS 核心、AI、电子、机械机器人与控制、集成电路），按 XJTLU 官方培养方案的课程覆盖程度做 0–2 级匹配；分数为课程匹配度而非录取概率。',
  'categories': {
    'M': '数学/统计', 'P': '编程/软件', 'D': '数据结构/算法/CS 核心', 'A': 'AI/ML/数据',
    'E': '电路/电子/器件', 'S': '信号/系统/通信', 'R': '机械/机器人/控制/制造', 'I': '集成电路/半导体'
  },
  'majors': MAJORS,
  'targets': T
}
os.makedirs('/Users/zhj/Documents/Major/website/data', exist_ok=True)
with open('/Users/zhj/Documents/Major/website/data/masters.json','w',encoding='utf-8') as f:
  json.dump(out, f, ensure_ascii=False, indent=1)
print('targets', len(T), 'majors', len(MAJORS))
