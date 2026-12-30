# 匹配质量审计报告（自动生成）

> 由 `scripts/audit_matches.py` 生成；公式与前端 `evaluate()` 一致（score = Σ w·min(学生档/要求档,1)/Σw×100）。
> 说明：矛盾清单基于 note 关键词扫描 + 复算等级自动生成，note 常同时覆盖多个专业（例如「A 最对口；B 跨度大」），因此清单是**人工复核候选**，不等于已确认错误。


## 工科硕士匹配（`masters.json`）

- 专业 14 × 项目 146；可申组合 1935（X 不适用 109）
- 等级分布：A 422（占可申 22%）/ B 381 / C 457 / D 675
- 100 分组合 415 个（占可申 21%）；≥80% 可申专业为 A 的饱和项目 7 个
- 学分门槛(credit_gate) 项目 9 个；CONV 转换型 8 个
  - credit_gate：ED-DS、TUM-ROBO、KTH-SCR、KTH-EPE、DTU-EE、KTH-CEEE、KTH-SEE、DTU-CBE、KTH-EMB
  - CONV：ICL-CS、UCL-CS、BRIST-CS、NEU-CS、NUS-MCOMP-GT、UPENN-MASCS、GLA-SD、BHM-CS

### 1) 乐观矛盾：A/B 等级但选校提示含负面措辞（130 组，需人工裁决）

| 项目 | 专业 | 等级 | 分数 | 提示中的措辞 |
|---|---|---|---|---|
| MAN-ACS | UAIT-TC | A | 100 | 跨度大 |
| SHEF-ACS | UAIT-TC | A | 100 | 跨度大 |
| HKUST-IT | UAIT-TC | A | 100 | 跨度大 |
| ETH-CS | UAIT-TC | B | 85 | 跨度大 |
| EPFL-CS | UAIT-TC | B | 85 | 跨度大 |
| OXF-ACS | UAIT-TC | B | 85 | 不建议 |
| CAM-MLMI | UAIT-TC | B | 88 | 不适合 |
| TUM-INFO | UAIT-TC | B | 85 | 跨度大 |
| OXF-STAT | UAIT-TC | B | 82 | 不建议 |
| CAM-ACS | UAIT-TC | A | 100 | 不建议 |
| UPENN-CIS | UAIT-TC | B | 85 | 不建议 |
| MAN-ACS | UAIT-SIP | B | 78 | 跨度大 |
| SHEF-ACS | UAIT-SIP | B | 78 | 跨度大 |
| CAM-MLMI | UAIT-SIP | B | 88 | 不适合 |
| OXF-STAT | UAIT-SIP | B | 82 | 不建议 |
| CAM-ACS | UAIT-SIP | B | 78 | 不建议 |
| POLYU-EE | UAIT-SIP | B | 90 | 跨度大 |
| DTU-EE | UAIT-SIP | B | 90 | 不建议 |
| UCL-IOT | UAIT-SIP | A | 100 | 不建议 |
| MAN-ACS | UDMT | A | 100 | 跨度大 |
| SHEF-ACS | UDMT | A | 100 | 跨度大 |
| HKUST-IT | UDMT | A | 100 | 跨度大 |
| ETH-CS | UDMT | B | 85 | 跨度大 |
| EPFL-CS | UDMT | B | 85 | 跨度大 |
| CAM-ACS | UDMT | A | 100 | 不建议 |
| UPENN-CIS | UDMT | B | 85 | 不建议 |
| UCL-IOT | UDMT | A | 100 | 不建议 |
| MAN-ACS | UDSB | B | 90 | 跨度大 |
| SHEF-ACS | UDSB | B | 90 | 跨度大 |
| HKUST-IT | UDSB | B | 88 | 跨度大 |
| OXF-STAT | UDSB | B | 82 | 不建议 |
| CAM-ACS | UDSB | B | 90 | 不建议 |
| ICL-CS | UMRS | A | 100 | 不适用 |
| UCL-CS | UMRS | A | 100 | 不适用 |
| BRIST-CS | UMRS | A | 100 | 不适用 |
| NUS-ME | UMRS | A | 100 | 跨度大 |
| USC-CS | UMRS | A | 100 | 不建议 |
| TUD-ROBO | UMRS | A | 100 | 不建议 |
| OXF-STAT | UMRS | B | 80 | 不建议 |
| GLA-SD | UMRS | A | 100 | 不适用 |
| BHM-CS | UMRS | A | 100 | 不适用 |
| POLYU-EE | UMRS | A | 100 | 跨度大 |
| DTU-EE | UMRS | A | 100 | 不建议 |
| SHEF-PSLP | UMRS | B | 80 | 不建议 |
| UCL-IOT | UMRS | A | 100 | 不建议 |
| ICL-CS | UEST | A | 100 | 不适用 |
| UCL-CS | UEST | A | 100 | 不适用 |
| BRIST-CS | UEST | A | 100 | 不适用 |
| USC-CS | UEST | A | 100 | 不建议 |
| NTU-IC | UEST | A | 100 | 不匹配 |
| GLA-SD | UEST | A | 100 | 不适用 |
| BHM-CS | UEST | A | 100 | 不适用 |
| POLYU-EE | UEST | A | 100 | 跨度大 |
| DTU-EE | UEST | A | 100 | 不建议 |
| SHEF-PSLP | UEST | B | 80 | 不建议 |
| UCL-IOT | UEST | A | 100 | 不建议 |
| ICL-CS | UEEA | A | 100 | 不适用 |
| UCL-CS | UEEA | A | 100 | 不适用 |
| BRIST-CS | UEEA | A | 100 | 不适用 |
| USC-CS | UEEA | A | 100 | 不建议 |
| NTU-IC | UEEA | B | 70 | 不匹配 |
| GLA-SD | UEEA | A | 100 | 不适用 |
| BHM-CS | UEEA | A | 100 | 不适用 |
| POLYU-EE | UEEA | A | 100 | 跨度大 |
| DTU-EE | UEEA | A | 100 | 不建议 |
| SHEF-PSLP | UEEA | B | 80 | 不建议 |
| UCL-IOT | UEEA | A | 100 | 不建议 |
| MAN-ACS | UCST | A | 100 | 跨度大 |
| SHEF-ACS | UCST | A | 100 | 跨度大 |
| HKUST-IT | UCST | A | 100 | 跨度大 |
| ETH-CS | UCST | B | 85 | 跨度大 |
| EPFL-CS | UCST | B | 85 | 跨度大 |
| OXF-ACS | UCST | B | 85 | 不建议 |
| TUM-INFO | UCST | B | 85 | 跨度大 |
| CAM-ACS | UCST | A | 100 | 不建议 |
| UPENN-CIS | UCST | B | 85 | 不建议 |
| UCL-IOT | UCST | A | 100 | 不建议 |
| ICL-CS | UTEL | A | 100 | 不适用 |
| UCL-CS | UTEL | A | 100 | 不适用 |
| BRIST-CS | UTEL | A | 100 | 不适用 |
| USC-CS | UTEL | A | 100 | 不建议 |
| NTU-IC | UTEL | B | 70 | 不匹配 |
| GLA-SD | UTEL | A | 100 | 不适用 |
| BHM-CS | UTEL | A | 100 | 不适用 |
| POLYU-EE | UTEL | A | 100 | 跨度大 |
| DTU-EE | UTEL | A | 100 | 不建议 |
| SHEF-PSLP | UTEL | B | 80 | 不建议 |
| UCL-IOT | UTEL | A | 100 | 不建议 |
| MAN-ACS | UICS | A | 100 | 跨度大 |
| SHEF-ACS | UICS | A | 100 | 跨度大 |
| HKUST-IT | UICS | A | 100 | 跨度大 |
| ETH-CS | UICS | B | 85 | 跨度大 |
| EPFL-CS | UICS | B | 85 | 跨度大 |
| OXF-ACS | UICS | B | 85 | 不建议 |
| TUM-INFO | UICS | B | 85 | 跨度大 |
| CAM-ACS | UICS | A | 100 | 不建议 |
| UPENN-CIS | UICS | B | 85 | 不建议 |
| ICL-CS | URBE | A | 100 | 不适用 |
| UCL-CS | URBE | A | 100 | 不适用 |
| MAN-ACS | URBE | B | 78 | 跨度大 |
| BRIST-CS | URBE | A | 100 | 不适用 |
| SHEF-ACS | URBE | B | 78 | 跨度大 |
| NUS-ME | URBE | A | 100 | 跨度大 |
| USC-CS | URBE | A | 100 | 不建议 |
| TUD-ROBO | URBE | B | 88 | 不建议 |
| CAM-MLMI | URBE | B | 88 | 不适合 |
| OXF-STAT | URBE | B | 82 | 不建议 |
| CAM-ACS | URBE | B | 78 | 不建议 |
| GLA-SD | URBE | A | 100 | 不适用 |
| BHM-CS | URBE | A | 100 | 不适用 |
| SHEF-PSLP | URBE | B | 80 | 不建议 |
| UCL-IOT | URBE | B | 85 | 不建议 |
| NUS-ME | UIME | A | 100 | 跨度大 |
| SHEF-PSLP | UIME | B | 80 | 不建议 |
| MAN-ACS | UINT | B | 90 | 跨度大 |
| SHEF-ACS | UINT | B | 90 | 跨度大 |
| HKUST-IT | UINT | B | 88 | 跨度大 |
| CAM-ACS | UINT | B | 90 | 不建议 |
| SHEF-PSLP | UINT | B | 80 | 不建议 |
| UCL-IOT | UINT | A | 100 | 不建议 |
| ICL-CS | UMSE | A | 100 | 不适用 |
| UCL-CS | UMSE | A | 100 | 不适用 |
| BRIST-CS | UMSE | A | 100 | 不适用 |
| USC-CS | UMSE | B | 83 | 不建议 |
| NTU-IC | UMSE | B | 92 | 不匹配 |
| GLA-SD | UMSE | A | 100 | 不适用 |
| BHM-CS | UMSE | A | 100 | 不适用 |
| POLYU-EE | UMSE | B | 75 | 跨度大 |
| DTU-EE | UMSE | B | 75 | 不建议 |
| SHEF-PSLP | UMSE | B | 80 | 不建议 |

