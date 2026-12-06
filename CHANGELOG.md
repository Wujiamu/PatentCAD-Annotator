# Changelog

本项目的对外版本管理自 **1.0.0** 开始。早于 1.0.0 的 v2.0–v5.3 均为发布前开发里程碑，已并入 1.0.0 的功能总览（见根 `README.md` 的"版本历史"），不再作为独立对外版本号呈现。

This project's public versioning starts at **1.0.0**. Internal iterations v2.0–v5.3 are pre-release milestones merged into the feature overview of 1.0.0 (see the "Version history" section of the root `README.md`) and are no longer exposed as standalone public releases.

Adopts [Semantic Versioning](https://semver.org/).

***

## [Unreleased]

- 更新 README、安装指引和 Word、AutoCAD 操作演示。
- 重新生成发行制品。Release 构建省略调试符号，Word 模板使用中性构建目录与项目作者信息。
- 将公开验收记录中的本机标识替换为占位符，保留测试结果与原始制品指纹。仓库下载入口使用当前分支。

## [1.0.4] - 2026-11-03

本轮为系统性缺陷修复：按 `docs/repair-plan.md` 完成 28 个任务包，覆盖 35 个追踪条目。每项都以同一场景在修复前失败、修复后通过作为闭环，证据在 `docs/test-evidence/repair-*/`。

### Fixed — 词典解析与编号

- **名称在前的超长编号被静默截尾**：`底座123456、` 曾被解析成 `23456`，首位数字被吞进名称。C# 与 VBA 现在共用同一套编号左边界规则；编号起点只在实际名称捕获组之后定位，名称里含相同数字（`壳体X123 支架 123、`）仍能正确识别。
- `123456底座，` 这类超长编号明确拒绝，不再产生截短条目。
- 解析统计改为基于未去重命中，名称多数票不再被稀释。

### Fixed — 字典写入与冲突裁决

- **原子写入**改用同卷替换并保留原文件属性与安全描述符；失败时恢复原文件，不留下临时或回滚文件。
- **当前 JSON 损坏时可以从合法备份恢复**。此前恢复入口依赖「当前文件已成功解析」，备份有效也用不了；现在恢复选择取自磁盘真实字节，坏当前文件不再阻断恢复。
- 反向情形同样修正：**备份损坏时不再挡住「采用 Word 版」**。备份能否解析只约束「恢复 CAD 版」这一个动作。
- **部分写入后的面板视图**与真实文件一致。此前写盘成功但基线更新失败时，面板仍显示旧内容，且轮询因自写通知而永不刷新。
- **快照解析的字节与计算身份时读到的字节是同一份**。此前若文件在两次读取之间被替换，会得到 A 的身份配 B 的模型，随后以 A 的身份做校验却把 B 的条目写进 A。

### Fixed — 改号与图纸同步

- **待同步操作不再丢失**。此前同一图纸后续的无关改号会清空或覆盖先前的失败记录；现在存在欠账时拦截该图纸所有后续编号变更，直到完成或显式放弃，名称编辑仍可正常进行。
- **新增「显式放弃」入口**。计划要求的这条出路此前没有任何调用方，收紧守卫后会变成该图纸无法再改号。
- 提交身份由写入方在写成功那一刻保存，不再从重新加载的模型回读；外部替换、删除或缺失不会被当成「本次提交」。
- 字典变化、路径漂移、文档切换时保留失败记录并要求重新确认，不会只因新字典恰好含同号就执行。

### Fixed — 大括号与几何

- 大括号创建与端点编辑拒绝非共面输入，失败前保留已有顶点；零高程与恒定非零高程都保持。
- `PATGEOMVERIFY` 的 B9 补充四段圆角参考轮廓检查；T3 改用实际 `MText.Location` 复算，不再读 Xrecord 旧文字点。

### Fixed — Word 导出与安装

- 导出前备份被 CAD 修改过的旧字典时，**不覆盖已存在的恢复点**：同一秒内的第二次导出宁可失败并报错。
- 写入失败时先关闭已关闭的 stream 再清理，避免残留 `.tmp-*` 文件。
- 安装器整链路改为先暂存、逐字节校验、可恢复替换；不导入也不保存 `Normal.dotm`。

### Fixed — Office 加载项

- PowerPoint / Visio 面板每次轮询重新解析绑定，避免旧状态残留。
- 标注扫描按身份标签递归，组合后仍能识别；可见编号与 `PATNUMBER` 不一致的不再计入。
- 旋转后引线端点按顺时针矩阵换算，不再错位到另一端。
- 安装器/卸载器回滚顺序改为「先确认文件完整，再恢复注册项」；文件不完整时不会启用指向残缺目录的注册项。注册状态按四态判定，区分「旧安装未动」「路径已变」「本次写过注册」「回滚中停用过」。

### Changed — 验证入口

- 新增 `tools/run-office-tests-vstest.ps1`：从隔离目录用真实 VSTest 运行 net48 测试，只接受本次运行自己的 TRX，默认结果路径在返回后仍可读。

### Verified

2025 测试 312 项、四组模拟 83/96/96/96 全部通过；Office 测试 Visio 48、PowerPoint 34 通过；五版编译（含 .NET 2.0 目标）通过；静态与同步门禁通过；隔离安装矩阵 127/0 与 126/0；真实 Word 16.0 安装后端到端通过。

四个旧宿主（2007/2010/2013/2015）与真实 CAD 面板交互仍待外部环境验收，未计入本轮结论。

***

## [Unreleased] - 1.0.3 candidate (2026-10-01)

- R8 边框间隙：按用户确认的实际文字边框面对拐点一侧保留0.4H间隙，保留文字拾取位置；修正无限点Enter重复末拐点并统一对齐附着。同一最终判定器拒绝旧Creator与冻结旧图、接受修复图；当前GUI、实载身份和保存后冷重开逐项见[本轮验收](docs/acceptance-current.md)。另修复跨目录打包Git身份及报告源码绑定/未执行项误放行。四个旧宿主留待外部实测。

### Added

- 新增独立的实验性 Word→PowerPoint 0.1.2.0 / Word→Visio 0.1.4.0 COM 加载项：手选只读字典、原生线绑定编号、文稿内持久化、两秒刷新及整稿漏标检查。PPT 使用形状组 / Tags / Custom XML，Visio 使用一维线与编号框配对 / ShapeSheet，前景页参与检查。两端有可恢复安装器及独立 CI 门禁；本机 Office 16 x64 通过限定 L3 面板与保存重开链路，原生鼠标绘制、Visio 原生选线及旧版宿主待验。
- 提取 Office 专用字典模型、只读解析器、COM 接口和诊断链接源码；跨 CAD / Office 仅共享编号身份比较器。补齐只读解析与标注拒绝测试，PPT 7/7、Visio 24/24；共享编号比较修正经 CAD 122 项单测及五版编译验证，未加入本次独立验收的 CAD 部署 DLL。
- CAD 的字典面板现在可以用“显示 JSON/隐藏 JSON”切换当前 `.dict.json` 的 Explorer 可见性；Word 面板提供对应的手动编辑开关。切换只改变 Hidden/System 文件属性，不改变 JSON 内容。
- Word 与五个 CAD 版本的字典写回会保留用户选择的可见状态，新建字典仍默认隐藏；增加了 2025 版属性往返和写回保留测试。
- 新增由根 VBA 真源构建的 `PatentMarker.dotm` 全局模板、配套 Startup 安装/卸载器、生命周期诊断日志，以及严格区分 L2 源码直导入与 L4 安装后正常启动的回归脚本。
- 新增 DOTM 包内宏发现元数据门禁及安装后扩展矩阵；扩展矩阵使用第二个正常 Word 新进程覆盖多文档隔离、Save As 改名/换目录、锁定/只读字典失败与恢复、Word 运行中拒绝安装及卸载，并逐项输出业务断言。

### Fixed

- 修复 CAD 面板标注、大括号、对齐与检测间的交互命令切换，按图纸保留最新请求；修正四版 MLeader 的左右中部附着及连接方向，消除文字下方自动延伸线和新建样条回折，并补充形态诊断。最终 2025 部署候选在 AutoCAD 2026 x64 完成安装后 GUI、夹点及多图纸验收，同包命令矩阵 16/16；其他年份宿主待验，见 [CAD 验收](docs/cad-acceptance-20261001.md)。
- 修正 Visio Windows PowerShell 5.1 脚本编码与负例跳过误报 PASS；完整反射诊断要求 Windows PowerShell 5.1 STA，Core 环境返回 SKIP。补齐选择拒绝的同场景故障注入，见 [Office 验证](office-com-addin/test-evidence/office-release-validation-20261001.md)。
- 修复“手动导出有效、关闭并重新启动 Word 后普通保存仍不自动导出”：旧路径依赖文档 `AutoOpen`，既没有可靠的全局启动入口，旧回归又通过测试夹具直接启用钩子。现在 Startup 全局模板使用 `AutoExec` 幂等初始化模块级 `WithEvents` 保存钩子，并由 `AutoExit` 释放；本机 Word 16.0 64 位已用正常 `WINWORD.EXE` 全新进程验证普通保存直接生成并解析 JSON。
- 修复 Word 安装器可能覆盖 `Normal.dotm`、进而丢失用户宏的架构风险。五套安装器不再导入或保存 Normal，只对预构建 `PatentMarker.dotm` 做暂存、逐字节校验、可恢复替换和所有权清单；卸载器只移动本项目文件。隔离故障注入已验证安装/卸载中途失败回滚，真实 Startup 验证中 Normal 与非产品模板 SHA-256 均不变。
- 修复 `vba-sync.ps1 -Check` 发现漂移仍返回成功的问题，并增加 `sync-word-addin.ps1 -Check`；静态门禁会在临时副本中故意制造两类漂移，断言检查非零退出且不写文件，构建/打包同时校验规范 VBA、加载项、安装器和卸载器与五套部署包一致。
- 修复正式面板回归被宽泛 `*test*.vbs` 忽略、干净检出可能缺少测试的问题：`.gitignore` 明确放行 `tools/test-vba-panel.vbs`，Structure 门禁强制要求完整 Word L2/L4 工作流资产存在；面板回归按签名核对 3 个无参公开入口，不再误计带参数的诊断过程。
- 修复安装后黑盒探针过早枚举 Word Templates 的竞态：附加 COM 后会在有限超时内等待指定 Startup 模板和 ENABLED 钩子，超时则输出实际加载模板，而不把“COM 已可用”误当成启动完成。
- 修复重新生成的 DOTM 虽含 `vbaProject.bin`、但缺少 `vbaData.xml` 及关系而导致模板已加载但 `AutoExec` 未运行的问题。构建器现在确定性补齐并验证恰好 3 个公开宏的发现元数据；Structure、Static 与打包均把它作为硬门禁。
- 修复导出到已存在字典失败时把 Hidden/System 等原属性清零的问题。VBA 现在记录并在成功或失败路径恢复完整原始属性；锁定和只读故障注入同时断言旧 JSON、属性和 Word 未保存状态均保持不变。
- 修复 ADODB 写入失败后先关闭一个已关闭 stream 触发次生错误、导致本次 `.tmp-*` 字典残留的问题；错误清理会分别检查两个 stream 状态并继续删除唯一临时文件。
- 修复 Word 退出时 VBA 状态已被宿主清空后，`AutoExit` 又创建一个仅含 `hook.release` 的伪 run ID。关闭路径现在只沿用已存在的诊断会话；L4 会比较退出前后日志并拒绝任何外来 run ID。
- 修复 Word 回归 VBS 在异常路径未关闭测试文档、导致后续启动 Word 弹出多个 `.docm` 的问题。各脚本现在只清理自己创建的测试文档，同时保留日志和 JSON 诊断文件。
- 修复 Word 面板复选框将 MSForms 的 `True/-1` 错判为数值 `1` 的问题。现在“保存时自动导出”勾选后会正常启用；多 DWG 文档还会先要求选择目标 DWG，选择成功后保存事件直接复用该目标，不猜测其他图纸；“显示 JSON”开关也同步修正。
- 修复 `PATGEOMVERIFY` B9 只检查首末切向、会接受带假端点切向的尖锐折线：新增四段归一化四分之一椭圆参考轮廓检查，保留 11 点尖角反例，并验证 2/4/16/32 采样密度的正常轮廓。
- 修复 `PATGEOMVERIFY` MLeader T3 使用 Xrecord 旧文字点、实际文字移动但点链未更新仍假绿：现在用实际 `MText.Location` 复算，并增加 T3a 点链锚点与 T3b MLeader 文字位置一致性检查。
- 修复几何外部报告门禁漏检 B0c、REQUIRED、ASSERTIONS 计数和 MVID：`tools/verify-geometry.ps1` 现在逐项校验，完整运行保存 DWG/manifest 哈希、stdout/stderr 和成功/失败 `geometry-evidence.json`；SelfTest 增加对应负例。
- 修复 `PATGEOMVERIFY` T3 仍按 Xrecord 倒数第二点计算、实际 MLeader 前一顶点变化仍假绿：通过反射读取实际 `GetVertex` 链，T3 使用实际前一顶点并新增 T3c/T3d 锚点；`MovedPreviousVertexWithoutChainUpdate_IsRejectedByT3` 覆盖四版 RuntimeContract。
- 修复几何报告允许 `braces=0 passed=1` / `texts=0 passed=1` 的矛盾总数：外部校验器现在核对对象总数、passed/failed/unreadable 合法关系；结构化报告还按对象块交叉核对 SUMMARY。
- 修复几何报告同一对象块内重复 assertion ID 仍被接受：`verify-geometry.ps1` 按 `LWPOLYLINE`/`MLEADER`/`LEADER`/`MTEXT` 对象块检查重复和必要断言；不同对象块重复相同 ID 保持合法。
- 修复 R3-05：`PATGEOMVERIFY` 的 Core Console 崩溃边界被定位到读取 `acmgd Application` 的版本 helper；删除该引用和 `GetAutoCadVersion()`，报告不再在 Core Console 中加载/调用完整 UI Application。
- R3-06 历史尝试（已由 R8 原生边框间隙方案替代）：真实 MLeader 设置 `MText/TextLocation` 后宿主会把末点吸附到文字附件点；四版 MLeader 创建器在文字状态最终化和模型空间插入后重新调用 `SetLastVertex`，并新增模拟宿主重算的 `HostTextAttachmentRecalc_DoesNotOverrideRetractedEndpoint` 回归；真实宿主仍需复测。
- 修复部分受限 Windows 环境拒绝 `File.Replace` 导致 2025 字典写回测试失败：2025 `DictWriter` 在保持临时文件与目标同卷的前提下增加 `File.Move(..., overwrite: true)` 兜底，2025 单测恢复 127/127。

- Fixed auto-export remaining inactive after a Word restart. The old document `AutoOpen` path and source-import harness did not prove global initialization; the Startup add-in now initializes the module-held `WithEvents` sink through `AutoExec` and releases it through `AutoExit`. A normal fresh `WINWORD.EXE` process on local 64-bit Word 16.0 created and parsed the expected JSON through an ordinary save without calling a test initializer or manual export.
- Replaced the risky Normal-template installer architecture. All five packages now install a byte-verified prebuilt `PatentMarker.dotm` into Word Startup without opening, editing, or saving `Normal.dotm`; upgrades and uninstalls preserve recoverable product backups and use an ownership manifest. Isolation fault injection verifies install/uninstall rollback, while the real-Startup run verifies unchanged hashes for Normal and unrelated templates.
- Fixed `vba-sync.ps1 -Check` returning success on drift and added a nonzero `sync-word-addin.ps1 -Check`; the static gate now fault-injects both drift classes and asserts nonzero, read-only checks, while build/package gates compare canonical VBA, add-in, installer, and uninstaller assets against every deployment.
- Fixed the formal panel regression being excluded by the broad `*test*.vbs` ignore rule. The file is explicitly unignored, Structure requires the complete Word L2/L4 workflow in a clean checkout, and the probe now checks the exact three no-argument public entry points instead of counting parameterized diagnostic procedures.
- Fixed a race in the installed-host probe: after attaching to Word COM it now waits, with a deadline, for the exact Startup template and an enabled hook, and reports the loaded template set on timeout instead of treating COM availability as completed startup.
- Fixed rebuilt DOTM packages that contained `vbaProject.bin` but omitted `vbaData.xml` and its relationship, leaving the template loaded while `AutoExec` never ran. The build now deterministically finalizes and verifies discovery metadata for exactly three public macros, and Structure, Static, and packaging enforce it.
- Fixed failed overwrites clearing an existing dictionary's Hidden/System and other attributes. VBA restores the exact original attributes on both success and failure; locked and read-only fault injection also asserts unchanged JSON and a cancelled Word save.
- Fixed a secondary ADODB stream-close error preventing cleanup of the current `.tmp-*` dictionary after a failed write. Cleanup now checks both stream states independently before deleting the uniquely named temporary file.
- Fixed Word shutdown creating a diagnostics-only foreign run ID after the VBA host had already cleared module state. Shutdown now reuses an existing session or stays silent, and L4 rejects any foreign run ID appended during process exit.
- Fixed regression VBS cleanup on failure paths; each script now closes and deletes only its own generated `.docm` files while retaining logs and JSON diagnostics.
- Fixed Word panel checkbox handling: MSForms checked values (`True/-1`) are no longer misread as numeric `1`, so “Auto-export on save” actually enables; the JSON visibility switch uses the same boolean-safe path. For multiple DWGs, enabling auto-export asks for a target when none has been selected, and later ordinary saves reuse it.

### Verification / tooling

- Added a release identity chain: `tools/ReleaseManifest`, `PatentMarker-release.txt` in all five deployment packages, `tools/verify-release-manifests.ps1`, and a PATDOCTOR check comparing the actually loaded DLL SHA-256/MVID/version with the package manifest. The existing deployment DLL bytes were not replaced.
- Added `tools/ManagedSemanticDiff` and REA-assisted evidence showing the current deployment DLLs differ semantically from the source baseline only at `NumberIdentity.Comparer`; this is a release-provenance observation, not host acceptance.
- Added candidate `PATGEOMVERIFY` with independent B0-B9/T1-T3 assertions, product-entity filtering, strict required-target semantics and `tools/verify-geometry.ps1`. RuntimeContract 2007 passed 51/51; 2010/2013/2015 passed 52/52 each; 2025 passed 127/127. The independent A01–A03 findings were fixed and re-probed; real AutoCAD/GUI validation remains pending.


***

## \[Unreleased] - 1.0.2 candidate (2026-09-05)

**修复参数化大括号越过端点轴线、呈反向/W 形的问题。**

**Fixed parameterized braces crossing the endpoint axis and appearing reversed/W-shaped.**

### 修复 / Fixes

- 真实 AutoCAD 截图确认当前部署 DLL 正在生成错误轮廓：中部尖点位于第三点一侧，但两段直干被放在端点轴线的另一侧，使实际跨度变成所选宽度的 `1.42×`。因此此前“现场仍加载旧 DLL”的判断被推翻。
- Rebuilt the shared geometry from the DrawingML/PowerPoint `rightBrace` definition: endpoints at one bounding edge, straight stems at half the selected width, center cusp at the selected width, and four quarter-ellipse transitions using 8.333% of the shorter side.
- 更正契约测试：左右/上下及旋转后的轮廓必须全部位于端点轴线与第三点之间；不再把“直干位于尖点反侧”当成正确行为。

### 兼容 / Compatibility

- 修复 Word 2010 打开面板时的“无效外部过程”：截图中的 `VERSION` / `Begin` / `OleObjectBlob` 出现在代码窗口，说明 `.frm` 被当成普通模块导入。5 份安装器现在检查导入结果的 type=3 和必需控件；若导入报错、类型错误或控件缺失，会删除坏组件，用 `VBComponents.Add(3)` + `Designer.Controls.Add` 重建 `PatentDictPanel`，再注入窗体代码并记录原始失败原因。安装前保留 `Normal.dotm` 临时备份，保存失败时恢复原模板；`.frm/.frx` 仍须在包内配对，根 VBA 与 5 套部署包已同步。
- Fixed the Word 2010 "invalid outside procedure" panel failure caused by importing `PatentDictPanel.frm` as a standard module. All five installers now validate the imported component as type 3 with the required controls; on an import error, wrong type, or missing controls they remove the bad component, rebuild `PatentDictPanel` with `VBComponents.Add(3)` and `Designer.Controls.Add`, inject the form code, and log the original failure. The installer keeps a temporary `Normal.dotm` backup and restores it if saving fails; `.frm/.frx` must still remain paired in the package, with the canonical VBA synchronized to all five deployments.

- 几何源码由五个 AutoCAD 版本共享，2007/2010/2013/2015/2025 部署 DLL 已同步重打包。大括号 Xrecord 参数格式未变；已有错误轮廓可通过 `PATBRACEEDIT` 重新输入原尺寸来重建，或直接删除后重画。
- 修复面板双击条目时无条件重复排队 `PATMARK` 的问题：请求改为按当前图纸保存并去重；已有 CAD 命令运行时延迟到空闲后再启动，运行中的 `PATMARK` 可在提示边界切换到最新请求。
- 修复 `PATMARK` 命令实例在异常、取消或空编号返回后残留状态的问题，五个版本的 Leader/MLeader 路径统一清理；部署 DLL 已同步更新。
- Fixed repeated palette double-clicks stacking asynchronous `PATMARK` commands: requests are now isolated per drawing, de-duplicated, and retried after AutoCAD becomes idle.
- PATMARK now clears its per-document command-instance state on cancellation, early return, and unhandled failure across all five Leader/MLeader editions.
- 修复 MLeader 标注在面板改号、删除全部标注时被漏掉的问题；冲突裁决现在有可见入口，Diff 对照保留 Removed 条目并在筛选后保留旧值与颜色。
- 修复 CI YAML/API 质量门与 2015 安装脚本误扫描 AutoCAD 2025 的版本号；发行 staging 现在排除日志、报告、LSP 和历史 DLL 备份。
- Fixed palette renumber/delete handling for Plan-F MLeaders; conflict arbitration now has a visible entry point, and filtered diff views preserve removed rows, old values, and status colors.
- Fixed CI YAML/API quality gates and the 2015 installer scanning AutoCAD 2025; release staging now excludes logs, reports, LSP fallbacks, and historical DLL backups.
- 修复 PATCHECK 结果跨图纸互相覆盖：现在按 AutoCAD 文档保存并在文档关闭时释放；Word 导出前 CAD 备份失败会中止覆盖并写入 `autoexport-error.txt`；新增 `sync-mleader-group.ps1` 自动同步四个 MLeader 版本组，2025 回归测试增至 117 项。
- PATCHECK results are now isolated by AutoCAD document and released when a document closes; CAD-backup failures abort Word overwrite and write `autoexport-error.txt`; `sync-mleader-group.ps1` automates the four-edition MLeader fork, and the 2025 regression suite is now 117 tests.
- PATCHECK 未标注编号查询与 `NumberIdentity` 保持大小写不敏感，避免 `1342A`/`1342a` 在面板高亮中出现口径不一致。
- PATCHECK unmarked-number lookup now follows the case-insensitive `NumberIdentity` rule, so `1342A` and `1342a` highlight consistently.
- 修复首次 Word 导出对不存在目标文件调用 `SetAttr` 的错误路径；Word COM 面板/导出/开关/标题与段落边界回归均通过，且非活动图纸期间发生字典变更时重新激活会清理过期 PATCHECK 高亮。
- Fixed the first-export `SetAttr` failure path; Word COM panel/export/toggle/caption and marking-boundary smoke checks pass, and reactivating a drawing whose dictionary changed while inactive now clears stale PATCHECK highlights.
- 新增 8 份脱敏 VBA/C# 对比语料与受跟踪的 `generate-vba-corpus.vbs`，干净检出不再因缺少本机语料而跳过跨语言解析对比。
- Added eight sanitized VBA/C# parity fixtures and a tracked `generate-vba-corpus.vbs`, so clean checkouts no longer silently skip the cross-language parser comparison.
- Word 导出现在动态枚举 DWG：无 DWG/单 DWG 保持原有规则；同目录有多个 DWG 时，面板“手动导出字典”列出文件并要求明确选择，字典按所选 DWG 主名生成，后续自动保存复用本次文档选择；未选择时安全拒绝写入并记录 `autoexport-error.txt`。新增回归覆盖目标选择与自动保存复用，并通过本机 Word COM 验证。
- Word export now enumerates DWGs dynamically: the no-DWG and single-DWG rules remain unchanged; when multiple DWGs share the folder, the panel's manual export lists them and requires an explicit target, writes the dictionary under the selected DWG base name, and lets later auto-saves reuse that selection for the current document. Before a selection, export fails closed with `autoexport-error.txt`; regression coverage verifies selection and reuse on local Word COM.
- `JsonWriter.WriteToFile` now writes a same-directory temporary UTF-8 file and replaces the destination with a Unicode same-volume rename; failed replacement leaves the previous dictionary intact and propagates failure to `AutoExport`. The 2025 installer registers every detected R25.0/R25.1/R26.0 profile instead of stopping at the first release, covering side-by-side hosts.
- 五版安装与卸载脚本现在合并 HKCU/HKLM 并处理支持范围内检测到的全部配置，不再在第一个版本处停止；2010 的 HKLM 与 Support/acad.lsp 兜底会针对每个配置尝试，卸载时同步清理生成的 acad.lsp 片段，重复配置会去重。
- All five installers and uninstallers now merge HKCU/HKLM profile lists and process every detected supported profile instead of stopping at the first release; the 2010 HKLM and Support/acad.lsp fallbacks are attempted for each profile, generated acad.lsp blocks are removed on uninstall, and duplicate profiles are de-duplicated.
- 修复 `PATBRACEEDIT` 尺寸模式在真实 AutoCAD 中抛出 `eDegenerateGeometry` 的问题：原实现先把 Polyline 顶点删到 0 个，现改为原位更新并保持有效顶点数；四版契约模拟与 AutoCAD 2026 Core Console 尺寸编辑回放均通过。
- Fixed `PATBRACEEDIT` size-mode `eDegenerateGeometry`: the old replacement emptied the Polyline before rebuilding it; geometry is now updated in place while preserving a valid vertex list, covered by four simulated editions and an AutoCAD 2026 Core Console size-edit replay.

***

## \[1.0.1] - 2026-09-02

**Word 工具面板 UI 优化 + 导出状态反馈。**

**Word tool panel UI redesign + export status feedback.**

### 变更 / Changes

- **面板整体放大、字号加大** / **Larger panel & fonts**：窗体扩至 300×178 磅，字体统一为微软雅黑（按钮 14pt 加粗、复选框 11pt、状态行 10pt），蓝色主按钮（RGB 0,120,215），整体更清晰、更简洁、更美观。

- **导出状态反馈** / **Export status feedback**：新增底部状态行，点击"手动导出字典"后实时反馈结果（成功：绿色"√ 已导出 HH:MM:SS"；失败：红色"× 导出失败（文档未保存？）"），解决此前点击后无任何提示的问题。

- **坐标单位根治** / **Coordinate-unit fix**：所有控件布局在 `UserForm_Initialize` 内以磅（points）为单位显式设置，不再依赖 `.frx` 设计数据（该二进制由程序生成、坐标曾误用 twip 导致控件画出窗体的"小空框"），并改用 Word 设计器重新生成 `.frx` 消除手工编辑导致的控件残影。已通过 Word 实机（导入重放 + 运行时属性查询 + 截屏像素分析）验证按钮带、文字、状态行均正常显示。

### 修复 / Fixes

- 修复由手工修改 `.frx` 二进制引起的左上角"幽灵文字"残影（用 Word 设计器重新生成权威 `.frm`/`.frx`）。

- Fixed the stray "ghost text" artifact in the top-left corner caused by hand-editing the `.frx` binary; regenerated the canonical `.frm`/`.frx` through the Word form designer.

### 兼容 / Compatibility

- 已同步 5 套部署包 + 2007-v2（`PatentDictPanel.frm`/`.frx` 哈希一致，`build.ps1 -Static` VBA 跨包校验通过）。用户重新运行 `install-vba.vbs`（或手动重导入 VBA）即可获得本版面板。

***

## \[1.0.0] - 2026-08-18

**首个正式版本。** 首个对外稳定发布，覆盖 AutoCAD 2007—2026+，Word 说明书 → 附图标记字典 → CAD 一键标注的全流程闭环。

**First official release.** Initial stable public release covering AutoCAD 2007–2026+, with a full closed loop from Word specs → reference-numeral dictionary → one-click CAD annotation.

### 功能总览 / Feature overview

- **Word 端自动导出** / **Word-side auto export**：Word 保存时自动提取附图标记，生成 `.dict.json`（1.0.0 起为隐藏+系统属性文件，资源管理器默认不可见；文件夹拷贝/共享不受影响）。

- **CAD 引线标注** / **CAD leader annotation**：BZM 一键创建标准引线标注，支持样条/直线、箭头开关与尺寸调节、三点/无限点模式。

- **字典双向同步与比对** / **Dictionary two-way sync & diff**：字典变更自动高亮新增/删除/编号变/名称变；CAD 端支持直接编辑、粘贴识别、冲突裁决。

- **漏标检测与对齐** / **Unmarked check & align**：BZC 报告"字典有·图纸未标注"清单；BZA 基于选择集的线/框对齐，空间不足时自动延伸。

- **参数化矢量大括号** / **Parameterized vector brace**：Brace 三点创建、控制点或尺寸调整。

- **自检诊断** / **Self-check diagnostics**：BZD 一键生成插件状态与最近错误报告。

- **多版本适配** / **Multi-edition support**：5 个版本覆盖 AutoCAD 2007—2026+（版本矩阵见根 `README.md`）。

### 修复 / Fixes

- **Word 工具面板空白小框**：`PatentDictPanel.frm` 配套的 `.frx` 设计数据由程序生成，控件坐标误用了 twip 量级数值（如 `Width=3000`），而 MSForms 实际单位为磅（points），所有控件被排到客户区之外——打开面板只显示一个空的小边框。修复：`UserForm_Initialize` 中以磅为单位显式设置窗体与控件布局（不依赖 `.frx` 设计数据），并把窗体标题从 "UserForm1" 改为"专利标注字典工具"。已通过 Word 实机（重放导入 + 运行时属性查询 + 屏幕像素分析）验证按钮与复选框正常显示。

- **Word tool panel rendered as an empty frame**: the generated `.frx` design blob stored twip-scale control coordinates (e.g. `Width=3000`) while MSForms expects points, pushing every control outside the client area - the panel showed up as an empty little frame. Fixed by setting the form and control layout explicitly in points inside `UserForm_Initialize` (independent of `.frx` design data), and the form caption is now "专利标注字典工具" instead of "UserForm1". Verified on a live Word instance via runtime property queries and screen-pixel analysis.

### 里程碑时间线 / Milestone timeline (pre-1.0.0, for reference)

| 里程碑 / Milestone | 日期 / Date       | 关键内容 / Key content                                      |
| --------------- | --------------- | ------------------------------------------------------- |
| M5 (v5.2–5.3)   | 2026-08-18      | 引线末端与文字间距、字典文件隐藏化+孤儿自动清理                                |
| M4 (v4.9–5.1)   | 2026-08-15/16   | 面板单一入口、PATCHECK 漏标检测、PATALIGN v2、MLeader F 方案、2026 实机测试 |
| M3 (v4.5–4.8)   | 2026-08-15      | PATDOCTOR 诊断、共享层收敛、五套部署包重打包                             |
| M2 (v4.0–4.1)   | 2026-08-06/11   | CAD 端字典编辑闭环、矢量大括号                                       |
| M1 (v2.0–3.2)   | 2026-07 至 08-04 | 2007 版完成、多版本适配、多格式识别                                    |

<!-- Compare / 比较： `1.0.0` 是首个已发布版本，无早期可比版本。 -->
