# 匹配质量审计报告（自动生成）

> 由 `scripts/audit_matches.py` 生成；公式与前端 `evaluate()` 一致（score = Σ w·min(学生档/要求档,1)/Σw×100）。
> 说明：矛盾清单基于 note 关键词扫描 + 复算等级自动生成，note 常同时覆盖多个专业（例如「A 最对口；B 跨度大」），因此清单是**人工复核候选**，不等于已确认错误；「指向」列为该专业时优先复核。
> 已知盲区：`programmes.json` 的 stages 仅含 Stage 2–4，Stage 1（大一）的数学/物理等基础课不在 evidence 关键词扫描范围内，相关漂移已在 DRIFT_ACK 中注明。


## 工科硕士匹配（`masters.json`）

- 专业 14 × 项目 140；可申组合 1858（X 不适用 102）
- 等级分布：A 408（占可申 22%）/ B 393 / C 473 / D 584
- 100 分组合 401 个（占可申 22%）；≥80% 可申专业为 A 的饱和项目 12 个
- 学分门槛(credit_gate) 项目 7 个；CONV 转换型 8 个
  - credit_gate：ED-DS、TUM-ROBO、KTH-SCR、KTH-EPE、KTH-CEEE、KTH-SEE、KTH-EMB
  - CONV：ICL-CS、UCL-CS、BRIST-CS、NEU-CS、NUS-MCOMP-GT、UPENN-MASCS、GLA-SD、BHM-CS

### 1) 乐观矛盾：A/B 等级但选校提示含负面措辞（待复核 125 组；另有 3 组句级矛盾已复核为误伤，见 CONFLICT_ACK）


> 「同句」= note 同一句中既提及该专业又含负面措辞，**真矛盾候选，优先复核**；「同段/泛述」多为 note 针对其他专业的表述被关键词误伤。

| 项目 | 专业 | 等级 | 分数 | 提示中的措辞 | 指向 |
|---|---|---|---|---|---|
| MAN-ACS | UAIT-TC | A | 100 | 跨度大 | 泛述 |
| SHEF-ACS | UAIT-TC | A | 100 | 跨度大 | 泛述 |
| HKUST-IT | UAIT-TC | A | 100 | 跨度大 | 泛述 |
| ETH-CS | UAIT-TC | B | 85 | 跨度大 | 泛述 |
| EPFL-CS | UAIT-TC | B | 85 | 跨度大 | 泛述 |
| OXF-ACS | UAIT-TC | B | 85 | 不建议 | 泛述 |
| CAM-MLMI | UAIT-TC | B | 88 | 不适合 | 泛述 |
| TUM-INFO | UAIT-TC | B | 85 | 跨度大 | 泛述 |
| OXF-STAT | UAIT-TC | B | 82 | 不建议 | 同段 |
| CAM-ACS | UAIT-TC | A | 100 | 不建议 | 同段 |
| UCL-IOT | UAIT-TC | B | 75 | 不建议 | 泛述 |
| MAN-ACS | UAIT-SIP | B | 78 | 跨度大 | 泛述 |
| SHEF-ACS | UAIT-SIP | B | 78 | 跨度大 | 泛述 |
| CAM-MLMI | UAIT-SIP | B | 88 | 不适合 | 泛述 |
| OXF-STAT | UAIT-SIP | B | 82 | 不建议 | 泛述 |
| CAM-ACS | UAIT-SIP | B | 78 | 不建议 | 泛述 |
| POLYU-EE | UAIT-SIP | B | 90 | 跨度大 | 同段 |
| UCL-IOT | UAIT-SIP | A | 100 | 不建议 | 泛述 |
| MAN-ACS | UDMT | A | 100 | 跨度大 | 泛述 |
| SHEF-ACS | UDMT | A | 100 | 跨度大 | 泛述 |
| HKUST-IT | UDMT | A | 100 | 跨度大 | 泛述 |
| ETH-CS | UDMT | B | 85 | 跨度大 | 泛述 |
| EPFL-CS | UDMT | B | 85 | 跨度大 | 泛述 |
| CAM-ACS | UDMT | A | 100 | 不建议 | 同段 |
| UPENN-CIS | UDMT | B | 85 | 不建议 | 泛述 |
| UCL-IOT | UDMT | A | 100 | 不建议 | 泛述 |
| MAN-ACS | UDSB | B | 90 | 跨度大 | 泛述 |
| SHEF-ACS | UDSB | B | 90 | 跨度大 | 泛述 |
| HKUST-IT | UDSB | B | 88 | 跨度大 | 泛述 |
| OXF-STAT | UDSB | B | 82 | 不建议 | 同段 |
| CAM-ACS | UDSB | B | 90 | 不建议 | 泛述 |
| ICL-CS | UMRS | A | 100 | 不适用 | 泛述 |
| UCL-CS | UMRS | A | 100 | 不适用 | 泛述 |
| BRIST-CS | UMRS | A | 100 | 不适用 | 泛述 |
| NUS-ME | UMRS | A | 100 | 跨度大 | 泛述 |
| USC-CS | UMRS | A | 100 | 不建议 | 泛述 |
| TUD-ROBO | UMRS | A | 100 | 不建议 | 泛述 |
| OXF-STAT | UMRS | B | 80 | 不建议 | 泛述 |
| GLA-SD | UMRS | A | 100 | 不适用 | 泛述 |
| BHM-CS | UMRS | A | 100 | 不适用 | 泛述 |
| POLYU-EE | UMRS | A | 100 | 跨度大 | 同段 |
| SHEF-PSLP | UMRS | B | 80 | 不建议 | 泛述 |
| UCL-IOT | UMRS | A | 100 | 不建议 | 泛述 |
| ICL-CS | UEST | A | 100 | 不适用 | 泛述 |
| UCL-CS | UEST | A | 100 | 不适用 | 泛述 |
| BRIST-CS | UEST | A | 100 | 不适用 | 泛述 |
| USC-CS | UEST | A | 100 | 不建议 | 泛述 |
| NTU-IC | UEST | A | 100 | 不匹配 | 同段 |
| OXF-STAT | UEST | B | 80 | 不建议 | 泛述 |
| GLA-SD | UEST | A | 100 | 不适用 | 泛述 |
| BHM-CS | UEST | A | 100 | 不适用 | 泛述 |
| POLYU-EE | UEST | A | 100 | 跨度大 | 同段 |
| SHEF-PSLP | UEST | B | 80 | 不建议 | 泛述 |
| UCL-IOT | UEST | A | 100 | 不建议 | 泛述 |
| ICL-CS | UEEA | A | 100 | 不适用 | 泛述 |
| UCL-CS | UEEA | A | 100 | 不适用 | 泛述 |
| BRIST-CS | UEEA | A | 100 | 不适用 | 泛述 |
| USC-CS | UEEA | A | 100 | 不建议 | 泛述 |
| NTU-IC | UEEA | B | 70 | 不匹配 | 泛述 |
| OXF-STAT | UEEA | B | 80 | 不建议 | 泛述 |
| GLA-SD | UEEA | A | 100 | 不适用 | 泛述 |
| BHM-CS | UEEA | A | 100 | 不适用 | 泛述 |
| POLYU-EE | UEEA | A | 100 | 跨度大 | 同段 |
| SHEF-PSLP | UEEA | B | 80 | 不建议 | 泛述 |
| UCL-IOT | UEEA | A | 100 | 不建议 | 泛述 |
| MAN-ACS | UCST | A | 100 | 跨度大 | 泛述 |
| SHEF-ACS | UCST | A | 100 | 跨度大 | 泛述 |
| HKUST-IT | UCST | A | 100 | 跨度大 | 泛述 |
| ETH-CS | UCST | B | 85 | 跨度大 | 泛述 |
| EPFL-CS | UCST | B | 85 | 跨度大 | 同段 |
| OXF-ACS | UCST | B | 85 | 不建议 | 泛述 |
| TUM-INFO | UCST | B | 85 | 跨度大 | 泛述 |
| CAM-ACS | UCST | A | 100 | 不建议 | 同段 |
| UCL-IOT | UCST | A | 100 | 不建议 | 泛述 |
| ICL-CS | UTEL | A | 100 | 不适用 | 泛述 |
| UCL-CS | UTEL | A | 100 | 不适用 | 泛述 |
| BRIST-CS | UTEL | A | 100 | 不适用 | 泛述 |
| USC-CS | UTEL | A | 100 | 不建议 | 泛述 |
| NTU-IC | UTEL | B | 70 | 不匹配 | 泛述 |
| OXF-STAT | UTEL | B | 80 | 不建议 | 泛述 |
| GLA-SD | UTEL | A | 100 | 不适用 | 泛述 |
| BHM-CS | UTEL | A | 100 | 不适用 | 泛述 |
| POLYU-EE | UTEL | A | 100 | 跨度大 | 同段 |
| SHEF-PSLP | UTEL | B | 80 | 不建议 | 泛述 |
| UCL-IOT | UTEL | A | 100 | 不建议 | 泛述 |
| MAN-ACS | UICS | A | 100 | 跨度大 | 泛述 |
| SHEF-ACS | UICS | A | 100 | 跨度大 | 泛述 |
| HKUST-IT | UICS | A | 100 | 跨度大 | 泛述 |
| ETH-CS | UICS | B | 85 | 跨度大 | 泛述 |
| EPFL-CS | UICS | B | 85 | 跨度大 | 同段 |
| OXF-ACS | UICS | B | 85 | 不建议 | 泛述 |
| TUM-INFO | UICS | B | 85 | 跨度大 | 泛述 |
| CAM-ACS | UICS | A | 100 | 不建议 | 同段 |
| ICL-CS | URBE | A | 100 | 不适用 | 泛述 |
| UCL-CS | URBE | A | 100 | 不适用 | 泛述 |
| MAN-ACS | URBE | B | 78 | 跨度大 | 泛述 |
| BRIST-CS | URBE | A | 100 | 不适用 | 泛述 |
| SHEF-ACS | URBE | B | 78 | 跨度大 | 泛述 |
| NUS-ME | URBE | A | 100 | 跨度大 | 泛述 |
| USC-CS | URBE | A | 100 | 不建议 | 泛述 |
| TUD-ROBO | URBE | B | 88 | 不建议 | 泛述 |
| CAM-MLMI | URBE | B | 88 | 不适合 | 泛述 |
| OXF-STAT | URBE | B | 82 | 不建议 | 泛述 |
| CAM-ACS | URBE | B | 78 | 不建议 | 泛述 |
| GLA-SD | URBE | A | 100 | 不适用 | 泛述 |
| BHM-CS | URBE | A | 100 | 不适用 | 泛述 |
| SHEF-PSLP | URBE | B | 80 | 不建议 | 泛述 |
| UCL-IOT | URBE | B | 85 | 不建议 | 泛述 |
| NUS-ME | UIME | A | 100 | 跨度大 | 泛述 |
| SHEF-PSLP | UIME | B | 80 | 不建议 | 泛述 |
| MAN-ACS | UINT | B | 90 | 跨度大 | 泛述 |
| SHEF-ACS | UINT | B | 90 | 跨度大 | 泛述 |
| HKUST-IT | UINT | B | 88 | 跨度大 | 泛述 |
| CAM-ACS | UINT | B | 90 | 不建议 | 泛述 |
| SHEF-PSLP | UINT | B | 80 | 不建议 | 泛述 |
| UCL-IOT | UINT | A | 100 | 不建议 | 泛述 |
| ICL-CS | UMSE | A | 100 | 不适用 | 泛述 |
| UCL-CS | UMSE | A | 100 | 不适用 | 泛述 |
| BRIST-CS | UMSE | A | 100 | 不适用 | 泛述 |
| USC-CS | UMSE | B | 83 | 不建议 | 泛述 |
| NTU-IC | UMSE | B | 92 | 不匹配 | 泛述 |
| GLA-SD | UMSE | A | 100 | 不适用 | 泛述 |
| BHM-CS | UMSE | A | 100 | 不适用 | 泛述 |
| POLYU-EE | UMSE | B | 75 | 跨度大 | 同段 |
| SHEF-PSLP | UMSE | B | 80 | 不建议 | 泛述 |