### 2) 悲观矛盾：C/D 等级但选校提示含强正面措辞（132 组，需人工裁决）

| 项目 | 专业 | 等级 | 分数 | 提示中的措辞 |
|---|---|---|---|---|
| ICL-IC | UAIT-TC | D | 18 | 最对口 |
| HKU-MICRO | UAIT-TC | D | 18 | 最对口 |
| SOT-DS | UAIT-TC | D | None | 最匹配 |
| NTU-SPML | UAIT-TC | D | 35 | 最对口 |
| NTU-IC | UAIT-TC | D | 18 | 最对口 |
| NTU-SMM | UAIT-TC | D | 25 | 最对口、直接匹配 |
| ICL-POWER | UAIT-TC | D | 20 | 最对口 |
| CUHK-MICRO | UAIT-TC | D | 18 | 最对口 |
| LEE-EMB | UAIT-TC | C | 68 | 最对口 |
| ICL-IC | UAIT-SIP | D | 32 | 最对口 |
| HKU-MICRO | UAIT-SIP | D | 32 | 最对口 |
| SOT-DS | UAIT-SIP | D | None | 最匹配 |
| NTU-SPML | UAIT-SIP | C | 72 | 最对口 |
| NTU-IC | UAIT-SIP | D | 32 | 最对口 |
| NTU-SMM | UAIT-SIP | C | 62 | 最对口、直接匹配 |
| TUM-INFO | UAIT-SIP | C | 60 | 最匹配 |
| CUHK-MICRO | UAIT-SIP | D | 32 | 最对口 |
| AALTO-CS | UAIT-SIP | C | 60 | 最对口 |
| ICL-IC | UDMT | D | 32 | 最对口 |
| ED-AI | UDMT | C | 68 | 直接匹配 |
| HKU-MICRO | UDMT | D | 32 | 最对口 |
| SOT-DS | UDMT | D | None | 最匹配 |
| NTU-DSDS | UDMT | C | 65 | 最匹配 |
| NTU-SPML | UDMT | C | 62 | 最对口 |
| NTU-IC | UDMT | D | 32 | 最对口 |
| NTU-SMM | UDMT | D | 25 | 最对口、直接匹配 |
| TUM-INFO | UDMT | D | None | 最匹配 |
| ICL-POWER | UDMT | C | 57 | 最对口 |
| CUHK-MICRO | UDMT | D | 32 | 最对口 |
| ICL-IC | UDSB | D | 18 | 最对口 |
| ED-AI | UDSB | C | 78 | 直接匹配 |
| HKU-MICRO | UDSB | D | 18 | 最对口 |
| SOT-DS | UDSB | D | None | 最匹配 |
| NTU-SPML | UDSB | D | 35 | 最对口 |
| NTU-IC | UDSB | D | 18 | 最对口 |
| NTU-SMM | UDSB | D | 25 | 最对口、直接匹配 |
| TUM-INFO | UDSB | D | None | 最匹配 |
| ICL-POWER | UDSB | D | 20 | 最对口 |
| CUHK-MICRO | UDSB | D | 18 | 最对口 |
| AALTO-CS | UDSB | C | 75 | 最对口 |
| LEE-EMB | UDSB | D | 50 | 最对口 |
| ICL-IC | UMRS | D | 40 | 最对口 |
| ED-AI | UMRS | C | 70 | 直接匹配 |
| HKU-MICRO | UMRS | D | 40 | 最对口 |
| SOT-DS | UMRS | D | None | 最匹配 |
| NTU-IC | UMRS | D | 40 | 最对口 |
| TUM-INFO | UMRS | D | None | 最匹配 |
| CUHK-MICRO | UMRS | D | 40 | 最对口 |
| AALTO-CS | UMRS | C | 65 | 最对口 |
| ED-AI | UEST | D | 50 | 直接匹配 |
| SOT-DS | UEST | D | None | 最匹配 |
| NTU-DSDS | UEST | C | 60 | 最匹配 |
| NTU-SMM | UEST | C | 62 | 最对口、直接匹配 |
| TUM-INFO | UEST | D | None | 最匹配 |
| AALTO-CS | UEST | C | 65 | 最对口 |
| ED-AI | UEEA | D | 50 | 直接匹配 |
| SOT-DS | UEEA | D | None | 最匹配 |
| NTU-DSDS | UEEA | C | 60 | 最匹配 |
| NTU-SPML | UEEA | C | 68 | 最对口 |
| NTU-SMM | UEEA | C | 62 | 最对口、直接匹配 |
| TUM-INFO | UEEA | D | None | 最匹配 |
| AALTO-CS | UEEA | C | 65 | 最对口 |
| ICL-IC | UCST | D | 32 | 最对口 |
| ED-AI | UCST | C | 68 | 直接匹配 |
| HKU-MICRO | UCST | D | 32 | 最对口 |
| SOT-DS | UCST | C | 62 | 最匹配 |
| NTU-DSDS | UCST | C | 65 | 最匹配 |
| NTU-SPML | UCST | C | 62 | 最对口 |
| NTU-IC | UCST | D | 32 | 最对口 |
| NTU-SMM | UCST | D | 25 | 最对口、直接匹配 |
| ICL-POWER | UCST | C | 57 | 最对口 |
| CUHK-MICRO | UCST | D | 32 | 最对口 |
| ED-AI | UTEL | D | 50 | 直接匹配 |
| SOT-DS | UTEL | D | None | 最匹配 |
| NTU-DSDS | UTEL | C | 60 | 最匹配 |
| NTU-SMM | UTEL | C | 62 | 最对口、直接匹配 |
| TUM-INFO | UTEL | D | None | 最匹配 |
| AALTO-CS | UTEL | C | 65 | 最对口 |
| ICL-IC | UICS | D | 18 | 最对口 |
| ED-AI | UICS | C | 68 | 直接匹配 |
| HKU-MICRO | UICS | D | 18 | 最对口 |
| SOT-DS | UICS | C | 62 | 最匹配 |
| NTU-DSDS | UICS | C | 65 | 最匹配 |
| NTU-SPML | UICS | D | 35 | 最对口 |
| NTU-IC | UICS | D | 18 | 最对口 |
| NTU-SMM | UICS | D | 25 | 最对口、直接匹配 |
| ICL-POWER | UICS | D | 20 | 最对口 |
| CUHK-MICRO | UICS | D | 18 | 最对口 |
| LEE-EMB | UICS | D | 50 | 最对口 |
| ICL-IC | URBE | D | 32 | 最对口 |
| HKU-MICRO | URBE | D | 32 | 最对口 |
| SOT-DS | URBE | D | None | 最匹配 |
| NTU-SPML | URBE | D | 45 | 最对口 |
| NTU-IC | URBE | D | 32 | 最对口 |
| TUM-INFO | URBE | D | None | 最匹配 |
| ICL-POWER | URBE | D | 52 | 最对口 |
| CUHK-MICRO | URBE | D | 32 | 最对口 |
| AALTO-CS | URBE | C | 60 | 最对口 |
| UCL-PSE | URBE | C | 60 | 最对口 |
| ICL-IC | UIME | D | 22 | 最对口 |
| ED-AI | UIME | D | 32 | 直接匹配 |
| HKU-MICRO | UIME | D | 22 | 最对口 |
| SOT-DS | UIME | D | None | 最匹配 |
| NTU-DSDS | UIME | D | 35 | 最匹配 |
| NTU-SPML | UIME | D | 35 | 最对口 |
| NTU-IC | UIME | D | 22 | 最对口 |
| TUM-INFO | UIME | D | None | 最匹配 |
| ICL-POWER | UIME | D | 42 | 最对口 |
| CUHK-MICRO | UIME | D | 22 | 最对口 |
| NUS-MCOMP-GT | UIME | C | 56 | 首选 |
| AALTO-CS | UIME | D | 15 | 最对口 |
| UCL-PSE | UIME | C | 60 | 最对口 |
| ICL-IC | UINT | D | 32 | 最对口 |
| ED-AI | UINT | C | 57 | 直接匹配 |
| HKU-MICRO | UINT | D | 32 | 最对口 |
| SOT-DS | UINT | D | None | 最匹配 |
| NTU-DSDS | UINT | C | 65 | 最匹配 |
| NTU-SPML | UINT | C | 62 | 最对口 |
| NTU-IC | UINT | D | 32 | 最对口 |
| NTU-SMM | UINT | C | 62 | 最对口、直接匹配 |
| TUM-INFO | UINT | D | None | 最匹配 |
| ICL-POWER | UINT | C | 62 | 最对口 |
| CUHK-MICRO | UINT | D | 32 | 最对口 |
| AALTO-CS | UINT | C | 75 | 最对口 |
| UCL-PSE | UINT | C | 60 | 最对口 |
| ED-AI | UMSE | D | 22 | 直接匹配 |
| SOT-DS | UMSE | D | None | 最匹配 |
| NTU-DSDS | UMSE | D | 30 | 最匹配 |
| NTU-SPML | UMSE | D | 40 | 最对口 |
| NTU-SMM | UMSE | C | 62 | 最对口、直接匹配 |
| TUM-INFO | UMSE | D | None | 最匹配 |
| AALTO-CS | UMSE | D | 25 | 最对口 |

