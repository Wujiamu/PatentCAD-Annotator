# PatentCAD-Annotator 2025 适配组

> **状态：已完成（1.0.0）**
> AutoCAD 2025 迁移到 .NET 8，使用 System.Text.Json，零外部依赖。
>
> 此包面向采用 .NET 8 的 AutoCAD 2025 和 2026。AutoCAD 2026.1.2 起改用 .NET 10，当前包尚未在这一运行时实机验收。 [Autodesk 托管 .NET 兼容表](https://help.autodesk.com/cloudhelp/2026/ENU/AutoCAD-Customization/files/GUID-A6C680F2-DE2E-418A-A182-E4884073338A.htm)

## 目标环境

| 项目 | 值 |
|------|-----|
| 操作系统 | Windows 10 1607+ / Windows 11 |
| AutoCAD | 2025 和采用 .NET 8 的 2026 |
| .NET | 8.0 (Core，脱离 .NET Framework) |
| 编译器 | VS2022+ / .NET SDK 风格 csproj |
| 托管程序集 | acdbmgd.dll + acmgd.dll + accoremgd.dll |
| JSON | System.Text.Json（内置，零 NuGet 依赖） |

## 与 2015 版的差异

| 特性 | 2015 版 | 2025 版 |
|------|---------|---------|
| .NET | 4.5 (Framework) | 8.0 (Core) |
| Win7 | 支持 | **不支持** |
| JSON | Newtonsoft.Json | System.Text.Json（内置） |
| csproj | 旧式 | SDK 风格 |
| 外部依赖 | Newtonsoft.Json.dll | 无（单 DLL 部署） |
| 标注方式 | MLeader（F 方案） | MLeader（F 方案，相同） |

## 编译步骤

1. 从对应的 AutoCAD 2025 或 2026 安装目录复制 `acdbmgd.dll`、`acmgd.dll`、`accoremgd.dll` 到 `PatentMarker/lib/`
2. 确保已安装 .NET 8 SDK
3. 在 `PatentMarker/` 目录执行：`dotnet build -c Release`
4. 输出：`PatentMarker/bin/Release/net8.0-windows/PatentMarker.dll`

## 部署

1. 将 `PatentMarker-2025-deploy/` 整个文件夹复制到目标机器固定目录
2. 运行 `PatentMarker-2025-deploy/install-2025.ps1`（需 PowerShell）
3. 重启 AutoCAD
4. 命令行输入 `BZ` 验证

## 命令清单

| 命令 | 拼音别名 | 功能 |
|------|---------|------|
| `PATPALETTE` | `BIAOZHU` / `BZ` | 打开字典面板 |
| `PATMARK` | `BZM` | 创建 MLeader 引线标注（F 方案三点顶点链） |
| `PATCHECK` | `BZC` | 漏标检测：报告"字典有 · 图纸未标注"清单并在面板高亮 |
| `PATALIGN` | `BZA` | 对齐标注文字（先选标注，再选线/框基准；空间不足时自动延伸排列） |
| `PATSELECTALL` | `BZS` | 全选 PAT 标注实体 |
| `PATMLSET` | — | MLeader 脚本化开关 |
| `PATMLVERIFY` | — | MLeader 形态诊断报告（对照记录点链校验） |
| `PATBRACE` | `DAGUOHAO` | 三点创建独立参数化矢量大括号 |
| `PATBRACEEDIT` | — | 通过控制点或输入高度/宽度调整大括号 |
| `PATDOCTOR` | `BZD` | 插件自检并生成诊断报告 |

## 面板交互

- Word 附图标记识别支持 123A、123A1、123A2 等字母后继续数字的编号；编号在逗号、顿号、分号或句号等既有标点处分隔。
- 默认点数模式为三点；点击“点数”按钮后切换为无限点。
- 三点或无限点标注过程中，按 ESC 或右键菜单中的“确认/取消”都可以退出当前标注命令；无限点采集到一半时也可以直接取消。
- 单击条目只选择，双击条目直接进入 `PATMARK` 标注。
- 面板标注请求按当前图纸隔离并去重；若 CAD 正在执行其他命令，会在空闲后自动补发一次 `PATMARK`，不会叠加失效命令。
- 右键条目选择“编辑条目”，或选中后按 `F2` 修改编号/名称；编辑窗口只负责保存、删除或取消。
- 标注用 **MLeader（F 方案）**：单个多重引线实体自持 MText，顶点链为 `附着点 → 拐点… → 缩进端点`（末顶点沿最后一段方向缩进 0.4×字高，不直接触及文字），文字仍锚定在 `TextLocation`；并禁用全部自动几何（dogleg/landing/extend），无鱼钩、无额外附着点。
- 用户点链同时写入扩展字典 `PATENTMARKER_MLEADER`（Xrecord），供 `PATSELECTALL` 识别与 `PATMLVERIFY` 形态诊断对照。
- `PATMLVERIFY` 会 Explode 全部 PAT MLeader 并对照记录点链输出报告，是回归测试工具；对齐（`PATALIGN`）移动文字时末顶点自动跟随并同步重写点链，因此对齐后仍能通过校验。
- `ExtendLeaderToText` 为 2014+ SDK 属性，代码中以反射访问以保持 2010-2012 单一源码兼容。
- 面板新增"检测/对齐"按钮，分别触发 `PATCHECK`（漏标检测，完成后高亮未标注条目）与 `PATALIGN`（选择集先行的线/框对齐）。
- 新增条目仍通过面板"新增条目"按钮进入编辑窗口。
- 面板"Brace/大括号"按钮启动 `PATBRACE`；`PATBRACEEDIT` 可重新点选控制点，也可直接输入高度和宽度。大括号是独立 Polyline，不参与 Leader/MText 关联。
- 第三点决定中部尖点方向和宽度：竖向可向左/向右，横向可向上/向下；完整轮廓保持在端点轴线与尖点之间，直干位于所选宽度中线。

详见 [docs/version-plan.md](../../docs/version-plan.md)。