### 2) 悲观矛盾：C/D 等级但选校提示含强正面措辞（待复核 118 组；另有 1 组句级矛盾已复核为误伤，见 CONFLICT_ACK）

| 项目 | 专业 | 等级 | 分数 | 提示中的措辞 | 指向 |
|---|---|---|---|---|---|
| ICL-IC | UAIT-TC | D | 18 | 最对口 | 泛述 |
| HKU-MICRO | UAIT-TC | D | 18 | 最对口 | 泛述 |
| SOT-DS | UAIT-TC | D | None | 最匹配 | 泛述 |
| NTU-SPML | UAIT-TC | D | 52 | 最对口 | 泛述 |
| NTU-IC | UAIT-TC | D | 18 | 最对口 | 泛述 |
| NTU-SMM | UAIT-TC | D | 25 | 最对口、直接匹配 | 泛述 |
| ICL-POWER | UAIT-TC | D | 30 | 最对口 | 泛述 |
| CUHK-MICRO | UAIT-TC | D | 18 | 最对口 | 泛述 |
| LEE-EMB | UAIT-TC | C | 68 | 最对口 | 泛述 |
| ICL-IC | UAIT-SIP | D | 32 | 最对口 | 泛述 |
| HKU-MICRO | UAIT-SIP | D | 32 | 最对口 | 泛述 |
| SOT-DS | UAIT-SIP | D | None | 最匹配 | 泛述 |
| NTU-IC | UAIT-SIP | D | 32 | 最对口 | 泛述 |
| NTU-SMM | UAIT-SIP | C | 62 | 最对口、直接匹配 | 泛述 |
| TUM-INFO | UAIT-SIP | C | 60 | 最匹配 | 泛述 |
| CUHK-MICRO | UAIT-SIP | D | 32 | 最对口 | 泛述 |
| ICL-IC | UDMT | D | 32 | 最对口 | 泛述 |
| ED-AI | UDMT | C | 68 | 直接匹配 | 泛述 |
| HKU-MICRO | UDMT | D | 32 | 最对口 | 泛述 |
| SOT-DS | UDMT | D | None | 最匹配 | 泛述 |
| NTU-DSDS | UDMT | C | 65 | 最匹配 | 泛述 |
| NTU-SPML | UDMT | C | 62 | 最对口 | 泛述 |
| NTU-IC | UDMT | D | 32 | 最对口 | 泛述 |
| NTU-SMM | UDMT | D | 25 | 最对口、直接匹配 | 泛述 |
| TUM-INFO | UDMT | D | None | 最匹配 | 泛述 |
| ICL-POWER | UDMT | C | 57 | 最对口 | 泛述 |
| CUHK-MICRO | UDMT | D | 32 | 最对口 | 泛述 |
| ICL-IC | UDSB | D | 18 | 最对口 | 泛述 |
| ED-AI | UDSB | C | 78 | 直接匹配 | 泛述 |
| HKU-MICRO | UDSB | D | 18 | 最对口 | 泛述 |
| SOT-DS | UDSB | D | None | 最匹配 | 泛述 |
| NTU-SPML | UDSB | D | 35 | 最对口 | 泛述 |
| NTU-IC | UDSB | D | 18 | 最对口 | 泛述 |
| NTU-SMM | UDSB | D | 25 | 最对口、直接匹配 | 泛述 |
| TUM-INFO | UDSB | D | None | 最匹配 | 泛述 |
| ICL-POWER | UDSB | D | 20 | 最对口 | 泛述 |
| CUHK-MICRO | UDSB | D | 18 | 最对口 | 泛述 |
| LEE-EMB | UDSB | D | 50 | 最对口 | 泛述 |
| ICL-IC | UMRS | D | 40 | 最对口 | 泛述 |
| ED-AI | UMRS | C | 70 | 直接匹配 | 泛述 |
| HKU-MICRO | UMRS | D | 40 | 最对口 | 泛述 |
| SOT-DS | UMRS | D | None | 最匹配 | 泛述 |
| NTU-IC | UMRS | D | 40 | 最对口 | 泛述 |
| TUM-INFO | UMRS | D | None | 最匹配 | 泛述 |
| CUHK-MICRO | UMRS | D | 40 | 最对口 | 泛述 |
| ED-AI | UEST | C | 70 | 直接匹配 | 泛述 |
| SOT-DS | UEST | D | None | 最匹配 | 泛述 |
| NTU-SMM | UEST | C | 62 | 最对口、直接匹配 | 泛述 |
| TUM-INFO | UEST | D | None | 最匹配 | 泛述 |
| ED-AI | UEEA | C | 70 | 直接匹配 | 泛述 |
| SOT-DS | UEEA | D | None | 最匹配 | 泛述 |
| NTU-SMM | UEEA | C | 62 | 最对口、直接匹配 | 泛述 |
| TUM-INFO | UEEA | D | None | 最匹配 | 泛述 |
| ICL-IC | UCST | D | 32 | 最对口 | 泛述 |
| ED-AI | UCST | C | 68 | 直接匹配 | 泛述 |
| HKU-MICRO | UCST | D | 32 | 最对口 | 泛述 |
| SOT-DS | UCST | C | 62 | 最匹配 | 泛述 |
| NTU-DSDS | UCST | C | 65 | 最匹配 | 泛述 |
| NTU-SPML | UCST | C | 62 | 最对口 | 泛述 |
| NTU-IC | UCST | D | 32 | 最对口 | 泛述 |
| NTU-SMM | UCST | D | 25 | 最对口、直接匹配 | 泛述 |
| ICL-POWER | UCST | C | 57 | 最对口 | 泛述 |
| CUHK-MICRO | UCST | D | 32 | 最对口 | 泛述 |
| ED-AI | UTEL | C | 70 | 直接匹配 | 泛述 |
| SOT-DS | UTEL | D | None | 最匹配 | 泛述 |
| NTU-SMM | UTEL | C | 62 | 最对口、直接匹配 | 泛述 |
| TUM-INFO | UTEL | D | None | 最匹配 | 泛述 |
| ICL-IC | UICS | D | 18 | 最对口 | 泛述 |
| ED-AI | UICS | C | 68 | 直接匹配 | 泛述 |
| HKU-MICRO | UICS | D | 18 | 最对口 | 泛述 |
| SOT-DS | UICS | C | 62 | 最匹配 | 泛述 |
| NTU-DSDS | UICS | C | 65 | 最匹配 | 泛述 |
| NTU-SPML | UICS | D | 35 | 最对口 | 泛述 |
| NTU-IC | UICS | D | 18 | 最对口 | 泛述 |
| NTU-SMM | UICS | D | 25 | 最对口、直接匹配 | 泛述 |
| ICL-POWER | UICS | D | 20 | 最对口 | 泛述 |
| CUHK-MICRO | UICS | D | 18 | 最对口 | 泛述 |
| LEE-EMB | UICS | D | 50 | 最对口 | 泛述 |
| ICL-IC | URBE | D | 32 | 最对口 | 泛述 |
| HKU-MICRO | URBE | D | 32 | 最对口 | 泛述 |
| SOT-DS | URBE | D | None | 最匹配 | 泛述 |
| NTU-SPML | URBE | D | 45 | 最对口 | 泛述 |
| NTU-IC | URBE | D | 32 | 最对口 | 泛述 |
| TUM-INFO | URBE | D | None | 最匹配 | 泛述 |
| ICL-POWER | URBE | D | 52 | 最对口 | 泛述 |
| CUHK-MICRO | URBE | D | 32 | 最对口 | 泛述 |
| UCL-PSE | URBE | C | 60 | 最对口 | 泛述 |
| ICL-IC | UIME | D | 22 | 最对口 | 泛述 |
| ED-AI | UIME | D | 32 | 直接匹配 | 泛述 |
| HKU-MICRO | UIME | D | 22 | 最对口 | 泛述 |
| SOT-DS | UIME | D | None | 最匹配 | 泛述 |
| NTU-DSDS | UIME | D | 35 | 最匹配 | 泛述 |
| NTU-SPML | UIME | D | 35 | 最对口 | 泛述 |
| NTU-IC | UIME | D | 22 | 最对口 | 泛述 |
| TUM-INFO | UIME | D | None | 最匹配 | 泛述 |
| ICL-POWER | UIME | D | 42 | 最对口 | 泛述 |
| CUHK-MICRO | UIME | D | 22 | 最对口 | 泛述 |
| NUS-MCOMP-GT | UIME | C | 56 | 首选 | 泛述 |
| UCL-PSE | UIME | C | 60 | 最对口 | 泛述 |
| ICL-IC | UINT | D | 32 | 最对口 | 泛述 |
| ED-AI | UINT | C | 57 | 直接匹配 | 泛述 |
| HKU-MICRO | UINT | D | 32 | 最对口 | 泛述 |
| SOT-DS | UINT | D | None | 最匹配 | 泛述 |
| NTU-DSDS | UINT | C | 65 | 最匹配 | 泛述 |
| NTU-SPML | UINT | C | 62 | 最对口 | 泛述 |
| NTU-IC | UINT | D | 32 | 最对口 | 泛述 |
| NTU-SMM | UINT | C | 62 | 最对口、直接匹配 | 泛述 |
| TUM-INFO | UINT | D | None | 最匹配 | 泛述 |
| ICL-POWER | UINT | C | 62 | 最对口 | 泛述 |
| CUHK-MICRO | UINT | D | 32 | 最对口 | 泛述 |
| UCL-PSE | UINT | C | 60 | 最对口 | 泛述 |
| ED-AI | UMSE | D | 22 | 直接匹配 | 泛述 |
| SOT-DS | UMSE | D | None | 最匹配 | 泛述 |
| NTU-DSDS | UMSE | D | 30 | 最匹配 | 泛述 |
| NTU-SPML | UMSE | D | 40 | 最对口 | 泛述 |
| NTU-SMM | UMSE | C | 62 | 最对口、直接匹配 | 泛述 |
| TUM-INFO | UMSE | D | None | 最匹配 | 泛述 |
| LEE-EMB | UMSE | C | 62 | 最对口 | 泛述 |

