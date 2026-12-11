# one-for-all

**vibe coder 发布生产级 Web 或移动应用，只需要这一个 skill。**

从混乱的 prompt 到已部署的代码，任何国家、任何语言，没有 AI slop，并通过 200 个角色的测试。

*向你学习，自我改进。把所有专家带到每个任务里，只唤醒需要的那几位。*

[完整文档 (English)](../../README.md)

one-for-all (OFA) 是一个 skill，把项目从粗略的想法一路带到上线的产品。它会改写你的提示词、做调研、用图表做规划、做出没有 AI 味的设计、写出精简可复用的代码、用 200 个模拟用户攻击自己的成果、修复出问题的地方，并交付文档。只用 Markdown 和 Python 标准库：无需安装，没有遥测。

## 安装 (一行命令)

```text
install this skill https://github.com/mayureshkhamkar16-arch/one-for-all
```

在 Claude 中保存一次（Settings, Capabilities, Skills），即可在每个聊天以及同一账号的 Claude Code 中使用。安装程序会把 `one-for-all.zip` 放到 Downloads 文件夹。任何命令都这样运行：`/one-for-all go <task>`。 同一个文件也适用于 ChatGPT 和 Gemini：在 Skills 页面上传一次（Create, Upload）。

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

最后两行还会把技能装进已安装的 Codex、Gemini CLI、Cursor、GitHub Copilot 和 OpenCode。Claude 网页版或桌面版、ChatGPT 或任何可上传文件的聊天 AI：下载 [`one-for-all-claude-ai.zip`](https://github.com/mayureshkhamkar16-arch/one-for-all/releases/latest/download/one-for-all-claude-ai.zip) 并上传 (Claude 中：设置、功能、技能)，或作为附件发送并说："解压它，阅读 one-for-all/SKILL.md 并照做。"

然后输入 `/ofa-go <你的想法>`。不需要会写代码：写得乱也行，用中文也行，粘贴语音转写也行。

每次会话开始时，输出风格 (ADHD + ponytail + caveman) 会自动开启，安装程序也会自动装好配套 skill：ponytail、caveman 和 i-have-adhd。不需要的话：`OFA_NO_COMPANIONS=1`。

## 里面有什么

| 内容 | 数量 |
|---|---:|
| 专家智能体 | 83 |
| 斜杠命令 | 77 |
| 参考资料包 (只在需要时加载) | 89 |
| 专家评审团 | 9 |
| 发布关卡 | 14 |
| 测试角色 | 200 |
| 提供法律指引的司法辖区 | 37+ |
| 依赖 | 0 |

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
- 速度引擎：在真实运行中找到慢函数并重写得更快，只有当所有录制用例和新输入的答案完全相同且实测更快时才通过；每次编辑后由钩子退回 N+1 调用和阻塞 I/O (`/ofa-speed`)
- UI 与代码的 AI 糟粕关卡，带复制粘贴检测，强制代码复用 (`/ofa-slop`)
- 可用 Obsidian 打开的项目大脑：代码依赖图和你的偏好 (`/ofa-brain`)
- Token 节省：只压缩模型读取的内容，交付物质量不降 (`/ofa-squeeze`)
- 黑客松模式：按 48 小时分配时间的流水线，演示优先 (`/ofa-hack`)
- 与竞品的关键词差距分析 (`/ofa-seo-gap`)
- 基于已核实来源的自我更新 (`/ofa-update`)
- 整条流水线或只做一部分：OFA 只加载任务需要的文件 (`/ofa-go` 或单个命令)
- 出错时，它会给你一个带选项的问题，推荐的选项排第一
- 每次会话开始自动开启输出风格；配套 skill 自动安装

## 安全

安全测试只针对你自己的应用或已获授权的目标。代码、日志和网址中不放任何密钥。法律输出是指导意见，不是律师意见。

许可证：MIT