### 3) 画像等级 vs 必修关联学分漂移（11 条，自动归类关键词表见 scripts/p1_enrich.py，需人工复核）

| 专业 | 能力类 | 漂移描述 |
|---|---|---|
| UAIT-TC | S | 画像 0 但有必修关联学分 5.0 |
| UAIT-TC | B | 画像 1 但必修关联学分 0 |
| UMRS | D | 画像 1 但必修关联学分 0 |
| UEST | A | 画像 0 但有必修关联学分 5.0 |
| UEEA | D | 画像 1 但必修关联学分 0 |
| UEEA | A | 画像 0 但有必修关联学分 5.0 |
| UCST | R | 画像 0 但有必修关联学分 5.0 |
| UTEL | D | 画像 1 但必修关联学分 0 |
| UTEL | A | 画像 0 但有必修关联学分 5.0 |
| UINT | B | 画像 2 但必修关联学分 0 |
| UMSE | S | 画像 0 但有必修关联学分 5.0 |

### 4) 饱和项目（≥80% 可申专业判 A，7 个）

| 项目 | 中文名 | 大学 | A 数 / 可申数 |
|---|---|---|---|
| ICL-CS | 计算机科学硕士（转专业） | 帝国理工学院 | 6 / 7 |
| UCL-CS | 计算机科学硕士（转专业） | 伦敦大学学院 | 6 / 7 |
| BRIST-CS | 计算机科学硕士（转专业） | 布里斯托大学 | 6 / 7 |
| NUS-MCOMP-GT | 计算机硕士（转专业通识方向） | 新加坡国立大学 | 13 / 14 |
| UPENN-MASCS | 应用计算机科学硕士（原 MCIT 转轨） | 宾夕法尼亚大学 | 13 / 14 |
| GLA-SD | 软件开发硕士（转专业） | 格拉斯哥大学 | 6 / 7 |
| BHM-CS | 计算机科学硕士（转专业） | 伯明翰大学 | 6 / 7 |