### 3) 画像等级 vs 必修关联学分漂移（待复核 0 条；已人工复核并保留 6 条见 DRIFT_ACK）


（无待复核漂移。）

<details><summary>已人工复核保留（6 条，见脚本 DRIFT_ACK）</summary>

| 专业 | 能力类 | 复核结论 |
|---|---|---|
| UAIT-TC | B | 画像 B=1 来自 IOT214 嵌入系统（2.5 学分选修），画像含选修路径，保留 |
| UMRS | D | D=1 来自 CSI306 嵌入式计算机系统等选修，画像含选修路径，保留 |
| UEEA | D | D=1 来自 CSI306 选修，保留 |
| UCST | R | MEC208 测试仪表与控制系统为 Level 1 服务课，不构成机械/机器人能力，R=0 保留 |
| UTEL | D | D=1 来自 COS307/CSI306 选修，保留 |
| UINT | B | 同 UAIT-TC：嵌入式仅 IOT214 单门 2.5 学分选修（B=1），保留 |

</details>

### 4) 饱和项目（≥80% 可申专业判 A，12 个）

| 项目 | 中文名 | 大学 | A 数 / 可申数 |
|---|---|---|---|
| ICL-CS | 计算机科学硕士（转专业） | 帝国理工学院 | 6 / 7 |
| UCL-CS | 计算机科学硕士（转专业） | 伦敦大学学院 | 6 / 7 |
| BRIST-CS | 计算机科学硕士（转专业） | 布里斯托大学 | 6 / 7 |
| WARW-AI | 应用人工智能硕士 | 华威大学 | 12 / 14 |
| HKU-MDASC | 数据科学硕士 | 香港大学 | 12 / 14 |
| SHEF-AIE | 工程人工智能硕士 | 谢菲尔德大学 | 12 / 14 |
| HKUST-DDM | 数据驱动建模硕士 | 香港科技大学 | 12 / 14 |
| CUHK-AI | 人工智能硕士 | 香港中文大学 | 12 / 14 |
| NUS-MCOMP-GT | 计算机硕士（转专业通识方向） | 新加坡国立大学 | 13 / 14 |
| UPENN-MASCS | 应用计算机科学硕士（原 MCIT 转轨） | 宾夕法尼亚大学 | 13 / 14 |
| GLA-SD | 软件开发硕士（转专业） | 格拉斯哥大学 | 6 / 7 |
| BHM-CS | 计算机科学硕士（转专业） | 伯明翰大学 | 6 / 7 |

