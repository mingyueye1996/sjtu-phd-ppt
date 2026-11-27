# SJTU Defense PPT · 学术答辩幻灯片技能

用论文证据组织答辩，按个人或院校模板生成可编辑的 PowerPoint。适用于博士预答辩、正式答辩、年度考核，以及已有报告的局部调整。附中文说明、8页可编辑样稿及页序检查工具。

![研究问题页和定量对照页](references/template-preview.jpg)

## 下载与使用

- **直接使用模板**：下载 [PowerPoint 模板](https://github.com/mingyueye1996/sjtu-defense-ppt/raw/refs/heads/main/assets/sjtu-defense-starter.pptx)，另存副本，替换图、表和讲者信息。
- **安装 Codex 技能**：下载 [发布包](https://github.com/mingyueye1996/sjtu-defense-ppt/releases/latest/download/sjtu-defense-ppt.zip)，解压得到 `sjtu-defense-ppt` 文件夹。将整个文件夹放进个人技能目录 `~/.codex/skills/`，或自定义的 `$CODEX_HOME/skills/`。打开新的 Codex 会话，附上论文或旧稿后使用下面的提示词。
- **通过 Git 安装**：也可以把本仓库直接克隆到上述技能目录，文件夹内应能直接看到 `SKILL.md`。

> 用 $sjtu-defense-ppt 根据附件论文准备一份30分钟的预答辩报告。沿用我的模板，重点解释方法对照、关键误差和适用范围，交付可编辑PPT和正文放映PDF。

## 制作流程

1. 从论文中提取研究问题、比较对象、原图和指标。已安装 `nature-paper2ppt` 时可调用它生成中文初稿；独立使用时，技能内也提供了起稿步骤。
2. 将证据排入双栏或三栏样页。方法页说明测量位置，结果页并列参考场、对照场与误差，结论页区分实证结果和下一步验证。
3. 从蓝色页眉取主色，统一表头、分栏标题和结论条。换用其他院校的模板时，可沿用其母版和配色。
4. 导出后检查中文显示、坐标与图例、正文及隐藏答疑页顺序。运行 `python scripts/inspect_deck.py "报告.pptx"` 可列出页序与实心填充；此脚本仅使用 Python 3 标准库。

更多示例见[内容编排](references/story.md)和[版式与放映核对](references/layout.md)。

## 许可证与素材

原创技能说明、脚本与版式设计采用 [MIT 许可证](LICENSE)。示例模板和预览中所示的上海交通大学校名、校徽、标识、校园照片及其他第三方美术素材，相关权利归各自权利人所有；使用这些素材请遵循权利人的授权要求。本项目为个人分享。面向其他机构制作报告时，可换用自己的标识和图片。