分数分布（按 10 分一档，可申组合）：50–59: 195，60–69: 305，70–79: 140，80–89: 272，90–99: 121，100–109: 422

## 商科硕士匹配（`bmasters.json`）

- 专业 11 × 项目 277；可申组合 3047（X 不适用 0）
- 等级分布：A 1255（占可申 41%）/ B 842 / C 378 / D 572
- 100 分组合 1150 个（占可申 38%）；≥80% 可申专业为 A 的饱和项目 50 个
- 学分门槛(credit_gate) 项目 0 个；CONV 转换型 14 个
  - CONV：WAR-BWAI、WAR-BWC、WAR-BWM、WAR-BWOM、WAR-BWF、WAR-DAI、WAR-IB、WAR-MGMT、MAN-IBM、MAN-IME、IMP-MIM、BRI-MGT、GLA-MGT、SOU-MGT

### 1) 乐观矛盾：A/B 等级但选校提示含负面措辞（111 组，需人工裁决）

| 项目 | 专业 | 等级 | 分数 | 提示中的措辞 |
|---|---|---|---|---|
| LSE-ACCAF | UACC | B | 82 | 跨度大 |
| IMP-FA | UACC | B | 82 | 跨度大 |
| ED-AFM | UACC | B | 82 | 跨度大 |
| KCL-AAFM | UACC | A | 100 | 跨度大 |
| BRI-AAS | UACC | A | 100 | 跨度大 |
| BRI-ECDS | UACC | B | 78 | 不建议 |
| GLA-IAFM | UACC | A | 100 | 跨度大 |
| BHM-AF | UACC | B | 82 | 跨度大 |
| BHM-EADS | UACC | B | 78 | 跨度大 |
| LEE-AF | UACC | B | 82 | 跨度大 |
| NOT-AF | UACC | B | 82 | 跨度大 |
| DUR-ACC | UACC | A | 100 | 跨度大 |
| DUR-FAF | UACC | B | 82 | 跨度大 |
| SOU-ACCAF | UACC | A | 100 | 不建议 |
| BRI-ECDS | UIBL | B | 78 | 不建议 |
| BHM-EADS | UIBL | B | 78 | 跨度大 |
| KCL-AAFM | UBAD | B | 70 | 跨度大 |
| BRI-AAS | UBAD | B | 70 | 跨度大 |
| BRI-ECDS | UBAD | B | 78 | 不建议 |
| BHM-EADS | UBAD | B | 78 | 跨度大 |
| KCL-AAFM | UMKT | B | 70 | 跨度大 |
| BRI-AAS | UMKT | B | 70 | 跨度大 |
| BRI-ECDS | UMKT | B | 78 | 不建议 |
| BHM-EADS | UMKT | B | 78 | 跨度大 |
| KCL-AAFM | UDIM | B | 70 | 跨度大 |
| BRI-AAS | UDIM | B | 70 | 跨度大 |
| BRI-ECDS | UDIM | B | 78 | 不建议 |
| BHM-EADS | UDIM | B | 78 | 跨度大 |
| KCL-AAFM | UHRP | B | 70 | 跨度大 |
| BRI-AAS | UHRP | B | 70 | 跨度大 |
| BRI-ECDS | UHRP | B | 78 | 不建议 |
| BHM-EADS | UHRP | B | 78 | 跨度大 |
| HKUST-MSCECON | UECO | A | 100 | 不建议 |
| LSE-FINEC | UECO | B | 78 | 不建议 |
| LSE-FINMATH | UECO | B | 82 | 不建议 |
| LSE-ECON | UECO | A | 100 | 不建议 |
| LSE-EME | UECO | A | 100 | 不建议 |
| IMP-RMFE | UECO | B | 82 | 不建议 |
| IMP-AIEP | UECO | B | 78 | 不建议 |
| UCL-ECON | UECO | A | 100 | 不建议 |
| KCL-AAFM | UECO | B | 70 | 跨度大 |
| KCL-FAP | UECO | B | 82 | 不建议 |
| BRI-AAS | UECO | B | 70 | 跨度大 |
| BRI-ECDS | UECO | B | 78 | 不建议 |
| GLA-FINEC | UECO | B | 78 | 不建议 |
| GLA-FE | UECO | B | 82 | 不建议 |
| GLA-ECON | UECO | A | 100 | 不建议 |
| BHM-EADS | UECO | B | 78 | 跨度大 |
| LEE-QFIN | UECO | B | 82 | 不建议 |
| SOU-ACTU | UECO | A | 100 | 不建议 |
| HKUST-MSCECON | UECF | A | 100 | 不建议 |
| LSE-ACCAF | UECF | B | 82 | 跨度大 |
| LSE-FINEC | UECF | A | 100 | 不建议 |
| LSE-FINMATH | UECF | A | 100 | 不建议 |
| LSE-ECON | UECF | A | 100 | 不建议 |
| LSE-EME | UECF | A | 100 | 不建议 |
| IMP-FA | UECF | B | 82 | 跨度大 |
| IMP-RMFE | UECF | A | 100 | 不建议 |
| IMP-AIEP | UECF | B | 78 | 不建议 |
| UCL-ECON | UECF | A | 100 | 不建议 |
| ED-AFM | UECF | B | 82 | 跨度大 |
| KCL-AAFM | UECF | B | 70 | 跨度大 |
| KCL-FAP | UECF | A | 100 | 不建议 |
| BRI-AAS | UECF | B | 70 | 跨度大 |
| BRI-ECDS | UECF | B | 78 | 不建议 |
| GLA-FINEC | UECF | A | 100 | 不建议 |
| GLA-FE | UECF | A | 100 | 不建议 |
| GLA-ECON | UECF | A | 100 | 不建议 |
| BHM-AF | UECF | B | 82 | 跨度大 |
| BHM-EADS | UECF | B | 78 | 跨度大 |
| LEE-AF | UECF | B | 82 | 跨度大 |
| LEE-QFIN | UECF | A | 100 | 不建议 |
| NOT-AF | UECF | B | 82 | 跨度大 |
| DUR-FAF | UECF | B | 82 | 跨度大 |
| SOU-ACTU | UECF | A | 100 | 不建议 |
| HKUST-MSCECON | UFDA | B | 75 | 不建议 |
| LSE-ACCAF | UFDA | B | 82 | 跨度大 |
| LSE-FINEC | UFDA | A | 100 | 不建议 |
| LSE-FINMATH | UFDA | A | 100 | 不建议 |
| LSE-ECON | UFDA | B | 75 | 不建议 |
| LSE-EME | UFDA | B | 75 | 不建议 |
| IMP-FA | UFDA | B | 82 | 跨度大 |
| IMP-RMFE | UFDA | A | 100 | 不建议 |
| IMP-AIEP | UFDA | A | 100 | 不建议 |
| UCL-ECON | UFDA | B | 75 | 不建议 |
| ED-AFM | UFDA | B | 82 | 跨度大 |
| KCL-AAFM | UFDA | B | 70 | 跨度大 |
| KCL-FAP | UFDA | A | 100 | 不建议 |
| BRI-AAS | UFDA | B | 70 | 跨度大 |
| BRI-ECDS | UFDA | A | 100 | 不建议 |
| GLA-FINEC | UFDA | A | 100 | 不建议 |
| GLA-FE | UFDA | A | 100 | 不建议 |
| GLA-ECON | UFDA | B | 75 | 不建议 |
| BHM-AF | UFDA | B | 82 | 跨度大 |
| BHM-EADS | UFDA | A | 100 | 跨度大 |
| LEE-AF | UFDA | B | 82 | 跨度大 |
| LEE-QFIN | UFDA | A | 100 | 不建议 |
| NOT-AF | UFDA | B | 82 | 跨度大 |
| DUR-FAF | UFDA | B | 82 | 跨度大 |
| SOU-ACTU | UFDA | A | 100 | 不建议 |
| IMP-AIEP | UIMS | B | 82 | 不建议 |
| KCL-AAFM | UIMS | B | 70 | 跨度大 |
| BRI-AAS | UIMS | B | 70 | 跨度大 |
| BRI-ECDS | UIMS | A | 100 | 不建议 |
| BHM-EADS | UIMS | A | 100 | 跨度大 |
| LSE-FINMATH | USCM | B | 82 | 不建议 |
| IMP-RMFE | USCM | B | 82 | 不建议 |
| KCL-FAP | USCM | B | 82 | 不建议 |
| GLA-FE | USCM | B | 82 | 不建议 |
| LEE-QFIN | USCM | B | 82 | 不建议 |
| SOU-ACTU | USCM | B | 85 | 不建议 |