分数分布（按 10 分一档，可申组合）：50–59: 122，60–69: 255，70–79: 202，80–89: 288，90–99: 121，100–109: 408

## 商科硕士匹配（`bmasters.json`）

- 专业 11 × 项目 302；可申组合 3322（X 不适用 0）
- 等级分布：A 1349（占可申 41%）/ B 946 / C 398 / D 629
- 100 分组合 1224 个（占可申 37%）；≥80% 可申专业为 A 的饱和项目 55 个
- 学分门槛(credit_gate) 项目 0 个；CONV 转换型 14 个
  - CONV：WAR-BWAI、WAR-BWC、WAR-BWM、WAR-BWOM、WAR-BWF、WAR-DAI、WAR-IB、WAR-MGMT、MAN-IBM、MAN-IME、IMP-MIM、BRI-MGT、GLA-MGT、SOU-MGT

### 1) 乐观矛盾：A/B 等级但选校提示含负面措辞（待复核 125 组；另有 9 组句级矛盾已复核为误伤，见 CONFLICT_ACK）


> 「同句」= note 同一句中既提及该专业又含负面措辞，**真矛盾候选，优先复核**；「同段/泛述」多为 note 针对其他专业的表述被关键词误伤。

| 项目 | 专业 | 等级 | 分数 | 提示中的措辞 | 指向 |
|---|---|---|---|---|---|
| LSE-ACCAF | UACC | B | 82 | 跨度大 | 同段 |
| IMP-FA | UACC | B | 82 | 跨度大 | 同段 |
| ED-AFM | UACC | B | 82 | 跨度大 | 同段 |
| KCL-AAFM | UACC | A | 100 | 跨度大 | 同段 |
| BRI-AAS | UACC | A | 100 | 跨度大 | 同段 |
| BRI-ECDS | UACC | B | 78 | 不建议 | 泛述 |
| GLA-IAFM | UACC | A | 100 | 跨度大 | 同段 |
| BHM-AF | UACC | B | 82 | 跨度大 | 同段 |
| BHM-EADS | UACC | B | 78 | 跨度大 | 泛述 |
| LEE-AF | UACC | B | 82 | 跨度大 | 同段 |
| NOT-AF | UACC | B | 82 | 跨度大 | 同段 |
| DUR-ACC | UACC | A | 100 | 跨度大 | 同段 |
| DUR-FAF | UACC | B | 82 | 跨度大 | 同段 |
| SOU-ACCAF | UACC | A | 100 | 不建议 | 同段 |
| UCLA-MSBA | UACC | B | 75 | 不建议 | 泛述 |
| BRI-ECDS | UIBL | B | 78 | 不建议 | 泛述 |
| BHM-EADS | UIBL | B | 78 | 跨度大 | 泛述 |
| UCLA-MSBA | UIBL | B | 75 | 不建议 | 泛述 |
| KCL-AAFM | UBAD | B | 70 | 跨度大 | 泛述 |
| BRI-AAS | UBAD | B | 70 | 跨度大 | 泛述 |
| BRI-ECDS | UBAD | B | 78 | 不建议 | 泛述 |
| BHM-EADS | UBAD | B | 78 | 跨度大 | 泛述 |
| UCLA-MSBA | UBAD | B | 75 | 不建议 | 泛述 |
| KCL-AAFM | UMKT | B | 70 | 跨度大 | 泛述 |
| BRI-AAS | UMKT | B | 70 | 跨度大 | 泛述 |
| BRI-ECDS | UMKT | B | 78 | 不建议 | 泛述 |
| BHM-EADS | UMKT | B | 78 | 跨度大 | 泛述 |
| UCLA-MSBA | UMKT | B | 75 | 不建议 | 泛述 |
| KCL-AAFM | UDIM | B | 70 | 跨度大 | 泛述 |
| BRI-AAS | UDIM | B | 70 | 跨度大 | 泛述 |
| BRI-ECDS | UDIM | B | 78 | 不建议 | 泛述 |
| BHM-EADS | UDIM | B | 78 | 跨度大 | 泛述 |
| UCLA-MSBA | UDIM | B | 75 | 不建议 | 泛述 |
| KCL-AAFM | UHRP | B | 70 | 跨度大 | 泛述 |
| BRI-AAS | UHRP | B | 70 | 跨度大 | 泛述 |
| BRI-ECDS | UHRP | B | 78 | 不建议 | 泛述 |
| BHM-EADS | UHRP | B | 78 | 跨度大 | 泛述 |
| UCLA-MSBA | UHRP | B | 75 | 不建议 | 泛述 |
| LSE-FINEC | UECO | B | 78 | 不建议 | 同段 |
| LSE-FINMATH | UECO | B | 82 | 不建议 | 泛述 |
| LSE-ECON | UECO | A | 100 | 不建议 | 同段 |
| IMP-RMFE | UECO | B | 82 | 不建议 | 泛述 |
| IMP-AIEP | UECO | B | 78 | 不建议 | 泛述 |
| UCL-ECON | UECO | A | 100 | 不建议 | 同段 |
| KCL-AAFM | UECO | B | 70 | 跨度大 | 泛述 |
| KCL-FAP | UECO | B | 82 | 不建议 | 泛述 |
| BRI-AAS | UECO | B | 70 | 跨度大 | 泛述 |
| BRI-ECDS | UECO | B | 78 | 不建议 | 泛述 |
| GLA-FINEC | UECO | B | 78 | 不建议 | 同段 |
| GLA-FE | UECO | B | 82 | 不建议 | 泛述 |
| GLA-ECON | UECO | A | 100 | 不建议 | 同段 |
| BHM-EADS | UECO | B | 78 | 跨度大 | 同段 |
| LEE-QFIN | UECO | B | 82 | 不建议 | 泛述 |
| SOU-ACTU | UECO | A | 100 | 不建议 | 泛述 |
| BU-MSMFT | UECO | B | 82 | 不建议 | 泛述 |
| UCLA-MSBA | UECO | B | 75 | 不建议 | 泛述 |
| UCLA-MFE | UECO | B | 82 | 跨度大、不建议 | 泛述 |
| UCB-MFE | UECO | B | 82 | 跨度大、不建议 | 泛述 |
| HKUST-MSCECON | UECF | A | 100 | 不建议 | 同段 |
| LSE-ACCAF | UECF | B | 82 | 跨度大 | 同段 |
| LSE-FINEC | UECF | A | 100 | 不建议 | 同段 |
| LSE-ECON | UECF | A | 100 | 不建议 | 同段 |
| IMP-FA | UECF | B | 82 | 跨度大 | 同段 |
| IMP-AIEP | UECF | B | 78 | 不建议 | 泛述 |
| UCL-ECON | UECF | A | 100 | 不建议 | 同段 |
| ED-AFM | UECF | B | 82 | 跨度大 | 同段 |
| KCL-AAFM | UECF | B | 70 | 跨度大 | 同段 |
| KCL-FAP | UECF | A | 100 | 不建议 | 同段 |
| BRI-AAS | UECF | B | 70 | 跨度大 | 同段 |
| BRI-ECDS | UECF | B | 78 | 不建议 | 同段 |
| GLA-FINEC | UECF | A | 100 | 不建议 | 同段 |
| GLA-ECON | UECF | A | 100 | 不建议 | 同段 |
| BHM-AF | UECF | B | 82 | 跨度大 | 同段 |
| BHM-EADS | UECF | B | 78 | 跨度大 | 同段 |
| LEE-AF | UECF | B | 82 | 跨度大 | 同段 |
| LEE-QFIN | UECF | A | 100 | 不建议 | 同段 |
| NOT-AF | UECF | B | 82 | 跨度大 | 同段 |
| DUR-FAF | UECF | B | 82 | 跨度大 | 同段 |
| SOU-ACTU | UECF | A | 100 | 不建议 | 泛述 |
| BU-MSMFT | UECF | A | 100 | 不建议 | 同句 |
| UCLA-MSBA | UECF | B | 75 | 不建议 | 泛述 |
| UCLA-MFE | UECF | A | 100 | 跨度大、不建议 | 同段 |
| UCB-MFE | UECF | A | 100 | 跨度大、不建议 | 泛述 |
| HKUST-MSCECON | UFDA | B | 75 | 不建议 | 泛述 |
| LSE-ACCAF | UFDA | B | 82 | 跨度大 | 同段 |
| LSE-FINEC | UFDA | A | 100 | 不建议 | 同段 |
| LSE-ECON | UFDA | B | 75 | 不建议 | 泛述 |
| LSE-EME | UFDA | B | 75 | 不建议 | 泛述 |
| IMP-FA | UFDA | B | 82 | 跨度大 | 同段 |
| IMP-AIEP | UFDA | A | 100 | 不建议 | 同段 |
| UCL-ECON | UFDA | B | 75 | 不建议 | 泛述 |
| ED-AFM | UFDA | B | 82 | 跨度大 | 同段 |
| KCL-AAFM | UFDA | B | 70 | 跨度大 | 同段 |
| KCL-FAP | UFDA | A | 100 | 不建议 | 同段 |
| BRI-AAS | UFDA | B | 70 | 跨度大 | 同段 |
| BRI-ECDS | UFDA | A | 100 | 不建议 | 同段 |
| GLA-FINEC | UFDA | A | 100 | 不建议 | 同段 |
| GLA-ECON | UFDA | B | 75 | 不建议 | 同段 |
| BHM-AF | UFDA | B | 82 | 跨度大 | 同段 |
| BHM-EADS | UFDA | A | 100 | 跨度大 | 同段 |
| LEE-AF | UFDA | B | 82 | 跨度大 | 同段 |
| LEE-QFIN | UFDA | A | 100 | 不建议 | 同段 |
| NOT-AF | UFDA | B | 82 | 跨度大 | 同段 |
| DUR-FAF | UFDA | B | 82 | 跨度大 | 同段 |
| SOU-ACTU | UFDA | A | 100 | 不建议 | 同段 |
| BU-MSMFT | UFDA | A | 100 | 不建议 | 同句 |
| UCLA-MSBA | UFDA | A | 100 | 不建议 | 同段 |
| UCLA-MFE | UFDA | A | 100 | 跨度大、不建议 | 同段 |
| UCB-MFE | UFDA | A | 100 | 跨度大、不建议 | 同段 |
| IMP-AIEP | UIMS | B | 82 | 不建议 | 同段 |
| KCL-AAFM | UIMS | B | 70 | 跨度大 | 泛述 |
| BRI-AAS | UIMS | B | 70 | 跨度大 | 泛述 |
| BRI-ECDS | UIMS | A | 100 | 不建议 | 泛述 |
| BHM-EADS | UIMS | A | 100 | 跨度大 | 泛述 |
| UCLA-MSBA | UIMS | A | 100 | 不建议 | 同段 |
| LSE-FINMATH | USCM | B | 82 | 不建议 | 泛述 |
| IMP-RMFE | USCM | B | 82 | 不建议 | 泛述 |
| KCL-FAP | USCM | B | 82 | 不建议 | 泛述 |
| GLA-FE | USCM | B | 82 | 不建议 | 泛述 |
| LEE-QFIN | USCM | B | 82 | 不建议 | 泛述 |
| SOU-ACTU | USCM | B | 85 | 不建议 | 泛述 |
| BU-MSMFT | USCM | B | 82 | 不建议 | 泛述 |
| UCLA-MSBA | USCM | B | 75 | 不建议 | 泛述 |
| UCLA-MFE | USCM | B | 82 | 跨度大、不建议 | 泛述 |
| UCB-MFE | USCM | B | 82 | 跨度大、不建议 | 泛述 |

