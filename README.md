# codex-skills

Codex 插件市场。可安装的 Plugin 及其来源见 [marketplace.json](.agents/plugins/marketplace.json)。

## 安装

把这个仓库作为 Codex plugin marketplace 添加：

```bash
codex plugin marketplace add SubtleSpark/codex-skills
```

添加后重启 Codex，在 Plugins 里选择 `Codex Skills` marketplace，然后安装需要的 plugin。

后续更新 marketplace：

```bash
codex plugin marketplace upgrade codex-skills
```

## 仓库维护

Plugin 是独立安装和版本管理的单元。一起交付的 Skill 放在同一个 Plugin 下，按需创建目录。

| 位置 | 用途 |
| --- | --- |
| `.agents/plugins/marketplace.json` | 注册 Plugin 和安装来源 |
| `plugins/<plugin>/` | `.codex-plugin/plugin.json` 声明版本、入口和展示信息，`assets/` 放插件图标等资源 |
| `plugins/<plugin>/skills/<skill>/` | `SKILL.md` 写适用场景和执行规则，`agents/openai.yaml` 配置展示和调用方式 |
| Skill 下的 `references/`、`assets/` | 按需查阅的资料、运行时使用的模板或素材 |
| Skill 下的 `scripts/`、`tests/` | 该 Skill 的脚本和回归测试 |
| 根目录的 `scripts/`、`.github/workflows/` | 仓库工具和自动化流程，如生成 [Token 报告](SKILL_TOKEN_REPORT.md) |

### 设计决策

ADR 放在 `docs/adr/<plugin>/`，每个 Plugin 独立编号，文件名用 `0001-主题.md`。只记录值得长期保留的背景、决定和取舍。同一决策涉及多个 Skill 时写在一篇里。

示例 [会话归档的职责与判定原则](docs/adr/session-archive-checker/0001-会话归档的职责与判定原则.md)。

## 第一性原理

[`$first-principles`](plugins/first-principles/skills/first-principles/SKILL.md) 仅手动触发，可与其他 Skill 组合使用。[设计取舍与消融实验](docs/adr/first-principles/0001-用三条原则手动触发设计反思.md)

```text
用 $first-principles 重新审视这个方案，哪些复杂度可以省去？
```

## 可移植性检查

[`$portability-check`](plugins/portability-check/skills/portability-check/SKILL.md) 找出影响复用的隐含环境依赖，默认只检查。

```text
使用 $portability-check 检查这次改动。从别的目录运行，哪些输入或输出可能悄悄换了位置？
使用 $portability-check 检查这份部署文档。在干净环境中，仅安装列出的依赖能否复现结果？
```

## 知识回流

`Knowledge PR` 仅手动触发，从当前知识库及其 Worktree 的本次任务成果中选择性提炼知识，向同一知识库提交 PR。

安装该 plugin 后，可手动调用：

```text
使用 $knowledge-pr，将本次任务相关知识整理为当前知识库的 PR。
```

流程：整理当前任务相关知识 → 对照最新主库与相关 PR → 检查文本与知识冲突 → 提交 PR → 结束。没有合适增量时直接结束。

Skill 不扫描整个工作树的历史积累，不在任务结束时自动运行，不自动合并或跟踪 PR，也不自动同步或清理源工作树。扩大材料范围、合并及同步需要另外明确要求。机器路径、远端主仓库与目标分支在运行时核对。

Skill 的 `agents/openai.yaml` 设置 `allow_implicit_invocation: false`，禁用隐式调用。

## 视频课件转 PPT

`video-to-ppt` 默认每5秒完整采样，要求当前帧与原始前、后邻帧的960×540灰度SSIM均≥0.995筛出稳定图，再按64位pHash≤1且dHash≤2、后置SSIM≥0.995依次去重，保留首次合格帧输出PDF或PPT。首尾默认排除，全部原图、邻接得分、拒绝原因及阶段归属均保存；不加载AI决定。短展示或持续变化的真实页可能被稳定性排除，三个采样点相似不证明中间连续10秒稳定。

```text
使用 $video-to-ppt 每5秒采样，按原始前后邻帧SSIM筛稳定页，再经双哈希和SSIM去重，导出首次合格顺序PDF。
```

默认入口是 `plugins/video-to-ppt/skills/video-to-ppt/scripts/auto_pdf.py`，需要现有 ffmpeg/ffprobe、Python 3.12+、NumPy、Pillow、ReportLab、pypdf及scikit-image。缺失时提示并停止，不自动安装或拉取运行时。提高哈希阈值或降低去重SSIM阈值会更激进；提高稳定性阈值会排除更多帧。固定采样和感知哈希都可能漏掉不同内容，自动结果不宣称恢复全部原课件。

回归验证：使用已有上述依赖的Python执行 `python -B -m unittest discover -s plugins/video-to-ppt/skills/video-to-ppt/tests -v`；不需要真实视频或AI决策。

## 会话检查与尝试归档

安装 `Session Archive Checker` 后可使用两个 Skill。

- `$session-archive-checker` 只读检查任务、成果和遗留事项。本次未提交的正式改动默认阻止归档，除非你明确要求保留。
- `$try-archive` 仅在明确调用时执行。它复用同一检查，先回收安全的临时资源，再集中询问需要你决定的事项。处理后复查，通过就归档当前会话。