### 2) 悲观矛盾：C/D 等级但选校提示含强正面措辞（486 组，需人工裁决）

| 项目 | 专业 | 等级 | 分数 | 提示中的措辞 |
|---|---|---|---|---|
| NUS-MSHCMA | UACC | C | 65 | 最对口 |
| WAR-FINE | UACC | C | 60 | 最对口 |
| WAR-MKTST | UACC | D | 40 | 最对口 |
| MAN-DMKT | UACC | D | 40 | 最对口 |
| MAN-MKT | UACC | D | 40 | 最对口 |
| MAN-HRMER | UACC | C | 65 | 最对口 |
| MAN-BPSY | UACC | C | 65 | 最对口 |
| LSE-FIN | UACC | D | 50 | 最对口 |
| LSE-FINPE | UACC | D | 50 | 最对口 |
| LSE-FINRISK | UACC | D | 50 | 最对口 |
| LSE-HRO | UACC | C | 65 | 最对口 |
| IMP-FIN | UACC | D | 50 | 最对口 |
| IMP-IWM | UACC | D | 50 | 最对口 |
| IMP-ESB | UACC | C | 60 | 最对口 |
| IMP-MKT | UACC | D | 40 | 最对口 |
| UCL-FIN | UACC | D | 50 | 最对口 |
| UCL-FDS | UACC | C | 62 | 最对口 |
| UCL-PA | UACC | C | 65 | 最对口 |
| ED-FI | UACC | D | 50 | 最对口 |
| ED-HRM | UACC | C | 65 | 最对口 |
| ED-IHRM | UACC | C | 65 | 最对口 |
| KCL-DM | UACC | D | 42 | 最对口 |
| KCL-HRM | UACC | C | 65 | 最对口 |
| BRI-FI | UACC | D | 50 | 最对口 |
| BRI-GBF | UACC | D | 50 | 最对口 |
| BRI-MGT-IHRM | UACC | C | 65 | 最对口 |
| BRI-MKT | UACC | D | 40 | 最对口 |
| BRI-HRM | UACC | C | 65 | 最对口 |
| GLA-IBF | UACC | D | 50 | 最对口 |
| GLA-IFIN | UACC | D | 50 | 最对口 |
| GLA-ICFB | UACC | D | 50 | 最对口 |
| GLA-ISM | UACC | D | 40 | 最对口 |
| GLA-MGT-HRM | UACC | C | 65 | 最对口 |
| GLA-EIBF | UACC | C | 60 | 最对口 |
| BHM-FINEC | UACC | C | 60 | 最对口 |
| BHM-FM | UACC | D | 50 | 最对口 |
| BHM-HRM | UACC | C | 65 | 最对口 |
| BHM-MKT | UACC | D | 40 | 最对口 |
| LEE-BF | UACC | D | 50 | 最对口 |
| LEE-FI | UACC | D | 50 | 最对口 |
| LEE-DHRM | UACC | C | 65 | 最对口 |
| LEE-MMA | UACC | D | 40 | 最对口 |
| LEE-CAMS | UACC | D | 42 | 最对口 |
| LEE-IMM | UACC | D | 40 | 最对口 |
| LEE-HRM | UACC | C | 65 | 最对口 |
| NOT-BF | UACC | D | 50 | 最对口 |
| NOT-FI | UACC | D | 50 | 最对口 |
| NOT-DM | UACC | D | 42 | 最对口 |
| NOT-MKT | UACC | D | 40 | 最对口 |
| NOT-HRMO | UACC | C | 65 | 最对口 |
| DUR-FIN | UACC | D | 50 | 最对口 |
| DUR-FFI | UACC | D | 50 | 最对口 |
| DUR-FCIF | UACC | D | 50 | 最对口 |
| DUR-MKT | UACC | D | 40 | 最对口 |
| SOU-BF | UACC | D | 50 | 最对口 |
| SOU-DM | UACC | D | 40 | 最对口 |
| SOU-FIN | UACC | D | 50 | 最对口 |
| SOU-FINV | UACC | D | 50 | 最对口 |
| SOU-MKA | UACC | D | 42 | 最对口 |
| SOU-MKM | UACC | D | 40 | 最对口 |
| SOU-HRM | UACC | C | 65 | 最对口 |
| HKU-MSAF | UIBL | D | 48 | 最对口 |
| NUS-MSCACC | UIBL | D | 50 | 最对口 |
| NTU-MSCACC | UIBL | D | 30 | 最对口 |
| WAR-AFM | UIBL | D | 48 | 最对口 |
| WAR-ACCS | UIBL | D | 40 | 最对口 |
| WAR-FINE | UIBL | C | 60 | 最对口 |
| LSE-ACCAF | UIBL | D | 48 | 最对口 |
| LSE-ACCAN | UIBL | D | 50 | 最对口 |
| LSE-FIN | UIBL | D | 50 | 最对口 |
| LSE-FINPE | UIBL | D | 50 | 最对口 |
| LSE-FINRISK | UIBL | D | 50 | 最对口 |
| IMP-FIN | UIBL | D | 50 | 最对口 |
| IMP-FA | UIBL | D | 48 | 最对口 |
| IMP-IWM | UIBL | D | 50 | 最对口 |
| IMP-ESB | UIBL | C | 60 | 最对口 |
| UCL-FIN | UIBL | D | 50 | 最对口 |
| UCL-FDS | UIBL | C | 62 | 最对口 |
| ED-AFM | UIBL | D | 48 | 最对口 |
| ED-FI | UIBL | D | 50 | 最对口 |
| KCL-AAFM | UIBL | D | 40 | 最对口 |
| BRI-AAS | UIBL | D | 40 | 最对口 |
| BRI-AF | UIBL | D | 48 | 最对口 |
| BRI-FI | UIBL | D | 50 | 最对口 |
| BRI-GBF | UIBL | D | 50 | 最对口 |
| GLA-IAFM | UIBL | D | 30 | 最对口 |
| GLA-IFA | UIBL | D | 50 | 最对口 |
| GLA-IBF | UIBL | D | 50 | 最对口 |
| GLA-IFIN | UIBL | D | 50 | 最对口 |
| GLA-ICFB | UIBL | D | 50 | 最对口 |
| GLA-EIBF | UIBL | C | 60 | 最对口 |
| BHM-AF | UIBL | D | 48 | 最对口 |
| BHM-FINEC | UIBL | C | 60 | 最对口 |
| BHM-FM | UIBL | D | 50 | 最对口 |
| LEE-AF | UIBL | D | 48 | 最对口 |
| LEE-BF | UIBL | D | 50 | 最对口 |
| LEE-FI | UIBL | D | 50 | 最对口 |
| NOT-AF | UIBL | D | 48 | 最对口 |
| NOT-BF | UIBL | D | 50 | 最对口 |
| NOT-FI | UIBL | D | 50 | 最对口 |
| DUR-ACC | UIBL | D | 30 | 最对口 |
| DUR-FIN | UIBL | D | 50 | 最对口 |
| DUR-FAF | UIBL | D | 48 | 最对口 |
| DUR-FFI | UIBL | D | 50 | 最对口 |
| DUR-FCIF | UIBL | D | 50 | 最对口 |
| SOU-ACCAF | UIBL | D | 30 | 最对口 |
| SOU-ACCM | UIBL | D | 48 | 最对口 |
| SOU-BF | UIBL | D | 50 | 最对口 |
| SOU-FIN | UIBL | D | 50 | 最对口 |
| SOU-FINV | UIBL | D | 50 | 最对口 |
| HKU-MSAF | UBAD | C | 65 | 最对口 |
| NTU-MSCACC | UBAD | C | 65 | 最对口 |
| WAR-AFM | UBAD | C | 65 | 最对口 |
| WAR-FINE | UBAD | C | 60 | 最对口 |
| LSE-ACCAF | UBAD | C | 65 | 最对口 |
| LSE-FIN | UBAD | D | 50 | 最对口 |
| LSE-FINPE | UBAD | D | 50 | 最对口 |
| LSE-FINRISK | UBAD | D | 50 | 最对口 |
| IMP-FIN | UBAD | D | 50 | 最对口 |
| IMP-FA | UBAD | C | 65 | 最对口 |
| IMP-IWM | UBAD | D | 50 | 最对口 |
| IMP-ESB | UBAD | C | 60 | 最对口 |
| UCL-FIN | UBAD | D | 50 | 最对口 |
| UCL-FDS | UBAD | C | 62 | 最对口 |
| ED-AFM | UBAD | C | 65 | 最对口 |
| ED-FI | UBAD | D | 50 | 最对口 |
| BRI-AF | UBAD | C | 65 | 最对口 |
| BRI-FI | UBAD | D | 50 | 最对口 |
| BRI-GBF | UBAD | D | 50 | 最对口 |
| GLA-IAFM | UBAD | C | 65 | 最对口 |
| GLA-IBF | UBAD | D | 50 | 最对口 |
| GLA-IFIN | UBAD | D | 50 | 最对口 |
| GLA-ICFB | UBAD | D | 50 | 最对口 |
| GLA-EIBF | UBAD | C | 60 | 最对口 |
| BHM-AF | UBAD | C | 65 | 最对口 |
| BHM-FINEC | UBAD | C | 60 | 最对口 |
| BHM-FM | UBAD | D | 50 | 最对口 |
| LEE-AF | UBAD | C | 65 | 最对口 |
| LEE-BF | UBAD | D | 50 | 最对口 |
| LEE-FI | UBAD | D | 50 | 最对口 |
| NOT-AF | UBAD | C | 65 | 最对口 |
| NOT-BF | UBAD | D | 50 | 最对口 |
| NOT-FI | UBAD | D | 50 | 最对口 |
| DUR-ACC | UBAD | C | 65 | 最对口 |
| DUR-FIN | UBAD | D | 50 | 最对口 |
| DUR-FAF | UBAD | C | 65 | 最对口 |
| DUR-FFI | UBAD | D | 50 | 最对口 |
| DUR-FCIF | UBAD | D | 50 | 最对口 |
| SOU-ACCAF | UBAD | C | 65 | 最对口 |
| SOU-ACCM | UBAD | C | 65 | 最对口 |
| SOU-BF | UBAD | D | 50 | 最对口 |
| SOU-FIN | UBAD | D | 50 | 最对口 |
| SOU-FINV | UBAD | D | 50 | 最对口 |
| HKU-MSAF | UMKT | C | 65 | 最对口 |
| NTU-MSCACC | UMKT | C | 65 | 最对口 |
| WAR-AFM | UMKT | C | 65 | 最对口 |
| WAR-FINE | UMKT | C | 60 | 最对口 |
| LSE-ACCAF | UMKT | C | 65 | 最对口 |
| LSE-FIN | UMKT | D | 50 | 最对口 |
| LSE-FINPE | UMKT | D | 50 | 最对口 |
| LSE-FINRISK | UMKT | D | 50 | 最对口 |
| IMP-FIN | UMKT | D | 50 | 最对口 |
| IMP-FA | UMKT | C | 65 | 最对口 |
| IMP-IWM | UMKT | D | 50 | 最对口 |
| IMP-ESB | UMKT | C | 60 | 最对口 |
| UCL-FIN | UMKT | D | 50 | 最对口 |
| UCL-FDS | UMKT | C | 62 | 最对口 |
| ED-AFM | UMKT | C | 65 | 最对口 |
| ED-FI | UMKT | D | 50 | 最对口 |
| BRI-AF | UMKT | C | 65 | 最对口 |
| BRI-FI | UMKT | D | 50 | 最对口 |
| BRI-GBF | UMKT | D | 50 | 最对口 |
| GLA-IAFM | UMKT | C | 65 | 最对口 |
| GLA-IBF | UMKT | D | 50 | 最对口 |
| GLA-IFIN | UMKT | D | 50 | 最对口 |
| GLA-ICFB | UMKT | D | 50 | 最对口 |
| GLA-EIBF | UMKT | C | 60 | 最对口 |
| BHM-AF | UMKT | C | 65 | 最对口 |
| BHM-FINEC | UMKT | C | 60 | 最对口 |
| BHM-FM | UMKT | D | 50 | 最对口 |
| LEE-AF | UMKT | C | 65 | 最对口 |
| LEE-BF | UMKT | D | 50 | 最对口 |
| LEE-FI | UMKT | D | 50 | 最对口 |
| NOT-AF | UMKT | C | 65 | 最对口 |
| NOT-BF | UMKT | D | 50 | 最对口 |
| NOT-FI | UMKT | D | 50 | 最对口 |
| DUR-ACC | UMKT | C | 65 | 最对口 |
| DUR-FIN | UMKT | D | 50 | 最对口 |
| DUR-FAF | UMKT | C | 65 | 最对口 |
| DUR-FFI | UMKT | D | 50 | 最对口 |
| DUR-FCIF | UMKT | D | 50 | 最对口 |
| SOU-ACCAF | UMKT | C | 65 | 最对口 |
| SOU-ACCM | UMKT | C | 65 | 最对口 |
| SOU-BF | UMKT | D | 50 | 最对口 |
| SOU-FIN | UMKT | D | 50 | 最对口 |
| SOU-FINV | UMKT | D | 50 | 最对口 |
| HKU-MSAF | UDIM | C | 65 | 最对口 |
| NUS-MSHCMA | UDIM | C | 65 | 最对口 |
| NTU-MSCACC | UDIM | C | 65 | 最对口 |
| WAR-AFM | UDIM | C | 65 | 最对口 |