### 2) 悲观矛盾：C/D 等级但选校提示含强正面措辞（待复核 513 组；另有 1 组句级矛盾已复核为误伤，见 CONFLICT_ACK）

| 项目 | 专业 | 等级 | 分数 | 提示中的措辞 | 指向 |
|---|---|---|---|---|---|
| NUS-MSHCMA | UACC | C | 65 | 最对口 | 泛述 |
| WAR-FINE | UACC | C | 60 | 最对口 | 泛述 |
| WAR-MKTST | UACC | D | 40 | 最对口 | 泛述 |
| MAN-DMKT | UACC | D | 40 | 最对口 | 泛述 |
| MAN-MKT | UACC | D | 40 | 最对口 | 泛述 |
| MAN-HRMER | UACC | C | 65 | 最对口 | 泛述 |
| MAN-BPSY | UACC | C | 65 | 最对口 | 泛述 |
| LSE-FIN | UACC | D | 50 | 最对口 | 泛述 |
| LSE-FINPE | UACC | D | 50 | 最对口 | 泛述 |
| LSE-FINRISK | UACC | D | 50 | 最对口 | 同段 |
| LSE-HRO | UACC | C | 65 | 最对口 | 泛述 |
| IMP-FIN | UACC | D | 50 | 最对口 | 泛述 |
| IMP-IWM | UACC | D | 50 | 最对口 | 同段 |
| IMP-ESB | UACC | C | 60 | 最对口 | 泛述 |
| IMP-MKT | UACC | D | 40 | 最对口 | 泛述 |
| UCL-FIN | UACC | D | 50 | 最对口 | 同段 |
| UCL-FDS | UACC | C | 62 | 最对口 | 泛述 |
| UCL-PA | UACC | C | 65 | 最对口 | 泛述 |
| ED-FI | UACC | D | 50 | 最对口 | 同段 |
| ED-HRM | UACC | C | 65 | 最对口 | 泛述 |
| ED-IHRM | UACC | C | 65 | 最对口 | 泛述 |
| KCL-DM | UACC | D | 42 | 最对口 | 泛述 |
| KCL-HRM | UACC | C | 65 | 最对口 | 泛述 |
| BRI-FI | UACC | D | 50 | 最对口 | 同段 |
| BRI-GBF | UACC | D | 50 | 最对口 | 泛述 |
| BRI-MGT-IHRM | UACC | C | 65 | 最对口 | 泛述 |
| BRI-MKT | UACC | D | 40 | 最对口 | 泛述 |
| BRI-HRM | UACC | C | 65 | 最对口 | 泛述 |
| GLA-IBF | UACC | D | 50 | 最对口 | 同段 |
| GLA-IFIN | UACC | D | 50 | 最对口 | 同段 |
| GLA-ICFB | UACC | D | 50 | 最对口 | 同段 |
| GLA-ISM | UACC | D | 40 | 最对口 | 泛述 |
| GLA-MGT-HRM | UACC | C | 65 | 最对口 | 泛述 |
| GLA-EIBF | UACC | C | 60 | 最对口 | 同段 |
| BHM-FINEC | UACC | C | 60 | 最对口 | 泛述 |
| BHM-FM | UACC | D | 50 | 最对口 | 同段 |
| BHM-HRM | UACC | C | 65 | 最对口 | 泛述 |
| BHM-MKT | UACC | D | 40 | 最对口 | 泛述 |
| LEE-BF | UACC | D | 50 | 最对口 | 同段 |
| LEE-FI | UACC | D | 50 | 最对口 | 同段 |
| LEE-DHRM | UACC | C | 65 | 最对口 | 泛述 |
| LEE-MMA | UACC | D | 40 | 最对口 | 泛述 |
| LEE-CAMS | UACC | D | 42 | 最对口 | 泛述 |
| LEE-IMM | UACC | D | 40 | 最对口 | 泛述 |
| LEE-HRM | UACC | C | 65 | 最对口 | 泛述 |
| NOT-BF | UACC | D | 50 | 最对口 | 同段 |
| NOT-FI | UACC | D | 50 | 最对口 | 同段 |
| NOT-DM | UACC | D | 42 | 最对口 | 泛述 |
| NOT-MKT | UACC | D | 40 | 最对口 | 泛述 |
| NOT-HRMO | UACC | C | 65 | 最对口 | 泛述 |
| DUR-FIN | UACC | D | 50 | 最对口 | 同段 |
| DUR-FFI | UACC | D | 50 | 最对口 | 同段 |
| DUR-FCIF | UACC | D | 50 | 最对口 | 同段 |
| DUR-MKT | UACC | D | 40 | 最对口 | 泛述 |
| SOU-BF | UACC | D | 50 | 最对口 | 同段 |
| SOU-DM | UACC | D | 40 | 最对口 | 泛述 |
| SOU-FIN | UACC | D | 50 | 最对口 | 同段 |
| SOU-FINV | UACC | D | 50 | 最对口 | 同段 |
| SOU-MKA | UACC | D | 42 | 最对口 | 泛述 |
| SOU-MKM | UACC | D | 40 | 最对口 | 泛述 |
| SOU-HRM | UACC | C | 65 | 最对口 | 泛述 |
| JHU-MFIN | UACC | D | 50 | 最对口 | 同段 |
| BU-MSF | UACC | D | 50 | 最对口 | 同段 |
| USC-MSF | UACC | D | 50 | 最对口 | 同段 |
| UT-MSF | UACC | D | 50 | 最对口 | 同段 |
| HKU-MSAF | UIBL | D | 48 | 最对口 | 同段 |
| NUS-MSCACC | UIBL | D | 50 | 最对口 | 泛述 |
| NTU-MSCACC | UIBL | D | 30 | 最对口 | 泛述 |
| WAR-AFM | UIBL | D | 48 | 最对口 | 泛述 |
| WAR-FINE | UIBL | C | 60 | 最对口 | 泛述 |
| LSE-ACCAF | UIBL | D | 48 | 最对口 | 泛述 |
| LSE-ACCAN | UIBL | D | 50 | 最对口 | 泛述 |
| LSE-FIN | UIBL | D | 50 | 最对口 | 泛述 |
| LSE-FINPE | UIBL | D | 50 | 最对口 | 泛述 |
| LSE-FINRISK | UIBL | D | 50 | 最对口 | 泛述 |
| IMP-FIN | UIBL | D | 50 | 最对口 | 泛述 |
| IMP-FA | UIBL | D | 48 | 最对口 | 泛述 |
| IMP-IWM | UIBL | D | 50 | 最对口 | 泛述 |
| IMP-ESB | UIBL | C | 60 | 最对口 | 泛述 |
| UCL-FIN | UIBL | D | 50 | 最对口 | 泛述 |
| UCL-FDS | UIBL | C | 62 | 最对口 | 泛述 |
| ED-AFM | UIBL | D | 48 | 最对口 | 泛述 |
| ED-FI | UIBL | D | 50 | 最对口 | 泛述 |
| KCL-AAFM | UIBL | D | 40 | 最对口 | 泛述 |
| BRI-AAS | UIBL | D | 40 | 最对口 | 泛述 |
| BRI-AF | UIBL | D | 48 | 最对口 | 泛述 |
| BRI-FI | UIBL | D | 50 | 最对口 | 泛述 |
| BRI-GBF | UIBL | D | 50 | 最对口 | 泛述 |
| GLA-IAFM | UIBL | D | 30 | 最对口 | 泛述 |
| GLA-IFA | UIBL | D | 50 | 最对口 | 泛述 |
| GLA-IBF | UIBL | D | 50 | 最对口 | 泛述 |
| GLA-IFIN | UIBL | D | 50 | 最对口 | 泛述 |
| GLA-ICFB | UIBL | D | 50 | 最对口 | 泛述 |
| GLA-EIBF | UIBL | C | 60 | 最对口 | 泛述 |
| BHM-AF | UIBL | D | 48 | 最对口 | 泛述 |
| BHM-FINEC | UIBL | C | 60 | 最对口 | 泛述 |
| BHM-FM | UIBL | D | 50 | 最对口 | 泛述 |
| LEE-AF | UIBL | D | 48 | 最对口 | 泛述 |
| LEE-BF | UIBL | D | 50 | 最对口 | 泛述 |
| LEE-FI | UIBL | D | 50 | 最对口 | 泛述 |
| NOT-AF | UIBL | D | 48 | 最对口 | 泛述 |
| NOT-BF | UIBL | D | 50 | 最对口 | 泛述 |
| NOT-FI | UIBL | D | 50 | 最对口 | 泛述 |
| DUR-ACC | UIBL | D | 30 | 最对口 | 泛述 |
| DUR-FIN | UIBL | D | 50 | 最对口 | 泛述 |
| DUR-FAF | UIBL | D | 48 | 最对口 | 泛述 |
| DUR-FFI | UIBL | D | 50 | 最对口 | 泛述 |
| DUR-FCIF | UIBL | D | 50 | 最对口 | 泛述 |
| SOU-ACCAF | UIBL | D | 30 | 最对口 | 泛述 |
| SOU-ACCM | UIBL | D | 48 | 最对口 | 泛述 |
| SOU-BF | UIBL | D | 50 | 最对口 | 泛述 |
| SOU-FIN | UIBL | D | 50 | 最对口 | 泛述 |
| SOU-FINV | UIBL | D | 50 | 最对口 | 泛述 |
| JHU-MFIN | UIBL | D | 50 | 最对口 | 泛述 |
| BU-MSF | UIBL | D | 50 | 最对口 | 泛述 |
| USC-MSF | UIBL | D | 50 | 最对口 | 泛述 |
| UT-MSF | UIBL | D | 50 | 最对口 | 泛述 |
| HKU-MSAF | UBAD | C | 65 | 最对口 | 泛述 |
| NTU-MSCACC | UBAD | C | 65 | 最对口 | 泛述 |
| WAR-AFM | UBAD | C | 65 | 最对口 | 泛述 |
| WAR-FINE | UBAD | C | 60 | 最对口 | 泛述 |
| LSE-ACCAF | UBAD | C | 65 | 最对口 | 泛述 |
| LSE-FIN | UBAD | D | 50 | 最对口 | 泛述 |
| LSE-FINPE | UBAD | D | 50 | 最对口 | 泛述 |
| LSE-FINRISK | UBAD | D | 50 | 最对口 | 泛述 |
| IMP-FIN | UBAD | D | 50 | 最对口 | 泛述 |
| IMP-FA | UBAD | C | 65 | 最对口 | 泛述 |
| IMP-IWM | UBAD | D | 50 | 最对口 | 泛述 |
| IMP-ESB | UBAD | C | 60 | 最对口 | 泛述 |
| UCL-FIN | UBAD | D | 50 | 最对口 | 泛述 |
| UCL-FDS | UBAD | C | 62 | 最对口 | 泛述 |
| ED-AFM | UBAD | C | 65 | 最对口 | 泛述 |
| ED-FI | UBAD | D | 50 | 最对口 | 泛述 |
| BRI-AF | UBAD | C | 65 | 最对口 | 泛述 |
| BRI-FI | UBAD | D | 50 | 最对口 | 泛述 |
| BRI-GBF | UBAD | D | 50 | 最对口 | 泛述 |
| GLA-IAFM | UBAD | C | 65 | 最对口 | 泛述 |
| GLA-IBF | UBAD | D | 50 | 最对口 | 泛述 |
| GLA-IFIN | UBAD | D | 50 | 最对口 | 同段 |
| GLA-ICFB | UBAD | D | 50 | 最对口 | 泛述 |
| GLA-EIBF | UBAD | C | 60 | 最对口 | 泛述 |
| BHM-AF | UBAD | C | 65 | 最对口 | 泛述 |
| BHM-FINEC | UBAD | C | 60 | 最对口 | 泛述 |
| BHM-FM | UBAD | D | 50 | 最对口 | 泛述 |
| LEE-AF | UBAD | C | 65 | 最对口 | 泛述 |
| LEE-BF | UBAD | D | 50 | 最对口 | 泛述 |
| LEE-FI | UBAD | D | 50 | 最对口 | 泛述 |
| NOT-AF | UBAD | C | 65 | 最对口 | 泛述 |
| NOT-BF | UBAD | D | 50 | 最对口 | 泛述 |
| NOT-FI | UBAD | D | 50 | 最对口 | 泛述 |
| DUR-ACC | UBAD | C | 65 | 最对口 | 泛述 |
| DUR-FIN | UBAD | D | 50 | 最对口 | 泛述 |
| DUR-FAF | UBAD | C | 65 | 最对口 | 泛述 |
| DUR-FFI | UBAD | D | 50 | 最对口 | 泛述 |
| DUR-FCIF | UBAD | D | 50 | 最对口 | 泛述 |
| SOU-ACCAF | UBAD | C | 65 | 最对口 | 泛述 |
| SOU-ACCM | UBAD | C | 65 | 最对口 | 同段 |
| SOU-BF | UBAD | D | 50 | 最对口 | 泛述 |
| SOU-FIN | UBAD | D | 50 | 最对口 | 泛述 |
| SOU-FINV | UBAD | D | 50 | 最对口 | 泛述 |
| JHU-MFIN | UBAD | D | 50 | 最对口 | 泛述 |
| BU-MSF | UBAD | D | 50 | 最对口 | 泛述 |
| USC-MSF | UBAD | D | 50 | 最对口 | 泛述 |
| UT-MSF | UBAD | D | 50 | 最对口 | 泛述 |
| HKU-MSAF | UMKT | C | 65 | 最对口 | 泛述 |
| NTU-MSCACC | UMKT | C | 65 | 最对口 | 泛述 |
| WAR-AFM | UMKT | C | 65 | 最对口 | 泛述 |
| WAR-FINE | UMKT | C | 60 | 最对口 | 泛述 |
| LSE-ACCAF | UMKT | C | 65 | 最对口 | 泛述 |
| LSE-FIN | UMKT | D | 50 | 最对口 | 泛述 |
| LSE-FINPE | UMKT | D | 50 | 最对口 | 泛述 |
| LSE-FINRISK | UMKT | D | 50 | 最对口 | 泛述 |
| IMP-FIN | UMKT | D | 50 | 最对口 | 泛述 |
| IMP-FA | UMKT | C | 65 | 最对口 | 泛述 |
| IMP-IWM | UMKT | D | 50 | 最对口 | 泛述 |
| IMP-ESB | UMKT | C | 60 | 最对口 | 泛述 |
| UCL-FIN | UMKT | D | 50 | 最对口 | 泛述 |
| UCL-FDS | UMKT | C | 62 | 最对口 | 泛述 |
| ED-AFM | UMKT | C | 65 | 最对口 | 泛述 |
| ED-FI | UMKT | D | 50 | 最对口 | 泛述 |
| BRI-AF | UMKT | C | 65 | 最对口 | 泛述 |
| BRI-FI | UMKT | D | 50 | 最对口 | 泛述 |
| BRI-GBF | UMKT | D | 50 | 最对口 | 泛述 |
| GLA-IAFM | UMKT | C | 65 | 最对口 | 泛述 |
| GLA-IBF | UMKT | D | 50 | 最对口 | 泛述 |
| GLA-IFIN | UMKT | D | 50 | 最对口 | 泛述 |
| GLA-ICFB | UMKT | D | 50 | 最对口 | 泛述 |
| GLA-EIBF | UMKT | C | 60 | 最对口 | 泛述 |
| BHM-AF | UMKT | C | 65 | 最对口 | 泛述 |
| BHM-FINEC | UMKT | C | 60 | 最对口 | 泛述 |
| BHM-FM | UMKT | D | 50 | 最对口 | 泛述 |
| LEE-AF | UMKT | C | 65 | 最对口 | 泛述 |
| LEE-BF | UMKT | D | 50 | 最对口 | 泛述 |
| LEE-FI | UMKT | D | 50 | 最对口 | 泛述 |
| NOT-AF | UMKT | C | 65 | 最对口 | 泛述 |
| NOT-BF | UMKT | D | 50 | 最对口 | 泛述 |
| NOT-FI | UMKT | D | 50 | 最对口 | 泛述 |
| DUR-ACC | UMKT | C | 65 | 最对口 | 泛述 |
| DUR-FIN | UMKT | D | 50 | 最对口 | 泛述 |
| DUR-FAF | UMKT | C | 65 | 最对口 | 泛述 |

