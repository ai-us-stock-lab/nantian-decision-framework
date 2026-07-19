# Nantian Decision Framework

一个面向 Codex 的中文决策与公司研究 skill。它把需求判断、商业分析、投资研究、内部商业计划、研究证据管理、财务预测和固定结构 PDF 交付组织成可重复执行的流程。

## 主要能力

- 从真实对象、需求、替代方案和期望结果开始分析。
- 每轮最多提出四个关键问题，允许在信息缺失时继续工作。
- 支持投资、公司、产品、商业、内容和个人决策。
- 为上市公司生成十年预测、多方法估值、市场隐含预期和情景分析。
- 为高增长公司建立近期、过渡期、收敛期和永续期四段增长模型。
- 强制保存来源目录、证据表、数据缺口、假设、模型和验证结果。
- 生成可编辑报告、固定结构 PDF 和七类研究交付物。
- 通过内容、视觉、增长模型和交付检查降低重复错误。

## 仓库结构

```text
nantian-decision-framework/
├── README.md
├── resources.json
└── nantian-decision-framework/
    ├── SKILL.md
    ├── agents/
    ├── assets/
    ├── references/
    └── scripts/
```

内层 `nantian-decision-framework` 目录是可以安装到 Codex 的完整 skill。

## 安装

### Windows PowerShell

```powershell
git clone https://github.com/ai-us-stock-lab/nantian-decision-framework.git
New-Item -ItemType Directory -Force "$HOME\.codex\skills\nantian-decision-framework" | Out-Null
Copy-Item -Recurse -Force ".\nantian-decision-framework\nantian-decision-framework\*" "$HOME\.codex\skills\nantian-decision-framework"
```

### macOS 或 Linux

```bash
git clone https://github.com/ai-us-stock-lab/nantian-decision-framework.git
mkdir -p ~/.codex/skills/nantian-decision-framework
cp -R ./nantian-decision-framework/nantian-decision-framework/. ~/.codex/skills/nantian-decision-framework/
```

重新启动 Codex 后，可在相关问题中直接提到“南添 skill”，也可以显式使用：

```text
$nantian-decision-framework
```

示例：

```text
用南添 skill 研究一下 Robinhood。
用南添 skill 判断这个商业计划是否成立。
用南添 skill 帮我分析要不要做一个抖音账号，先追问，不急着下结论。
```

## 校验

主要检查程序均只使用 Python 标准库。建议使用 Python 3.10 或更高版本。

```powershell
python -X utf8 nantian-decision-framework/scripts/report_quality_gate.py <report.md>
python -X utf8 nantian-decision-framework/scripts/report_visual_gate.py <report_visual_manifest.json>
python -X utf8 nantian-decision-framework/scripts/forecast_growth_gate.py <forecast_growth_stages.csv>
python -X utf8 nantian-decision-framework/scripts/report_delivery_gate.py <report_delivery_manifest.json>
```

## 来源与边界

该 skill 是基于南添相关公开播客、配套讲义和实际案例形成的独立整理与方法化提炼。配套播客入口：[面基 E112](https://podcasts.apple.com/us/podcast/%E9%9D%A2%E5%9F%BA/id1686741064?l=zh-Hans-CN&i=1000713384965)。

仓库不包含原始音频、原始 PDF 或完整逐字稿。播客和讲义的原始内容权利归原作者及相关权利人所有。仓库与南添、面基及其制作方没有官方关联。使用者应当复核重要事实、数字和投资结论。

本仓库暂未附开源许可证。公开可见不代表授予商业使用、再出版或衍生分发权。