### 3) 画像等级 vs 必修关联学分漂移（5 条，自动归类关键词表见 scripts/p1_enrich.py，需人工复核）

| 专业 | 能力类 | 漂移描述 |
|---|---|---|
| UACC | K | 画像 0 但有必修关联学分 5.0 |
| UMKT | E | 画像 1 但必修关联学分 0 |
| UIMS | R | 画像 1 但必修关联学分 0 |
| USCM | Q | 画像 2 但必修关联学分 0 |
| USCM | K | 画像 1 但必修关联学分 0 |

### 4) 饱和项目（≥80% 可申专业判 A，50 个）

| 项目 | 中文名 | 大学 | A 数 / 可申数 |
|---|---|---|---|
| HKU-MFWM | 家族财富管理硕士 | 香港大学 | 10 / 11 |
| HKU-MGM | 全球管理硕士 | 香港大学 | 11 / 11 |
| HKU-MWM | 财富管理硕士 | 香港大学 | 10 / 11 |
| HKUST-MSCFOFB | 家族办公室与家族企业理学硕士 | 香港科技大学 | 10 / 11 |
| CUHK-MIM | 管理学硕士 | 香港中文大学 | 11 / 11 |
| CUHK-MSCFBM | 家族企业理学硕士 | 香港中文大学 | 11 / 11 |
| CUHK-MSCGWM | 全球财富管理理学硕士 | 香港中文大学 | 10 / 11 |
| CUHK-MSCRE | 房地产理学硕士 | 香港中文大学 | 10 / 11 |
| CUHK-MSCSGB | 可持续全球商业理学硕士 | 香港中文大学 | 10 / 11 |
| NUS-MSGFIN | 可持续与绿色金融理学硕士 | 新加坡国立大学 | 10 / 11 |
| NUS-MIM | 管理学硕士 | 新加坡国立大学 | 11 / 11 |
| NUS-MSCRE | 房地产理学硕士 | 新加坡国立大学 | 10 / 11 |
| NUS-MSCSTRAT | 战略分析与创新理学硕士 | 新加坡国立大学 | 11 / 11 |
| NTU-MIM | 管理学硕士 | 南洋理工大学 | 11 / 11 |
| WAR-BWAI | 商业与人工智能硕士 | 华威大学 | 11 / 11 |
| WAR-BWC | 商业与咨询硕士 | 华威大学 | 11 / 11 |
| WAR-BWM | 商业与市场营销硕士 | 华威大学 | 11 / 11 |
| WAR-BWOM | 商业与运营管理硕士 | 华威大学 | 11 / 11 |
| WAR-BWF | 商业与金融硕士 | 华威大学 | 11 / 11 |
| WAR-DAI | 数字化与人工智能领导力硕士 | 华威大学 | 11 / 11 |
| WAR-IB | 国际商务硕士 | 华威大学 | 11 / 11 |
| WAR-MGMT | 管理学硕士 | 华威大学 | 11 / 11 |
| MAN-IBM | 国际商务与管理硕士 | 曼彻斯特大学 | 11 / 11 |
| MAN-SB | 可持续商业硕士 | 曼彻斯特大学 | 10 / 11 |
| MAN-IME | 创新管理与创业硕士 | 曼彻斯特大学 | 11 / 11 |
| LSE-REEF | 房地产经济与金融理学硕士 | 伦敦政治经济学院（LSE） | 10 / 11 |
| LSE-EECC | 环境经济与气候变化理学硕士 | 伦敦政治经济学院（LSE） | 10 / 11 |
| LSE-MGT | 管理学理学硕士 | 伦敦政治经济学院（LSE） | 11 / 11 |
| LSE-GMGT | 全球管理学理学硕士（两年制） | 伦敦政治经济学院（LSE） | 11 / 11 |
| LSE-MSEA | 管理、战略与经济分析理学硕士 | 伦敦政治经济学院（LSE） | 11 / 11 |
| IMP-MIM | 管理学理学硕士 | 帝国理工学院 | 11 / 11 |
| IMP-CCMF | 气候变化、管理与金融理学硕士 | 帝国理工学院 | 10 / 11 |
| UCL-MGMT | 管理学理学硕士 | 伦敦大学学院（UCL） | 11 / 11 |
| ED-CCFI | 气候变化金融与投资理学硕士 | 爱丁堡大学 | 10 / 11 |
| ED-MGT | 管理学理学硕士 | 爱丁堡大学 | 11 / 11 |
| KCL-SFR | 可持续金融与报告理学硕士 | 伦敦国王学院（KCL） | 10 / 11 |
| BRI-MGT | 管理学理学硕士 | 布里斯托大学 | 11 / 11 |
| BRI-MGT-SUS | 管理学（可持续性）理学硕士 | 布里斯托大学 | 10 / 11 |
| BRI-MGT-PM | 管理学（项目管理）理学硕士 | 布里斯托大学 | 11 / 11 |
| GLA-FIN | 金融与管理理学硕士 | 格拉斯哥大学 | 11 / 11 |
| GLA-MGT | 管理学理学硕士 | 格拉斯哥大学 | 11 / 11 |
| BHM-MGT | 管理学理学硕士 | 伯明翰大学 | 11 / 11 |
| LEE-MGT | 管理学理学硕士 | 利兹大学 | 11 / 11 |
| LEE-SMBC | 战略管理与商业咨询理学硕士 | 利兹大学 | 11 / 11 |
| NOT-BM | 商业与管理理学硕士 | 诺丁汉大学 | 11 / 11 |
| NOT-MGT | 管理学理学硕士 | 诺丁汉大学 | 11 / 11 |
| DUR-MF | 管理与金融理学硕士 | 杜伦大学 | 11 / 11 |
| DUR-MGT | 管理学理学硕士 | 杜伦大学 | 11 / 11 |
| SOU-PM | 项目管理理学硕士 | 南安普顿大学 | 11 / 11 |
| SOU-MGT | 管理学理学硕士 | 南安普顿大学 | 11 / 11 |