### 3) 画像等级 vs 必修关联学分漂移（待复核 0 条；已人工复核并保留 3 条见 DRIFT_ACK）


（无待复核漂移。）

<details><summary>已人工复核保留（3 条，见脚本 DRIFT_ACK）</summary>

| 专业 | 能力类 | 复核结论 |
|---|---|---|
| UACC | K | ECO104 为商科共享基础课，不构成营销能力，K=0 保留 |
| UMKT | E | E=1 来自 ECO312 选修，保留 |
| USCM | K | K=1 来自 IFB219 数字营销选修，保留 |

</details>

### 4) 饱和项目（≥80% 可申专业判 A，55 个）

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
| BU-MIM | 管理学硕士 | 波士顿大学（Questrom 商学院） | 11 / 11 |
| GT-MIM | 管理学硕士 | 乔治城大学（McDonough 商学院） | 11 / 11 |
| GT-GRA | 全球不动产与基础设施硕士 | 乔治城大学（McDonough 商学院） | 10 / 11 |
| DUKE-MMS | 管理学硕士 | 杜克大学（Fuqua 商学院） | 11 / 11 |
| NU-MIM | 管理学硕士 | 西北大学（Kellogg 商学院） | 11 / 11 |

分数分布（按 10 分一档，可申组合）：50–59: 492，60–69: 377，70–79: 324，80–89: 643，90–99: 125，100–109: 1224

