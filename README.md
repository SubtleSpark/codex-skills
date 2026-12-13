# Codex Skills

一个个人维护的 Codex 插件市场，收录日常工作中可复用的 Skill。

## Skills

按任务选 Skill，安装对应的 Plugin。点击 Skill 名称可查看使用说明和依赖。

### 思维与方法

| Skill | 能力 | 触发方式 | 所属 Plugin |
| --- | --- | --- | --- |
| [`$first-principles`](plugins/first-principles/skills/first-principles/SKILL.md) | 从第一性原理出发，寻找满足真实需求的最简单方案 | 仅手动 | `first-principles` |
| [`$portability-check`](plugins/portability-check/skills/portability-check/SKILL.md) | **位置与环境独立性检查**，找出换目录、换机器后可能失效的假设 | 可自动 | `portability-check` |

### 代码分析

| Skill | 能力 | 触发方式 | 所属 Plugin |
| --- | --- | --- | --- |
| [`$callgraph-analyzer`](plugins/go-call-graph-analyzer/skills/callgraph-analyzer/SKILL.md) | 追踪 Go 函数的上下游调用，生成调用图 | 仅手动 | `go-call-graph-analyzer` |
| [`$java-callgraph-analyzer`](plugins/java-call-graph-analyzer/skills/java-callgraph-analyzer/SKILL.md) | 追踪 Java 方法的上下游调用，生成调用图 | 仅手动 | `java-call-graph-analyzer` |
| [`$visual-ddd-skill`](plugins/visual-ddd-skill/skills/visual-ddd-skill/SKILL.md) | 分析 Java 类依赖，按 DDD 分层展示包之间的关系 | 仅手动 | `visual-ddd-skill` |

### 知识管理

| Skill | 能力 | 触发方式 | 所属 Plugin |
| --- | --- | --- | --- |
| [`$knowledge-pr`](plugins/knowledge-pr/skills/knowledge-pr/SKILL.md) | 从本次任务中提炼可复用的知识，向当前知识库提交 PR | 仅手动 | `knowledge-pr` |
| [`$video-to-ppt`](plugins/video-to-ppt/skills/video-to-ppt/SKILL.md) | 从视频中提取课件画面并去重，导出图片型 PDF 或 PPTX | 可自动 | `video-to-ppt` |

### 会话管理

| Skill | 能力 | 触发方式 | 所属 Plugin |
| --- | --- | --- | --- |
| [`$session-archive-checker`](plugins/session-archive-checker/skills/session-archive-checker/SKILL.md) | 只读检查任务、成果和遗留事项，判断会话能否归档 | 可自动 | `session-archive-checker` |
| [`$try-archive`](plugins/session-archive-checker/skills/try-archive/SKILL.md) | 回收可安全清理的临时资源，确认待决事项，复查通过后归档 | 仅手动 | `session-archive-checker` |

## 安装

首次使用时添加市场，再安装所需的 Plugin。以会话管理为例，一次安装即可使用上面的两个 Skill。

```bash
codex plugin marketplace add SubtleSpark/codex-skills
codex plugin add session-archive-checker@codex-skills
```

也可以在 Codex 的 Plugins 页面选择 **Codex Skills** 市场，按表中的 Plugin 名称安装。

## 使用

在新会话中输入 `$` 选择 Skill。标为「可自动」的 Skill 也能由 Codex 根据请求选用。

```text
$session-archive-checker 这个会话还有哪些事没处理完？
$try-archive 帮我收尾，检查通过后归档。
```

## 更新

```bash
codex plugin marketplace upgrade codex-skills
codex plugin list --marketplace codex-skills
```

## 仓库维护

Plugin 是独立安装和版本管理的单元。一起交付的 Skill 放在同一个 Plugin 下，按需创建目录。

| 位置 | 用途 |
| --- | --- |
| `.agents/plugins/marketplace.json` | [注册 Plugin 和安装来源](.agents/plugins/marketplace.json) |
| `plugins/<plugin>/` | `.codex-plugin/plugin.json` 声明版本、入口和展示信息，`assets/` 放插件图标等资源 |
| `plugins/<plugin>/skills/<skill>/` | `SKILL.md` 写适用场景和执行规则，`agents/openai.yaml` 配置展示和调用方式 |
| Skill 下的 `references/`、`assets/` | 按需查阅的资料、运行时使用的模板或素材 |
| Skill 下的 `scripts/`、`tests/` | 该 Skill 的脚本和回归测试 |
| 根目录的 `scripts/`、`.github/workflows/` | 仓库工具和自动化流程，如生成 [Token 报告](SKILL_TOKEN_REPORT.md) |

### 设计决策

ADR 放在 `docs/adr/<plugin>/`，每个 Plugin 独立编号，文件名用 `0001-主题.md`。只记录值得长期保留的背景、决定和取舍。同一决策涉及多个 Skill 时写在一篇里。

- [第一性原理的设计取舍与消融实验](docs/adr/first-principles/0001-用三条原则手动触发设计反思.md)
- [会话归档的职责与判定原则](docs/adr/session-archive-checker/0001-会话归档的职责与判定原则.md)