分数分布（按 10 分一档，可申组合）：50–59: 443，60–69: 357，70–79: 315，80–89: 548，90–99: 105，100–109: 1150

## 理科硕士匹配（`smasters.json`）

- 专业 14 × 项目 70；可申组合 220（X 不适用 760）
- 等级分布：A 171（占可申 78%）/ B 39 / C 7 / D 3
- 100 分组合 171 个（占可申 78%）；≥80% 可申专业为 A 的饱和项目 13 个
- 学分门槛(credit_gate) 项目 0 个；CONV 转换型 0 个

### 1) 乐观矛盾：A/B 等级但选校提示含负面措辞（8 组，需人工裁决）

| 项目 | 专业 | 等级 | 分数 | 提示中的措辞 |
|---|---|---|---|---|
| SHF-HMG | UBMS | A | 100 | 不匹配 |
| SHF-HMG | UPHS | A | 100 | 不匹配 |
| SHF-HMG | UBIP | A | 100 | 不匹配 |
| SHF-PRM | UPSY | A | 100 | 不建议 |
| SHF-HMG | UBIF | A | 100 | 不匹配 |
| SHF-HMG | UBIO | A | 100 | 不匹配 |
| SHF-MATH | UAMA | A | 100 | 不适合 |
| WAR-MATH | UAMA | A | 100 | 不适合 |