## 理科硕士匹配（`smasters.json`）

- 专业 14 × 项目 134；可申组合 489（X 不适用 1387）
- 等级分布：A 259（占可申 53%）/ B 134 / C 60 / D 36
- 100 分组合 257 个（占可申 53%）；≥80% 可申专业为 A 的饱和项目 13 个
- 学分门槛(credit_gate) 项目 0 个；CONV 转换型 0 个

### 1) 乐观矛盾：A/B 等级但选校提示含负面措辞（待复核 2 组；另有 1 组句级矛盾已复核为误伤，见 CONFLICT_ACK）


> 「同句」= note 同一句中既提及该专业又含负面措辞，**真矛盾候选，优先复核**；「同段/泛述」多为 note 针对其他专业的表述被关键词误伤。

| 项目 | 专业 | 等级 | 分数 | 提示中的措辞 | 指向 |
|---|---|---|---|---|---|
| SHF-MATH | UAMA | A | 100 | 不适合 | 同段 |
| WAR-MATH | UAMA | A | 100 | 不适合 | 同段 |

### 2) 悲观矛盾：C/D 等级但选校提示含强正面措辞（待复核 5 组；另有 0 组句级矛盾已复核为误伤，见 CONFLICT_ACK）

| 项目 | 专业 | 等级 | 分数 | 提示中的措辞 | 指向 |
|---|---|---|---|---|---|
| MAN-ENVMM | UMTS | C | 62 | 完全对口 | 同段 |
| IMP-BIOINF | UBIP | C | 60 | 最对口 | 泛述 |
| SHF-ESD | UCHM | C | 65 | 完全对口 | 泛述 |
| MAN-MBDD | UAMA | D | 50 | 最对口 | 同段 |
| MAN-MBDD | UFMA | D | 50 | 最对口 | 同段 |

