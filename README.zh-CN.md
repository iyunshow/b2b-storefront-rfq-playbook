# 外贸独立站买方回查标准与 B2B 询盘交接规范（`v1.0.0`）

[![Storefront & RFQ CLI CI](https://github.com/iyunshow/b2b-storefront-rfq-playbook/actions/workflows/ci.yml/badge.svg)](https://github.com/iyunshow/b2b-storefront-rfq-playbook/actions/workflows/ci.yml)
[![Release](https://img.shields.io/badge/版本-v1.0.0-0A55D6?style=flat-square)](https://github.com/iyunshow/b2b-storefront-rfq-playbook/releases)
[![License: MIT](https://img.shields.io/badge/开源协议-MIT-071525?style=flat-square)](./LICENSE)
[![Languages](https://img.shields.io/badge/语种-EN%20%7C%20简体中文%20%7C%20DE%20%7C%20ES-08AEDD?style=flat-square)](https://iyunshow.github.io/zh/)

> [English](./README.md) · **简体中文** · [Deutsch](./README.de.md) · [Español](./README.es.md)

由 **云秀互动科技（武汉）有限公司（YunShow Interactive）** 维护的开放、中立 **工业外贸独立站转化自检细则（6 维 100 分制）、制造业 14 项 RFQ 询盘交接规范、6 大工业赛道首轮追问题库、四语原生公式 Excel 工作簿及零依赖离线校验命令行工具**。

云秀团队逐站走查 10 家跨 6 个工业品类出口工厂的英文独立站实测显示：实测均分仅 **56 / 100**（买方回查达标参考线为 **75 分**）。本仓库将可复用的检查项、行业题库与离线评分工具全面开放，帮助制造企业与外贸团队在扩量获客前先堵住买方回查流失断点。

---

## 快速上手 — 本地离线评估独立站与询盘齐套度

仅需 **Python 3.9+**（纯标准库，零外部依赖，数据全程留在本机不上传）：

```bash
# 1. 按 6 维 100 分制评估独立站 12 项自查记录并定位最弱短板
python3 tools/storefront_scorer.py --input examples/sample_storefront_audit.json --lang zh --format markdown

# 2. 按 14 项制造业询盘规范检查来信要素并输出一页式交接摘要
python3 tools/rfq_checker.py --input examples/sample_rfq.json --lang zh --format markdown
python3 tools/rfq_checker.py --input examples/sample_rfq.json --lang en --format json

# 3. 执行完整自动化单元测试
python3 -m unittest discover -s tests -v
```

---

## 核心规范与工具目录

| 模块 | 内容与实操价值 | 语种 |
|---|---|---|
| [`guides/01-storefront-12-point-audit-rubric/`](./guides/01-storefront-12-point-audit-rubric/README.zh-CN.md) | 完整 **12 项 6 维 100 分独立站专业度评分细则**（信任主体 18 · 产品参数 20 · 询盘摩擦 16 · 移动性能 14 · 合规边界 16 · 搜索与 AI 可发现性 16）与 56/100 实测对照 | 英 · 中 · 德 · 西 |
| [`guides/02-rfq-handover-standard/`](./guides/02-rfq-handover-standard/README.zh-CN.md) | **制造业 14 项必问询盘字段规范**，清晰拆分「客户已说明」「待补技术缺口」与「须人工书面确认的商业边界」 | 英 · 中 · 德 · 西 |
| [`guides/03-vertical-qualification-questions/`](./guides/03-vertical-qualification-questions/README.zh-CN.md) | **6 大工业赛道首轮询盘追问题库**：CNC 精密机加、储能 BESS、五金阀门、医疗器械/IVD、工业包装印刷、汽车零部件 | 英 · 中 · 德 · 西 |
| [`templates/`](./templates/) | 四语 3 表联动公式工作簿（`b2b-rfq-handover-workbook-{en,zh-CN,de,es}.xlsx`），自动汇总齐套率并附 8 大返工避坑对照 | 英 · 中 · 德 · 西 |
| [`tools/storefront_scorer.py`](./tools/storefront_scorer.py) | 零依赖离线 100 分评分脚本，自动标出低于参考线的薄弱维度与整改优先级 | Python 3 CLI |
| [`tools/rfq_checker.py`](./tools/rfq_checker.py) | 零依赖离线询盘完整性校验脚本，一键生成四语标准化一页式交接单 | Python 3 CLI |

---

## 配套在线工具与开源矩阵

- **在线独立站 12 项交互评分器（中文版）**：[iyunshow.github.io/zh/](https://iyunshow.github.io/zh/)
- **云秀出海英文独立站 6 维免费自测**：[overseas.iyunshow.com/tools-website-audit.html](https://overseas.iyunshow.com/tools-website-audit.html)
- **制造业询盘交接完整性检测（中/英）**：[iyunshow.com/tools/rfq-handover/](https://iyunshow.com/tools/rfq-handover/)
- **2026 Q4 全球工业直采公开基准（`N = 753`）**：[`iyunshow/yunshow-export-toolkit`](https://github.com/iyunshow/yunshow-export-toolkit)
- **中国工业直采与 2027 欧盟合规手册**：[`iyunshow/china-sourcing-playbooks`](https://github.com/iyunshow/china-sourcing-playbooks)

---

## 开源许可与范围

本仓库遵循 [MIT License](./LICENSE)（引用见 [`CITATION.cff`](./CITATION.cff)）。所有离线命令行工具均基于公开透明的通用商业清单实现，不含任何企业生产代码、外部接口调用或真实客户信息。

Powered by YunShow Interactive · 需要官网 7×24 自动收集询盘要素并交接？了解小蝶 Dia：https://iyunshow.com/dia/manufacturing/