### 2) 悲观矛盾：C/D 等级但选校提示含强正面措辞（5 组，需人工裁决）

| 项目 | 专业 | 等级 | 分数 | 提示中的措辞 |
|---|---|---|---|---|
| MAN-ENVMM | UMTS | C | 62 | 完全对口 |
| IMP-BIOINF | UBIP | C | 60 | 最对口 |
| SHF-ESD | UCHM | C | 65 | 完全对口 |
| MAN-MBDD | UAMA | D | 50 | 最对口 |
| MAN-MBDD | UFMA | D | 50 | 最对口 |

### 3) 画像等级 vs 必修关联学分漂移（20 条，自动归类关键词表见 scripts/p1_enrich.py，需人工复核）

| 专业 | 能力类 | 漂移描述 |
|---|---|---|
| UPHS | M | 画像 0 但有必修关联学分 5.0 |
| UMTS | B | 画像 0 但有必修关联学分 5.0 |
| UMTS | E | 画像 1 但必修关联学分 0 |
| UENV | M | 画像 0 但有必修关联学分 10.0 |
| UENV | D | 画像 1 但必修关联学分 0 |
| UBIP | P | 画像 0 但有必修关联学分 5.0 |
| UBIP | M | 画像 0 但有必修关联学分 5.0 |
| UBIP | D | 画像 1 但必修关联学分 0 |
| UCHM | B | 画像 1 但必修关联学分 0 |
| UCHM | M | 画像 1 但必修关联学分 0 |
| UCHM | D | 画像 1 但必修关联学分 0 |
| UCHM | E | 画像 1 但必修关联学分 0 |
| UAST | P | 画像 0 但有必修关联学分 5.0 |
| UPSY | M | 画像 1 但必修关联学分 0 |
| UPSY | D | 画像 1 但必修关联学分 0 |
| UBIF | P | 画像 0 但有必修关联学分 5.0 |
| UBIO | S | 画像 1 但必修关联学分 0 |
| UASC | P | 画像 0 但有必修关联学分 5.0 |
| UFMA | P | 画像 0 但有必修关联学分 5.0 |
| UFMA | R | 画像 2 但必修关联学分 0 |

### 4) 饱和项目（≥80% 可申专业判 A，13 个）

| 项目 | 中文名 | 大学 | A 数 / 可申数 |
|---|---|---|---|
| SHF-MBB | 分子生物学与生物技术 | 谢菲尔德大学 | 5 / 5 |
| SHF-HMG | 人类与分子遗传学 | 谢菲尔德大学 | 5 / 5 |
| SHF-CBT | 癌症生物学与治疗 | 谢菲尔德大学 | 5 / 5 |
| MAN-CELL | 细胞生物学 | 曼彻斯特大学 | 5 / 5 |
| MAN-CRMB | 癌症研究与分子生物医学 | 曼彻斯特大学 | 5 / 5 |
| SOT-ORDS | 运筹学与数据科学 | 南安普顿大学 | 5 / 5 |
| KCL-BMSR | 生物医学与分子科学研究 | 伦敦国王学院 | 5 / 5 |
| LEE-BBE | 生物技术与企业创业 | 利兹大学 | 5 / 5 |
| IMP-MULTI | 生物医学应用多组学 | 帝国理工学院 | 5 / 5 |
| CUHK-BBS | 生化与生物医学科学 | 香港中文大学 | 5 / 5 |
| CUHK-NFST | 营养、食品科学与技术 | 香港中文大学 | 5 / 5 |
| JHU-BIOTECH | 生物技术 | 约翰斯·霍普金斯大学 | 5 / 5 |
| GTN-BIOCH | 生物化学与分子生物学 | 乔治城大学 | 5 / 5 |

分数分布（按 10 分一档，可申组合）：50–59: 2，60–69: 7，70–79: 9，80–89: 30，100–109: 171