### 3) 画像等级 vs 必修关联学分漂移（待复核 0 条；已人工复核并保留 12 条见 DRIFT_ACK）


（无待复核漂移。）

<details><summary>已人工复核保留（12 条，见脚本 DRIFT_ACK）</summary>

| 专业 | 能力类 | 复核结论 |
|---|---|---|
| UMTS | E | E=1 来自环境化学类选修，保留 |
| UENV | D | D=1 来自编程/计算类选修，保留 |
| UBIP | D | D=1 来自自动化类课程，保留 |
| UCHM | B | B=1 来自生物化学选修，保留 |
| UCHM | P | P=1 来自物理化学支撑（物理为工具级），保留 |
| UCHM | M | M=1 主要来自 Stage 1 数学课（Stage 1 不在 programmes.json stages 内，evidence 有系统性盲区） |
| UCHM | D | D=1 来自计算化学选修，保留 |
| UCHM | E | E=1 来自环境化学选修，保留 |
| UPSY | M | M=1 来自心理统计等方法课（数学为工具级），保留 |
| UPSY | D | D=1 来自行为数据分析，保留 |
| UBIF | P | BIO110 Physics for Life Sciences 为服务课，物理为工具级，P=0 保留 |
| UBIO | M | M=1 主要来自 Stage 1 数学课（evidence 盲区同上），保留 |

</details>

### 4) 饱和项目（≥80% 可申专业判 A，13 个）

| 项目 | 中文名 | 大学 | A 数 / 可申数 |
|---|---|---|---|
| SHF-MBB | 分子生物学与生物技术 | 谢菲尔德大学 | 5 / 5 |
| SHF-HMG | 人类与分子遗传学 | 谢菲尔德大学 | 4 / 4 |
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

分数分布（按 10 分一档，可申组合）：50–59: 31，60–69: 55，70–79: 17，80–89: 122，90–99: 2，100–109: 257
