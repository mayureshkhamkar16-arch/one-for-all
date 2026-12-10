# one-for-all

**输入想法，得到经过测试、可直接部署的产品。任何语言、任何技术栈、任何国家。**

[完整文档 (English)](../../README.md)

one-for-all (OFA) 是一个 skill，把项目从粗略的想法一路带到上线的产品。它会改写你的提示词、做调研、用图表做规划、做出没有 AI 味的设计、写出精简可复用的代码、用 200 个模拟用户攻击自己的成果、修复出问题的地方，并交付文档。只用 Markdown 和 Python 标准库：无需安装，没有遥测。

## 安装 (一行命令)

```
/plugin marketplace add mayureshkhamkar16-arch/one-for-all
/plugin install one-for-all@one-for-all
```

```bash
curl -sSL https://raw.githubusercontent.com/mayureshkhamkar16-arch/one-for-all/main/quick-install.sh | bash
```

```powershell
iwr -useb https://raw.githubusercontent.com/mayureshkhamkar16-arch/one-for-all/main/install.ps1 | iex
```

然后输入 `/ofa-go <你的想法>`。不需要会写代码：写得乱也行，用中文也行，粘贴语音转写也行。

## 流水线

1. 接收：任何语言，语音或视频先转成文字
2. 提炼：把零散的提示词整理成精确的需求简报，由你确认
3. 调研：竞品、趋势、关键词差距、法律预检
4. 规划：架构、UML、文件分工，由评审角色挑错
5. 设计：一个方向、真实的字体搭配，对照 AI 痕迹清单检查
6. 构建：支付、认证和数据先写测试；每次写入后运行 slop-guard
7. 验证：14 道发布关卡加 200 人格测试群，自动修复
8. 交付：部署、环境变量、运维手册、法律建议
9. 学习：决策和错误存入项目大脑

## 3.0 新功能

- 200 人格测试群：普通客户、无障碍用户、移动端、漏洞赏金猎人、渗透测试、压测和混沌测试；报告并自动修复 (`/ofa-swarm`)
- UI 与代码的 AI 糟粕关卡，带复制粘贴检测，强制代码复用 (`/ofa-slop`)
- 可用 Obsidian 打开的项目大脑：代码依赖图和你的偏好 (`/ofa-brain`)
- Token 节省：只压缩模型读取的内容，交付物质量不降 (`/ofa-squeeze`)
- 黑客松模式：按 48 小时分配时间的流水线，演示优先 (`/ofa-hack`)
- 与竞品的关键词差距分析 (`/ofa-seo-gap`)
- 基于已核实来源的自我更新 (`/ofa-update`)

## 安全

安全测试只针对你自己的应用或已获授权的目标。代码、日志和网址中不放任何密钥。法律输出是指导意见，不是律师意见。

许可证：MIT
