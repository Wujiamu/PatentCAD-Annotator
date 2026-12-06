# PatentMarker · 专利附图标注工具

PatentMarker 从 Microsoft Word 专利说明书提取附图编号和名称，让你在 Autodesk® AutoCAD®、PowerPoint 或 Visio 里直接选编号标注，并检查漏标。三条路线共用一个 Word 导出器，按你使用的绘图软件选装。

**v1.0.4** · [下载安装](#下载安装) · [看操作演示](#看操作演示) · [旧版 AutoCAD 与反馈](#旧版-autocad-与反馈) · [更新记录](CHANGELOG.md) · [English](#english)

[![PatentMarker 实机操作演示封面](demo/readme-media/video-cover.png)](demo/readme-media/patentmarker-overview.mp4)

[观看或下载完整宣传片（1 分 52 秒，1080p，有音效）](demo/readme-media/patentmarker-overview.mp4)

Autodesk screen shots reprinted courtesy of Autodesk, Inc. Autodesk and AutoCAD are registered trademarks of Autodesk, Inc. in the United States and other countries.

> Word 把编号字典写在文档所在目录。标注保存在各自的图纸或文稿里，Word 与标注端通过本地的 `.dict.json` 交换数据。

## 下载安装

先备好 Windows 桌面版 Word 和要用的标注软件。[下载当前仓库 ZIP](https://github.com/Wujiamu/PatentCAD-Annotator/archive/refs/heads/master.zip) 后，按下面的路线准备安装文件。部署目录需要可写，安装后保持目录位置和包内文件布局。

| 我用什么标图 | 准备哪些组件 | 装完从哪打开 |
|---|---|---|
| **AutoCAD** | 从下表选一个 `PatentMarker-<年份>-deploy` 目录，里面有 Word 和 CAD 两端的安装文件 | 在 CAD 命令行输入 `BZ` |
| **PowerPoint** | 安装 [Word 导出器](word-addin/)，按 [Office 打包说明](office-com-addin/README.md#构建与安装) 生成安装包，再按 [PowerPoint 安装指南](office-com-addin/ppt-release-readme.md) 安装 | 完全退出并重开 PowerPoint，加载项自动打开浮动面板 |
| **Visio** | 安装 [Word 导出器](word-addin/)，按 [Office 打包说明](office-com-addin/README.md#构建与安装) 生成安装包，再按 [Visio 安装指南](office-com-addin/visio-release-readme.md) 安装 | 完全退出并重开 Visio，加载项自动打开浮动面板 |

### AutoCAD 按年份选包

| AutoCAD 年份 | 部署目录 | 安装入口 | .NET 目标 |
|---|---|---|---|
| **2007–2009** | [2007 包](PatentMarker-2007-deploy/) | `install-2007.vbs` | 2.0 |
| **2010–2012** | [2010 包](PatentMarker-2010-deploy/) | `install-2010.vbs` | 3.5 |
| **2013–2014** | [2013 包](PatentMarker-2013-deploy/) | `install-2013.vbs` | 4.0 |
| **2015–2024** | [2015 包](PatentMarker-2015-deploy/) | `install-2015.vbs` | 4.5 |
| **2025 和采用 .NET 8 的 2026** | [2025 包](PatentMarker-2025-deploy/) | `install-2025.ps1` | 8.0 Windows |

安装前关闭 AutoCAD，再运行对应入口。选择的 DLL 要与本机 AutoCAD 年份匹配，Windows 版本也须满足宿主自身要求。2025 组可按该包说明使用 `NETLOAD` 手动加载。 [分版说明](docs/version-plan.md) · [2025 版使用说明](cad-plugin/2025/README.md)

Autodesk 从 AutoCAD 2026.1.2 起改用 .NET 10，当前 2025 包尚未在该运行时完成实机验收。 [Autodesk 托管 .NET 兼容表](https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-Customization/files/GUID-A6C680F2-DE2E-418A-A182-E4884073338A.htm)

### 安装共用的 Word 导出器

1. 保存文档并关闭所有 Word 窗口。从所选 CAD 部署目录或 [word-addin](word-addin/) 运行 `install-vba.vbs`。
2. 重开 Word。按 `Alt+F8`，运行 `ShowPatentDictPanel`，打开「专利标注字典工具」。
3. 保存说明书后，点击「手动导出字典」。要随普通保存更新字典，可在同一面板启用保存时自动导出。

安装器将 `PatentMarker.dotm` 放进当前用户的 Word Startup 目录，保留 `Normal.dotm` 和其中的用户宏。升级或卸载前先关闭 Word，卸载用安装包配套的 `uninstall-vba.vbs`。

<details>
<summary><strong>可以把安装交给 AI Agent</strong></summary>

把仓库地址和这段说明交给你的 Agent，也可以按上面的步骤手动安装。

> 请读取 PatentMarker 的 README，核对本机的 Word、目标绘图软件版本和 Office 位数。我用【AutoCAD / PowerPoint / Visio】标图，请准备这一路线的安装包，按指南安装 Word 导出器和对应标注端。用 README 的虚构示例确认能导出字典、打开面板并找到漏标项，把实际结果告诉我。

</details>

## 看操作演示

宣传片和下面四段动图共用分镜。Word 和 AutoCAD 2026 的实机画面用同一组固定支架编号串起导出、三点标注、漏标检测和补标。画面配有鼠标轨迹和点击提示，宣传片还配有操作音效。

### Word 导出编号字典

在「开发工具 → 宏」选中 `ShowPatentDictPanel` 并点击「运行」。打开「专利标注字典工具」后点「手动导出字典」，把「1 底座」和「2 支架」写入同目录的 `.dict.json`。

![在 Word 中运行 VBA 宏并将底座和支架导出到字典](demo/readme-media/word-export.gif)

### AutoCAD 选编号标注

输入 `BZ` 打开「PatentMarker 字典」，双击「1 底座」。按三点模式依次指定附着点、拐点和文字位置，在底座旁生成引线编号。

![在 AutoCAD 字典面板双击底座条目，依次拾取三点并生成编号 1](demo/readme-media/cad-mark.gif)

### 检查图纸还缺哪些编号

点击面板「检测」，也可输入 `BZC`。只标了底座时，面板把「2 支架」标为橙色并加 △，命令行也会列出这一项。补标支架后再检测，命令行显示「全部字典条目均已标注」。

![在 AutoCAD 检测出漏标的 2 支架，补标后复查两个编号](demo/readme-media/missing-check.gif)

### 在 PowerPoint 或 Visio 复用字典

流程图展示如何在保存文稿后选取同一份字典。PowerPoint 把选中的原生直线与编号分组，Visio 用一维线和编号框形成配对。

![同一份字典可绑定到 PowerPoint 和 Visio，并生成各宿主的标注](demo/readme-media/office-dictionary.gif)

## 先用两个编号试一遍

在 Word 新建一份虚构说明书，保存为 `固定支架.docx`，按下面的写法把两个标记放在同一段。走 CAD 路线时，把同名的练习图纸 `固定支架.dwg` 放在同一目录。

```
附图标记说明：1底座，2支架；
```

1. 在 Word 面板手动导出。确认已生成 `固定支架.dict.json`，字典包含编号 1 和 2。需要在资源管理器里找到文件时，可在 Word 面板勾选「显示 JSON（允许手动编辑）」。
2. 在目标宿主里只标一个编号。CAD 打开练习 DWG 后用 `BZ`，双击「1 底座」并拾取三点。PowerPoint 或 Visio 先保存文稿并绑定字典，画一条由文字位置指向部件的原生线，选中它，再在面板用编号 1 标注。
3. 运行漏标检查。CAD 用 `BZC`，PowerPoint 点「检查整份演示文稿」，Visio 点「检查整份文档」。此时应只报「2 支架」。标上 2 后再检查，漏标清单应为空。

PowerPoint 和 Visio 安装后重新启动时会打开各自的浮动面板。关闭或最小化后可从 Windows 任务栏找回，也可用 `Alt+Tab`。保存文稿会一并保存字典关联和已创建的标注。 [面板入口与故障排查](office-com-addin/docs/open-annotation-panel.md)

## 日常标注能做哪些事

- **从说明书提取附图标记。** Word 把编号和名称整理成字典。可手动导出，也可在修改说明书后随保存更新。
- **在 CAD 画引线并排齐。** 搜索编号或名称，双击条目直接标注。可设字高、引线样式、箭头和拾点方式，画好后按一条线或一个框对齐。
- **检查漏标。** CAD 面板点「检测」后，漏标项会亮起，命令行也会列出清单。PowerPoint 检查整份演示文稿，Visio 检查所有前景页。
- **跟进编号和名称变更。** CAD 能查看字典差异，也能在面板里改号、改名和补录。改号可联动当前图纸的同号标注。
- **在 PowerPoint 或 Visio 标现有图稿。** 绑定同一份字典，选中已画好的线，再从面板选编号标注。保存文稿后，下次打开可继续使用。

<details>
<summary><strong>Word 提取规则、导出开关和状态</strong></summary>

- 将编号和部件名称写在「附图标记说明：」后。工具按说明书中的出现顺序提取，兼容常见中英文分隔符和 `1342A`、`123A1` 这样的字母数字编号。
- 同一个编号出现多次时，字典会记录出现情况。编号对应多个名称时，可在字典中查看冲突记录。
- 「手动导出字典」即时生成当前文档的字典。「保存时自动导出」开启后，普通保存也会尝试更新。面板显示加载、保存钩子及最近导出结果。
- 可以在面板显示 JSON。第一次保存或另存为后，进入新路径再普通保存一次，也可以在新路径手动导出。

</details>

<details>
<summary><strong>CAD 标注样式、对齐、大括号和漏标检查</strong></summary>

- 用字典上方的搜索框找编号或名称。单击条目只做选择，双击开始标注，`F2` 或右键打开编辑。
- 默认三点模式采集附着点、拐点和文字位置。「点数」也可切到无限点，适合绕开部件或利用附图留白。标注文字保持水平。可以切换直线或样条、设置字高和箭头大小、开关引线、箭头与下划线。
- 按 `Esc` 或用右键菜单可以退出本次拾点。切换图纸会切回该图纸自己的字典和面板状态。
- 要排齐编号，先选择需要移动的标注，再点「对齐」或运行 `BZA`，按提示给出基准线或基准框。空间不够时沿基准线继续排列，或在框外另起一列。需要全选当前图纸中的产品标注时用 `BZS`。
- 点「Brace／大括号」或输入 `PATBRACE`，指定两端和宽度方向，画出独立的矢量大括号。用 `PATBRACEEDIT` 重选控制点，或输入准确的高度和宽度。
- 点「检测」查找有字典条目、图纸上尚未出现的编号。补标后再检测即可核对结果。同一部件在多处标同号是正常用法。

</details>

<details>
<summary><strong>CAD 字典补录、比较、改号和冲突裁决</strong></summary>

- 用「粘贴识别」从复制来的标记文本补录，预览编号和名称后再写入。也可以用「新增」单独加一条。
- 用「对照」查看字典新增、删除和改动的条目。Word 再导出后，CAD 面板会检查文件变化，也可以点「重载」手动刷新。
- 在面板改名称只改字典。改编号会尝试同步当前图纸中同号的产品标注。图纸同步失败时，面板保留待同步操作，可以重试或明确放弃。删除字典条目后，已有图纸标注可另行处理。
- Word 覆盖由 CAD 改过的字典前，会留一份备份。回到 CAD 可通过「裁决」选择采用 Word 版、恢复 CAD 版或稍后处理。

</details>

<details>
<summary><strong>PowerPoint 和 Visio 的标注、绑定与检查范围</strong></summary>

- 两端都先保存文稿，再绑定 Word 导出的字典。字典只供读取，路径关联和新增标注随当前文稿保存。
- PowerPoint 从原生直线的起点放编号、终点放箭头，再将线和文字分组。点「检查整份演示文稿」可检查所有幻灯片。
- Visio 选中一维线，在起点创建编号框，在终点设置箭头。要让终点随部件移动，可先用 Visio 的原生粘合把线端粘到目标。点「检查整份文档」可检查所有前景页，也会提示损坏的标注配对。
- 字典路径失效时重新绑定。字典暂时不可读时，面板保留上一次有效列表供查看，待文件可读后再继续标注和检查。

</details>

<details>
<summary><strong>展开 CAD 命令和操作细节</strong></summary>

| 操作 | 命令 | 别名 |
|---|---|---|
| 打开字典面板 | `PATPALETTE` | `BZ` / `BIAOZHU` |
| 创建引线标注 | `PATMARK` | `BZM` |
| 检查漏标 | `PATCHECK` | `BZC` |
| 按线或框对齐 | `PATALIGN` | `BZA` |
| 选择当前图纸的产品标注 | `PATSELECTALL` | `BZS` |
| 创建独立的参数化大括号 | `PATBRACE` | `DAGUOHAO` |
| 调整大括号的控制点或尺寸 | `PATBRACEEDIT` | |
| 检查插件、字典与配置并写报告 | `PATDOCTOR` | `BZD` |

MLeader 组还提供脚本化设置 `PATMLSET` 和形态诊断 `PATMLVERIFY`。`PATGEOMVERIFY` 是检查产品标注和大括号几何的诊断命令。

</details>

## 字典和图纸怎么交换数据

<details>
<summary><strong>字典存在哪里，另存为之后怎么处理</strong></summary>

- **Word 导出位置**是文档所在目录。没有 DWG 时用 Word 文件主名，只有一个 DWG 时用 DWG 主名。有多个 DWG 时从手动导出选择目标，自动保存复用该文档已选定的目标。
- **CAD 读取位置**优先是当前 DWG 同目录、同主名的字典，其次是存在的 `config.DefaultDictPath`。PowerPoint 与 Visio 根据文稿中保存的绑定路径读取。
- **首次保存或另存为后**，在新路径再普通保存一次，或手动导出。已有路径的文档执行另存为时，保存事件可能先更新旧路径。
- **交接项目**时把 `.dict.json` 和需要保留的备份一起复制。它们默认带隐藏和系统属性，可使用面板的「显示 JSON」入口查看。手动修改字典时使用标准 UTF-8 JSON，改完在 CAD 面板重载核对。

</details>

<details>
<summary><strong>写入、备份和冲突怎么处理</strong></summary>

| 动作 | 写到哪里 |
|---|---|
| Word 导出 | 根据 Word 正文生成或更新字典文件 |
| CAD 新增、修改或删除字典条目 | 写回字典。改号另有当前图纸相同编号的联动处理 |
| PowerPoint / Visio 绑定字典、创建标注 | 读字典，在各自文稿中保存绑定和标注 |

Word 正文在 Word 中编辑。CAD 写回后的字典在 Word 再次覆盖前会形成 `.word-*.bak` 备份，CAD 面板可选「采用 Word」「恢复 CAD」或「稍后」。字典、Word 文档和图纸各自保存。遇到两端修改同一字典时，核对备份与当前字典，再裁决保留哪版。 [字典契约](office-com-addin/docs/dictionary-contract.md)

</details>

<details>
<summary><strong>为什么用一个 JSON 文件，CAD 却有五个部署包</strong></summary>

共用本地字典后，Word 和标注端可以分开打开。CAD、PowerPoint 和 Visio 保留各自的原生标注实体和保存方式。AutoCAD 的托管 API 与 .NET 运行时按代际变化，所以分成五个适配组。2007 组用 Leader 与 MText，其他组用承载文字的 MLeader。 [项目架构](docs/project-family.md) · [版本方案](docs/version-plan.md)

</details>

## 没看到面板或字典时

| 现象 | 先核对哪里 |
|---|---|
| Word 宏列表找不到工具 | 关闭并重开 Word，检查 Startup 是否已安装 `PatentMarker.dotm`，宏是否允许加载 |
| Word 已导出，CAD 字典没更新 | 核对导出的实际文件与 DWG 主名。有多个 DWG 时检查当前文档的目标选择 |
| PowerPoint / Visio 面板为空 | 先保存文稿，再选择或绑定实际的 `.dict.json`。面板未出现时查看 [加载项指引](office-com-addin/docs/open-annotation-panel.md) |
| 导出失败或字典无法读取 | 查文档目录的 `autoexport-error.txt`，再看 `%LOCALAPPDATA%\PatentMarker\Logs`，核对文件占用、路径、权限和 JSON 格式 |
| CAD 命令找不到或加载异常 | 按年份核对包。能加载时运行 `BZD`，否则使用包内的外部 `doctor` 脚本 |

## 旧版 AutoCAD 与反馈

本机缺少 AutoCAD 2007、2010、2013、2015 的运行环境。选包请参考上面的年份表。这四组适配包的安装、标注和检测留待对应版本的 AutoCAD 实测。

如果你在这些版本上使用，欢迎附上 AutoCAD 年份和位数、安装包版本、重现步骤和脱敏样例来提 Issue。也欢迎用自己的 AI Agent 在对应环境定位、验证和修正问题，再提交 PR。 [提 Issue](https://github.com/Wujiamu/PatentCAD-Annotator/issues/new) · [Pull Requests](https://github.com/Wujiamu/PatentCAD-Annotator/pulls)

## 从源码构建与开发

<details>
<summary><strong>构建、同步、发布和可编辑动画源</strong></summary>

- **Word** 的唯一源码在 [vba/](vba/)。[Word 加载项](word-addin/PatentMarker.dotm) 和五套部署包都使用这一份源码。改动后依次同步 VBA、用 [Word 构建器](tools/build-vba-addin.vbs) 重建加载项，再同步并核对五个包中的 Word 资产。 [开发记录](docs/development-log.md)
- **AutoCAD** 的公共代码在 [cad-plugin/Shared/](cad-plugin/Shared/)，各版引用自己的宿主 SDK。按版本准备 ObjectARX SDK 和对应的 .NET 构建工具，再运行 `./build.ps1 -Version 2025` 或所选年份。使用 `package.ps1` 暂存发行文件和许可证，2013 与 2015 会合并 Newtonsoft.Json。 [2007](cad-plugin/2007/README.md) · [2010](cad-plugin/2010/README.md) · [2013](cad-plugin/2013/README.md) · [2015](cad-plugin/2015/README.md) · [2025](cad-plugin/2025/README.md)
- **PowerPoint / Visio** 的构建、打包和检查入口在 [Office 加载项说明](office-com-addin/README.md#构建与安装)。单独打包分别用 `package-ppt.ps1` 和 `package-visio.ps1`。
- **版本及验证记录**参见 [更新记录](CHANGELOG.md) 和 [Office 验收记录](office-com-addin/test-evidence/office-release-validation-20261001.md)。
- **宣传片与动图**共用同一份分镜。准备 Pillow、NumPy 和 PATH 中的 FFmpeg，从项目根目录运行 `python tools/render-readme-media.py` 即可重新生成。字幕使用随演示源码提供的 Noto Sans SC，按 SIL Open Font License 1.1 发布。 [分镜文件](demo/readme-media/frames/timeline.json) · [渲染脚本](tools/render-readme-media.py) · [字体来源](https://github.com/google/fonts/tree/2894aab31764f10f29c421bdfd2340d3b382d384/ofl/notosanssc) · [字体许可证](demo/readme-media/fonts/OFL.txt)

</details>

## English

<details>
<summary><strong>Quick start in English</strong></summary>

PatentMarker extracts reference numerals and names from Word into a local `.dict.json` file. Choose AutoCAD, PowerPoint or Visio as the annotation host. The Word exporter is shared.

1. [Download the current repository ZIP](https://github.com/Wujiamu/PatentCAD-Annotator/archive/refs/heads/master.zip) and pick the package for your AutoCAD year from the [compatibility table](#autocad-按年份选包). For PowerPoint and Visio, see the [Office build and package guide](office-com-addin/README.md#构建与安装).
2. Close Word, run `install-vba.vbs`, restart Word, and run `ShowPatentDictPanel` from `Alt+F8`. Save the document, then export the dictionary from the palette.
3. In AutoCAD, open the drawing and run `BZ`. Double-click an entry to mark it and use `BZC` to check for missing annotations. In PowerPoint or Visio, restart the host after installing the add-in, save the document, then bind the dictionary and mark a selected native line.

[Demo video with sound](demo/readme-media/patentmarker-overview.mp4) · [PowerPoint](office-com-addin/ppt-release-readme.md) · [Visio](office-com-addin/visio-release-readme.md) · [Changelog](CHANGELOG.md)

</details>

[MIT 许可证](LICENSE)
