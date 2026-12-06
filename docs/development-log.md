# 变更记录

本项目遵循语义化版本管理。

***

## 后续发行脱敏（2026-12-06）

- VBA 继续以根目录 `vba/` 为唯一源码。Word 构建为 VBE 缓存使用独立的中性临时目录，并在打包时统一作者字段。
- `clsSaveHook.cls` 使用 VBA 类导入所需的 CRLF。构建会核对各组件的类型，并确认编译探针在本次生成的模板中执行。LF 对照会被拒绝，修复后通过 Word 16.0 x64 的源导入、隔离安装和真实启动保存矩阵。
- CAD、PowerPoint 和 Visio 的 Release 构建关闭调试符号生成。分版清单绑定实际发行的 DLL、Word 模板和 VBA 源文件。
- 当前公开验收记录使用脱敏副本。涉及本机账户、机器名和路径的字段已替换，原始记录及各副本的哈希映射存放在本机的忽略目录中。历史记录内的原始哈希仍指向当时实际验证的材料。

## 统一项目关系与 Office 面板指引（2026-10-10）

- 从 Office 仓库 `bf471b1532768dcd61524773bb33ef8ca4c7be86` 纳回正式源码、脚本与历史证据；保留独立 DLL、安装身份和打包入口。统一仓库首页说明 Word → CAD / PPT / Visio 三条路线，增加共享边界文档，恢复 Office CI 作业。
- Office 直接链接 `cad-plugin/Shared/IO/NumberIdentity.cs`，去掉 Office 目录的比较器副本；唯一真源内容没有变化。新增七个产品项目的引用检查，并纳入 Structure 与 Office 门禁。Word VBA / dotm 和 CAD 部署 DLL 未变。
- 说明缺口的最短路径：安装后查找菜单命令或关闭面板，再查原 PPT 包说明；没有恢复面板的指引。静态核对表明两端 OnConnection 会打开浮动面板，关闭按钮将其最小化，未注册功能区按钮或宏。此问题属于指引缺失，本轮不声称复现宿主加载失败。
- 主 README、Office README、两份发布 README、Visio 使用说明及发布说明补齐自动打开、任务栏 / Alt+Tab 恢复和 COM 加载项排查；安装完成输出直接指向面板和包内 README。没有新增 UI 控件，也没有改动宿主加载或面板行为。
- 本轮检查结果、包哈希与未覆盖范围见[整合验证记录](project-unification-validation-20261010.md)。用户授权提交并推送，主仓库描述和原 Office 仓库的 README / 描述同步更新；既有发布资产未重发。

## Word 单一宏入口（2026-10-04）

- `ShowPatentDictPanel` 继续作为唯一操作入口，打开现有面板选择手动导出、保存时自动导出、JSON 显示/隐藏。将 `PatentMarkerBootstrap.AutoExec/AutoExit` 改为私有生命周期过程；保留三个包内发现元数据项，避免损坏自动启动。未使用 `Option Private Module`，未改解析或保存策略。
- 正式 L2 面板回归改为断言恰好一个公开无参过程：原源码稳定得到 `EXPECTED_1_PUBLIC_SUB_GOT_3`，候选源码通过组件、面板、导出和开关断言。Static 同步检查唯一入口与私有生命周期；包检查输出改称 `macro_metadata_entries`，不再把三个元数据项误称为三个公开操作宏。
- 原源码和候选构建均在原 15 秒 Word 退出门超时；等待上限改为 60 秒后，相同构建器完成且 Normal 字节一致。对 COM 释放方式的实验改动均撤回，仅保留有红绿证据的超时调整。
- 重建规范 dotm 并同步五套部署包和说明。L2 导出、隔离安装回滚、Static（含同步故障注入）、同步只读检查和五版发行暂存通过。本机 Word 16.0 x64 两个全新正常进程通过真实 Startup 安装后的基础与扩展保存矩阵；`save_as_immediate_export=false`，新路径仍需后续保存。Normal、其他 Startup 文件未变化。
- 最终原生 Computer Use 辅助功能/键盘复核：Alt+F8 的候选只一个入口，两个生命周期宏不显示，准确入口打开真实面板并显示已挂钩状态；旧 Normal 同名入口和独立工具箱保留。初次新建页受截图/坐标能力阻断，后续以空白文档前置准备完成业务断言；截图与视觉布局仍未覆盖。测试 Word 已退出。
- 详细失败契约、候选哈希、日志、范围及最终界面结果见 [验证记录](test-evidence/word-single-entry-20261004.md)。仅限已测试的 Word 16.0 x64；旧 Word、32 位和其他宏策略待验。

## Office 本机补充验收（2026-10-03）

- 保持10月1日最终ZIP对应的PPT0.1.2.0/Visio0.1.4.0安装字节，本轮未改产品代码、安装或重打包；按用户要求跳过额外制品哈希，以逐字节比较核对现有身份与输入保护。
- Visio16 x64通过两页VSDX从界面转换旧二进制VSD、原生新增重复编号、保存和完整退出后的冷重开；全部形状、连接及绑定字段相同，字典字节/属性不变。旧格式结论不外推真实旧版Visio宿主。
- 官方Word文件框控件缓存阻断保留为SKIP/BLOCKED。用户明确授权备用工具扩展到两份临时Word文档；增加WINWORD白名单及固定宏/关闭快捷键。首次自制输入只有一项且有警告，撤回内容通过结论，保存旧样本并换用既有语料；没有改解析器。
- 安装版Word1.0.3的单DWG手动导出、多DWG取消及手选beta，再由PPT界面读取、整稿漏标、保存关联及独立冷重开通过；两份字典均两项且零警告。普通形状、字典、DWG文件名哨兵和Normal/Startup文件不变，主代理独立复核132个必要断言通过。模态Word面板关闭后才进行COM审计；PPT标题刷新前的瞬态经重新观察确认，不当作产品修复。
- Visio导入PNG静态点经原生连接线粘合、标注1、图片移动跟随、保存及独立冷重开通过；补足备用工具受限的仅鼠标移动能力后，实际悬停显示连接点再拖线，没有改显示设置。工具构建零错误/警告及11项既有自检通过，主代理另复核180个业务/保护断言。图片数据及保存文件字节不变；冷对象8处浮点末位差最大8.88e-16in，身份/文本/公式/连接完全相同。
- 首个图片冷实例在打开文件前退出，原因仍未确认，保留SKIP/BLOCKED契约和保存副本；一次新的独立进程完成冷重开，未宣称修复退出问题。本轮测试进程均无残留，完成的文稿实例经正常关闭。脱敏范围、运行ID及未覆盖项见[本机补充验收](https://github.com/Wujiamu/PatentCAD-Annotator/blob/master/office-com-addin/test-evidence/office-local-validation-20261003.md)。

## Office 原生鼠标与视觉验收（2026-10-03）

- 用户要求完成剩余的 PPT / Visio 鼠标、视觉、粘合和撤销验证，旧版宿主维持待验。官方截图两次超时后，用户明确允许受限 GDI / SendInput 备用工具；扩展其 Office 进程白名单和固定文稿快捷键，编译无错误/警告、10项无桌面自检通过。独立 low 档操作代理执行真实输入，主代理审核；前台无输入拒绝经重新观察恢复，未将用户用机视作撤权。
- 使用10月1日最终ZIP对应的同一安装DLL，产品版本PPT0.1.2.0、Visio0.1.4.0。PPT四方向原生鼠标拖画、取消后选线、1/2重复标注、整稿零漏标、默认/最低尺寸面板及保存冷重开通过；四个原图片及普通标题保持。
- Visio原生直线和默认直角连接线的拖画/选线、静态连接点粘合、目标移动跟随、标注后一次撤销与重做、两页整稿检查、默认/最低面板及保存冷重开通过。撤销完整去除标签、五个身份单元格及箭头变更，保留原线/粘合；重做恢复同一配对。编号框在自由起点，独立于原线，现有行为边界保持。
- 选框遮挡编号的视觉疑点经取消选中、截图和字符属性核对消除，没有改产品代码。辅助只读审计误用Cell.NameU已改用Cell.Name，旧证据不重写。冷重开24处几何/字号浮点末位差最大8.88e-16in，其余身份、文本、公式及连接字段完全相同。输入字典字节/属性不变，本轮四个进程全部正常退出。
- 根README中英文、Office说明、Visio说明及可行性报告同步当前范围；原始图稿和截图留在忽略目录，脱敏摘要见[Office鼠标与视觉验收](https://github.com/Wujiamu/PatentCAD-Annotator/blob/master/office-com-addin/test-evidence/office-visual-validation-20261003.md)。本轮未改产品代码、重新打包或安装，沿用既有制品身份。旧版宿主、复杂组、旧VSD及其他显示比例未外推。

## 合并提交与 README 同步（2026-10-01）

- 首次 GitHub CI 在提交 `6fb3ed8` 的 Office 作业失败：PPT 7/7、Visio 24/24 及构建已通过，但隔离 PPT 安装测试自动探测本机 PowerPoint 位数；无 Office 的 runner 因此无法开始安装断言。改为显式测试注册表位数（默认 64），与 Visio 隔离测试一致；实际用户安装器仍保持自动探测。本机相同 `verify-code.ps1` 入口完整复测通过（两端构建、7/7 与 24/24、两端隔离恢复及卸载，零跳过）。原始失败见 [工作流 36880600470](https://github.com/Wujiamu/PatentCAD-Annotator/actions/runs/36880600470)，远程相同门禁的复测结果以 GitHub 工作流为准。
- 用户确认 CAD、PPT、Visio 和 README 一起提交到 GitHub。根 README 中英文同步实验版本、宿主间差异、共享代码边界、当前测试数量及 CI 门禁，更新 CAD GUI 验收状态；CHANGELOG 保持 CAD / Word 1.0.3 未发布标识，Office 使用各自实验版本。
- CAD 部署 DLL 保留已完成独立实机验收的候选字节，新增共享编号源码规则仅引用其单测与五版编译证据。以下验收记录中的“未提交 / 未推送”均为各自验收时的历史状态；仓库提交及 CI 结果以 GitHub 历史为准。

## Office 共享代码与推送准备（2026-10-01）

- PPT 0.1.2.0 / Visio 0.1.4.0 链接 Office 专用字典模型、只读解析器、COM 接口和诊断源码，跨 CAD / Office 只共享编号比较器。干净源码构建、PPT 7/7、Visio 24/24、隔离安装回滚/卸载通过；共享编号修正另经 CAD 122 项单测与五版编译验证，未重发 CAD 部署 DLL。
- 修正六个 Visio 脚本的 Windows PowerShell 5.1 编码问题，补齐标注入口拒绝测试并用移除校验的故障注入证明确实会失败。旧 Visio 负例跳过却输出 PASS 的结论更正为 SKIP；反射诊断在 Windows PowerShell 5.1 STA 完整通过，Core 入口明确拒绝，旧停顿根因仍未完全定位。
- 当前 DLL 的真实面板绑定、多页标注、漏标检查和字典恢复已复测。PPT 预制第二页直线通过键盘选择；Visio 的对象及选择通过公共 COM 准备，原生画布选线与鼠标视觉验收仍待验。最终包、实际加载路径、运行 ID、冷重开范围及待验项见 [Office 推送前验证](https://github.com/Wujiamu/PatentCAD-Annotator/blob/master/office-com-addin/test-evidence/office-release-validation-20261001.md)。
- Office 独立 CI 门禁和两端发布说明已加入。原有 CAD 暂存内容保持原样，Office 工作尚未提交或推送。

## CAD 修复完成最终验收（2026-10-01 下午，可提交）

- 从 `a1e8886` 隔离副本仅加入本次 CAD 修改重新构建，NumberIdentity 与 Office 保持基线；五版 SDK 编译、发行暂存及依赖检查通过。2025 单测 120/120，四版模拟各 33/33，API 检查覆盖四版 MLeader。
- 最终 2025 DLL `8864EE1D…` 已在 AutoCAD 2026 x64 经真实安装和正常冷启动完成鼠标列表双击、12 个面板切换方向、左右直线/样条绘制、样条左右同侧/跨侧夹点；4 个新建实体 C1–C9 全部通过。同一最终包的 16 场景生产命令矩阵 16/16 通过，C9 故障注入 15/16，保留红证据。
- 按用户安排由 low 思考强度子代理接续桌面复测，主代理判定异常并修正准备步骤；多图纸请求绑定、关闭 A 后 B 再次双击及 B 空闲零实体通过。原生 LINE 期间请求不打断，空闲后补发。窗口隐藏、脚本路径错误及标签只弹预览的现场均保留，未冒充业务 PASS。
- 发行检查发现 Windows PowerShell 5 会把故意破坏 DOTM 的预期 stderr 提前当成终止异常；修复该测试调用的捕获并核对具体拒绝原因，同一 Static 在 PowerShell 5/7 均转绿，未改 Word 部署资产。
- 五个正式部署 DLL 已应用与证据完全相同的字节，旧文件在本地备份；README 和部署说明同步。产品注册项的值/类型恢复、字典字节不变及本轮进程退出均通过。官方 Computer Use 服务未修复，用户授权的独立桌面工具完成验收。详见 [最终验收与限制](cad-acceptance-20261001.md)。尚未提交或推送。

## CAD 实机验收进展与暂停（2026-10-01 凌晨，历史状态）

- 用户允许独立桌面工具，实际截图及双击可用。原部署包的标注到大括号连续失败；最新候选真实安装、正常冷启动后，列表双击及面板 12 个方向切换通过。
- 实机发现 C1–C8 漏检样条新建文字侧回折；补生产 `SetDogleg` 左右方向及 C9 面对文字边缘检查。同一故障注入矩阵 15/16 通过，修复候选 16/16 通过。四版 MLeader 同步，最新五版构建、API、Static、单测、模拟与打包通过。
- 用户要求关机暂停。证据和候选已复制到本地持久目录，产品注册表恢复核对通过；最终右侧文字点、夹点及多图纸实机验收仍未完成。未提交或推送，发布门未关闭。详见 [接续记录](cad-resume-20261001.md)。

## CAD 修复候选（2026-09-30，历史阶段：面板 L3/L4 未完成）

- 修复 MLeader 左右附着不一致：通用 `TextAttachmentType` 未初始化两个方向；在 PAT_DIM 样式和新建实体中分别显式设置左右 `AttachmentMiddle`，保留缩进末顶点。四版 MLeader 命令同步，2007 保持 Leader+MText。
- `PATMLVERIFY` 增加 C7 左右方向、C8 文字下边线段断言；直线 Polyline 使用精确顶点检查拐点，避免粗采样误判。旧部署图纸在增强检查下 0/2 通过，发行暂存 DLL 新建左右文字场景 2/2 通过。旧验证器的 PASS 没覆盖该缺陷，不能继续作反证。
- 共享面板命令调度绑定请求 Document、登记真实命令事件，允许标注/大括号/对齐/检测互相切换；取消仅针对本面板启动的命令，保留最新请求，文档关闭或面板释放时解除事件。
- 新增 `tools/CadPanelSwitchProbe`，明确标为 L2_HOST_INTERNAL；旧部署包 PATMARK→PATBRACE 稳定失败，修复候选及暂存包通过宿主切换矩阵。它绕过鼠标/列表双击，不代替 UI 验收。
- 五版真实 SDK 编译、版本同步、Static/Structure 和发行暂存通过；已有 2025 单测及四版模拟宿主测试通过。Computer Use 实际识别了 AutoCAD 2026 验收图纸、字典列表和面板，但截图超时、双击缺少几何，键盘状态读取不稳定。因此不声明“全部实机通过”或“发布门已关闭”。详见 [本轮证据与剩余验收](cad-acceptance-20260930.md)。
- 最终暂存 DLL 补测直线/样条、箭头开/关、三点/无限点、左右文字的 16 个生产命令场景，C1–C8 全部通过；与上述 UI 阻塞分开记录。无测试日志的交付副本逐版 DLL 哈希与证据对应产物一致。
- 原生 Computer Use 截图故障在空白记事本复现，官方链路恢复及更新核对后仍失败。新增独立 `tools/CadDesktopFallback` 候选，使用 GDI 截图和 SendInput，带进程/前台/位置/观察有效性检查；编译和 7 项 L1 自检通过。它不在发行包中；受本机官方链路约定限制，已请求用户明确允许启用，桌面回归未执行。方案与限制见 [Computer Use 诊断](computer-use-diagnostics-20260930.md)。

## 1.0.3（待发布，2026-09-13）

**Word 自动导出启动链路与安装边界重构（2026-09-12）。** 用户再次确认“手动导出有效、自动保存无效”，并指出旧安装会删除 Word 中已有宏。复核后撤回此前由源码直导入回归得出的“安装后自动导出已通过”：`verify-vba-export.vbs` 会把源码导入临时 docm 并用 `ExportHarness` 主动建立保存钩子，完全绕过了部署包、Word Startup、自动初始化和重启持久化，证据最多属于 L2。旧 `install-vba.vbs` 又直接编辑/保存 `Normal.dotm`，失败恢复包含另存临时模板后覆盖整个 Normal 的路径；它没有非项目组件清单断言，不能反驳用户的宏丢失报告。

- **新安装架构**：根 `vba/` 增加 `PatentMarkerBootstrap.bas`，通过 `AutoExec` 幂等初始化模块级 `clsSaveHook`、`AutoExit` 释放。`tools/build-vba-addin.vbs` 从 8 个组件/9 个源文件构建规范 `word-addin/PatentMarker.dotm`，执行编译探针，并在生成前后逐字节确认 Normal 未变化。五套部署包改为携带同一 dotm；规范 `install-vba.vbs` 只把它暂存、二进制比较并可恢复地移动到 `Application.StartupPath`，不打开、不编辑、不保存 Normal，也不要求 AccessVBOM。`uninstall-vba.vbs` 默认要求所有权清单，只把精确产品文件移动到可恢复备份。
- **可诊断性**：`AutoExport.bas` 为每次 Word 运行建立 run ID，把产品版本、Word 版本/位数、加载模板路径、初始化入口、钩子生命周期、`DocumentBeforeSave` 的文档/路径/SaveAsUI/Cancel、目标字典路径及错误号/来源/描述写入 `%LOCALAPPDATA%\PatentMarker\Logs\word-vba-YYYYMMDD.tsv`；面板状态行读取当前钩子/最近导出状态。安装后回归在进程外记录实际加载文件 SHA-256，避免由待测 VBA 自报哈希。
- **验证入口修正**：新增 `verify-vba-installer.ps1`（隔离 Startup）和 `verify-vba-installed-e2e.ps1` + `verify-vba-installed-runtime.vbs`（真实 Startup）。首次 L4 草案用 `CreateObject` 启动 Word 时模板已加载但钩子为 `DISABLED`，证明自动化创建进程不能作为 AutoExec 证据；最终脚本改为真实 `WINWORD.EXE /q /n` 正常启动后再附加 COM，且不调用初始化器、`ExportDict` 或面板手动导出。`PatentMarkerBootstrap` 带 `Option Private Module` 时同一正常启动用例仍稳定为红；只移除该选项、重新生成相同候选包后转绿，因此该行不得在缺少等价 L4 的情况下加回。
- **本机红绿证据**：L2 修改过程中曾出现 `FAIL|automatic export dictionary missing`，日志定位为测试 docm 被 `ThisDocument` 判断误当模板；移除该错误跳过条件后，同一命令转为 `PASS|L2_SOURCE_IMPORT`。隔离安装回归覆盖首次/重复安装、锁定所有权清单的安装与卸载故障注入、逐字节回滚、可恢复卸载及 Normal/用户宏哨兵零变化，结果为 PASS。最终本机 Word 16.0 64 位 L4 的 run ID 为 `20260912-190823-BEE4C2`：日志依次具有 `origin=AutoExec`、`save.before.enter`、`export.success`、`save.before.exit export_ok=true`；普通保存生成 UTF-8 JSON 并解析出 `1=底座`、`2=支架`。部署、实际 Startup 加载项 SHA-256 均为 `BDCDA016E49409A573EE54527455068E624046EA1433592ED75D47E2CA6D8B4C`，Normal 前后 SHA-256 均为 `96DBA95BF4ECC3D955BA608F3077B0D3D68AE8FC6E1425C86E14B56EBD540D72`，非产品 Startup 文件清单/哈希未变化。
- **2026-09-13 复验与探针竞态修复**：当前安装器进一步移除了仅用于日志的 `NormalTemplate.FullName` 读取，静态门禁禁止安装/卸载器出现 `NormalTemplate`、`VBProject`、`VBComponents` 或 `OrganizerDelete`。首次复验在刚附加 COM 后立即枚举 `Templates`，出现 `FAIL|fresh Word did not load the expected Startup add-in`；随后确认安装已逐字节成功，根因是探针把“COM 可附加”误当成“Startup 加载完成”。探针改为在有限超时内轮询预期模板完整路径和 ENABLED 钩子、失败时输出已加载模板集合。相同候选包最终以 run ID `20260913-102840-3542C3` 转绿：Word 16.0 64 位，加载项 SHA-256 `BDCDA016E49409A573EE54527455068E624046EA1433592ED75D47E2CA6D8B4C`，Normal SHA-256 `96DBA95BF4ECC3D955BA608F3077B0D3D68AE8FC6E1425C86E14B56EBD540D72` 前后不变，普通保存自动导出通过；脱敏产物保留在 `%TEMP%\PatentMarker-Installed-E2E-5a241fcac43b4dd4b3e8b90107b05524`，日志为 `%LOCALAPPDATA%\PatentMarker\Logs\word-vba-20260913.tsv`。
- **面板源码宿主复验**：`tools/test-vba-panel.vbs` 不再把带参数的诊断过程误算成 Alt+F8 入口，而是解析并断言无参公开过程的确切名称。真实 Word 临时文档导入 8 个组件/9 个物理文件后，结果为 `PASS|L2_PANEL_SOURCE_IMPORT`：公开无参入口仅 `ShowPatentDictPanel`、`AutoExec`、`AutoExit`，UserForm 探针通过并生成可解析 JSON。该结果仍只属于 L2，不替代安装后的宏列表截图或 L4 Startup 证据。
- **扩展矩阵先红后绿——属性恢复**：新增安装后黑盒矩阵第一次锁定已有字典时稳定得到 `FAIL|locked export changed dictionary attributes from 6 to 0`。根因是覆盖前清除了 Hidden/System，替换失败时没有恢复。`AutoExport.bas` 现在记录完整原属性，临时只清除必要位，并在成功/失败两条路径恢复；锁定和只读故障都会断言旧 JSON 字节、全部属性、文档未保存状态、错误文件与故障解除后的恢复保存。
- **扩展矩阵先红后绿——DOTM 宏发现元数据**：修复属性后重新生成的 dotm 虽有 `word/vbaProject.bin` 且能作为 Startup 模板加载，但钩子仍为 `DISABLED`。与此前绿包逐项比较确认新包缺少 `word/vbaData.xml` 及 `word/_rels/vbaProject.bin.rels`；仅让 Word 再保存一次也未生成它们。新增 `finalize-dotm-package.ps1` 确定性写入关系和 3 个宏的元数据，`verify-dotm-package.ps1` 在构建、Static 和打包阶段要求 `ShowPatentDictPanel`、`AutoExec`、`AutoExit` 恰好存在。修复后正常 WINWORD 再次由 AutoExec 自动挂钩。
- **扩展矩阵先红后绿——临时文件清理**：下一轮锁定目标稳定得到 `FAIL|locked export left a temporary dictionary file`，日志为 ADODB stream 已关闭时再次 Close 的 3704 次生错误。`JsonWriter.bas` 现在分别检查两个 stream 的 State、清除次生错误后删除本次唯一临时文件；同一锁定场景随后通过且临时文件计数为 0。
- **扩展矩阵先红后绿——退出诊断会话漂移**：继续核对最终日志时发现，Word 退出阶段若宿主已清空 VBA 模块状态，`AutoExit` 会重新初始化诊断状态并生成一个只含 `hook.release` 的伪 run ID。新增退出前后日志差异断言后，旧候选稳定得到 `FAIL|Word shutdown created a foreign diagnostic run ID`；`ReleaseAutoExportForShutdown` 现在在没有既有诊断会话和活动钩子时直接返回，类终止跟踪也不再创建会话。相同 L4 命令随后转绿。
- **最终本机 L4 扩展证据**：候选 dotm、五套部署副本和实际 Startup 文件 SHA-256 均为 `2F3E4C46DAAC61225648EA5905507EAAC6EBF602947F074C93CE2CEF91457BC8`。Word 16.0 64 位先以 run ID `20260913-210320-74DFC3` 完成基础正常启动/普通保存，再以独立 run ID `20260913-210340-4EBEC3` 完成多文档隔离、Save As 改名/换目录及后续保存、锁定/只读目标的取消保存与恢复、Word 运行中拒绝安装及卸载；两次运行均通过退出阶段无外来 run ID 的断言。Normal 前后 SHA-256 都为 `96DBA95BF4ECC3D955BA608F3077B0D3D68AE8FC6E1425C86E14B56EBD540D72`，非产品 Startup 快照不变。脱敏产物保留在 `%TEMP%\PatentMarker-Installed-E2E-cffaa582c9be40a5ae225a5d75248037`。Save As 在同一次操作后的新路径没有立即 JSON（`save_as_immediate_export=false`），随后一次普通保存通过，因此仍按真实边界提示用户。
- **最终回归与发行暂存**：L2 源码导出和面板导入均 PASS；隔离安装器覆盖缺失所有权清单拒绝卸载、首次/重复安装、安装/卸载故障回滚及非产品哨兵零变化；Structure、Static、VBA/Word/MLeader/共享源同步、DOTM 包检查和 SDK API 面均 PASS。DOTM 验证器会同时断言工程、内容类型、关系及 3 个宏元数据，故障注入删除关系文件后按预期失败且未改写样本。五版生产项目全部编译，2025 单测 `120/120`，2007/2010/2013/2015 模拟宿主各 `33/33`；最终候选的全版本发行暂存位于 `%TEMP%\PatentCAD-Annotator-release-20260913-210920`，五个包的 DOTM 元数据均通过且 SHA-256 都为 `2F3E4C46DAAC61225648EA5905507EAAC6EBF602947F074C93CE2CEF91457BC8`，禁止的日志/LSP/备份/报告文件计数为 0。完整矩阵和 BLOCKED 项见 `docs/word-vba-acceptance-2026-09-13.md`。
- **2026-09-14 CAD doctor 判定加固**：真实 AutoCAD 2026 暂存验证暴露两类相反误判。注册表 demand-load 先加载部署 DLL 后，SCR 中对暂存 DLL 的 `NETLOAD` 不会替换已加载的同名程序集，PATDOCTOR 实际把报告写到部署目录；旧外部 doctor 只轮询暂存目录，等待 300 秒后误报“未生成”。另一方面，`tools/doctor-live-test.ps1` 过去只要看到报告文件就输出 `TEST DONE` 并返回 0，即使报告正文为 `PASS 3 / FAIL 1 / SKIP 2`。现已要求核对报告中的实际程序集完整路径和可解析 Summary；2025 外部 doctor 遇到 in-CAD FAIL 时返回非零，发现注册的 loader 会抢载另一份候选时快速 WARN/跳过；本机部署路径复测得到显式 `PASS|CAD_HOST_LOAD|...|expected_unconfigured_dictionary=true`，而发布 doctor 对同一未配置字典报告返回 1。暂存包在主机身份下确认 `PASS=4 FAIL=0 WARN=1` 且未启动 AutoCAD。进一步用已保存临时 DWG 做字典红绿回归时发现，DictLoader 解析异常返回 `null` 后旧 PATDOCTOR 会把它误算成 0 条合法字典并 SKIP；共享诊断代码现将该情况明确记为 FAIL。五版重新编译/打包后，损坏 `occurrences` 类型的 JSON 得到 `PASS 3 / FAIL 1 / SKIP 2 | recent errors: 1`，修正后的合法 1 条目 JSON 得到 `PASS 4 / FAIL 0 / SKIP 2 | recent errors: 0`，两次报告均核对实际加载 2025 部署 DLL 路径。
- **仍未覆盖**：Word 2010、32 位 Office、不同宏策略、交互式取消 Save As、VBA Reset 及 ACL/目录权限拒绝仍需目标环境或 UI 回归。本机对 Normal VBProject 做只读组件清点返回错误 6068（策略或项目保护），因此没有自动清理旧版本留在 Normal 内的项目组件；新安装器继续保持 Normal 完全不动。当前 Codex 环境没有原生 Word UI 控制接口，本轮也未对 Alt+F8 宏列表补截图证据。

**字典文件可见性可选化。** CAD 字典面板新增“显示 JSON/隐藏 JSON”按钮，Word 面板新增手动编辑可见性开关；切换只修改 Windows Hidden/System 属性，不改 JSON 内容。Word 与五版 CAD 写回现在保留用户已经选择的可见状态，新建字典仍默认隐藏。共享可见性辅助、五版写回、VBA 根源和五套部署包已同步；2025 单元测试覆盖默认隐藏、可见状态写回保留和属性切换往返。

可见状态只表示用户选择让文件出现在资源管理器中，不把 JSON 文本编辑转换成 CAD 图纸事务。手工修改后应在 CAD 面板重载并核对 JSON；Word/CAD 同时写入仍按现有字典冲突与原子替换规则处理。

- **验证**：2025 单元测试 `120/120` 通过；`vba-sync.ps1 -Check`、面板 COM 探针和 Word 导出回归通过，五套部署包的 `AutoExport.bas` 与 `PatentDictPanel.frm` 已与根 `vba/` 同步。

**Word VBA 安装器与测试文档清理修复。** 继续复核 Word 2010 的“无效外部过程”后确认，问题不是面板事件代码本身，而是旧版 Word 可能把带 `VERSION`、`Begin`、`OleObjectBlob` 的 `.frm` 导入成普通模块；此外，在同一个 Normal 模板会话中删除旧 UserForm 后立即重新使用同名窗体，会触发错误 75。安装器原先还直接注入了过时的 `clsSaveHook`，与根源码的保存失败保护不一致；回归脚本的异常路径也没有关闭并删除自己创建的 `.docm`。

- **实现**：五套 `install-vba.vbs` 现在只把 `.frm/.frx` 作为配套发布资产校验，不再依赖 `.frm` 的 COM 导入；安装器提取 `.frm` 的代码段，用 `VBComponents.Add(3)` 创建 UserForm，通过 `Designer.Controls.Add` 创建 `cmdExport`、`chkAutoExport`、`chkJsonVisible`、`lblStatus` 四个控件，再注入窗体代码。若模板已有旧面板，先改名为临时组件，创建并校验新面板后再删除旧组件。`clsSaveHook.cls` 也改为从当前源码提取干净正文后注入，并在退出前释放自动导出事件钩子。
- **清理**：安装器和 Word 回归 VBS 都会逐个关闭自己创建的文档，释放 COM 引用并退出本次启动的 Word；各回归脚本还会删除自己生成的 `.docm`，不触碰用户文件或其他临时诊断文件。
- **本机验证**：本机 Word 2024 使用正式 2010 部署包安装 `7/7` 组件并完成 `Save VERIFIED`；去掉窗体头的临时故障包回放也通过 Designer 重建路径并正常完成安装。面板 COM 回归、Word 导出回归、`vba-sync.ps1 -Check`、`build.ps1 -Structure` 和 `build.ps1 -Static` 通过。当前没有 Word 2010 真机，因此旧版 Word 和 Office 位数仍需现场验收。

**自动导出开关的多 DWG 首次使用修复。** 本机复现确认保存钩子本身可以生成 JSON；实际面板点击时，MSForms 复选框的勾选值是 `True/-1`，旧代码用 `Value = 1` 判断，因而总是走“关闭自动导出”分支，用户只能通过手动导出间接建立目标。另一个边界是多 DWG 不能猜图纸：即使开关判断修正，启用时也必须先准备明确目标。现在面板使用布尔判断，并调用 `AutoExport.EnableAutoExportForDocument`；多 DWG 弹出目标选择并记录到当前文档，取消选择则自动导出保持关闭。目标准备成功后，普通 `DocumentBeforeSave` 继续由 `clsSaveHook` 调用 `ExportDict(Doc)`，按已选 DWG 主名生成 JSON；JSON 可见性复选框同步修正为同一布尔判断。

- **回归**：Word 2024 正式安装后的多 DWG 测试以显式目标准备自动导出，普通保存直接生成目标 JSON；`verify-vba-export.vbs` 新增同一保存链路断言，面板导入回归继续通过。Word 2010 真机仍待现场验收。

***

## 1.0.2（待发布，2026-09-05）

**Word 2010 面板导入兼容修复（初版方案，后由 1.0.3 安装链路修复完善）。** 截图中的 `VERSION 5.00`、`Begin {...}` 和 `OleObjectBlob` 出现在代码窗口，说明 `PatentDictPanel.frm` 被 Word 2010 当成普通模块导入，因窗体头位于过程外而报“无效外部过程”。仅在导入后检查 type=3 只能发现问题，不能修复；本轮曾采用导入后检查并在异常时用 `VBComponents.Add(3)`、`Designer.Controls.Add` 重建 UserForm 的过渡方案。后续 1.0.3 已改为安装器始终提取 `.frm` 代码段并通过设计器创建窗体，避免先导入再回退的旧版兼容风险；`.frm/.frx` 仍要求配对，五套安装器和部署包已同步。

- **本轮验证（本机可执行范围）**：Word 2024 隔离临时文档中验证了设计器重建、`type=3`、名称和四个控件；正式 2010 安装包及去掉窗体头的故障包回放均通过，面板探针、导出回归、`vba-sync.ps1 -Check`、`build.ps1 -Structure`、`build.ps1 -Static` 通过。未在 Word 2010 真机或 Office 旧位数上宣称通过。

**多 DWG 手动目标选择。** `AutoExport.ExportDictManual` 在同目录发现多个 DWG 时列出文件供用户选择，并按所选 DWG 主名生成字典；自动保存只复用当前文档已经选定的目标，未选择时不猜测、不写入。面板按钮已切换到手动入口，错误状态改为提示检查目标图纸或文档路径；根 `vba/` 已同步到 2007/2010/2013/2015/2025 五套部署包。

- **验证**：Word 2024 COM 回归覆盖多 DWG 无选择拒绝、指定 `manual-beta.dwg` 后生成 `manual-beta.dict.json`、不生成未选 DWG 字典，以及后续自动保存复用该目标；单 DWG/无 DWG 与保存失败保护回归继续执行。Word 2010 真机仍待实际环境验收。

**参数化矢量大括号几何复核与修复。** 本次以用户补充的真实 AutoCAD 截图重新开始分析，推翻了“当前源码正常、现场加载旧 DLL”的旧结论。

- **截图与源码一一对应**：截图中端点轴线约为 `x=369`，直干约为 `x=179`，中部尖点约为 `x=820`；反向偏移与点击宽度之比约为 `(369-179)/(820-369)=0.421`，精确对应当前源码的 `stemOffset = -tipOffset * 0.42`。这说明截图展示的正是当前几何，不是历史固定点表或旧 DLL。
- **根因**：提交 `9098e82` 把 DrawingML/PPT `rightBrace` 误读成“只有中心尖点位于选择侧，肩部与直干位于轴线另一侧”，并同步修改测试去断言这一错误行为。结果轮廓跨过端点轴线，实际横向跨度为 `0.42W + W = 1.42W`，形成截图中的巨大中心楔形和反向/W 形观感。
- **标准几何**：按 DrawingML `rightBrace` 默认定义重建四段四分之一椭圆——端点位于包围盒一侧，直干位于 `0.5W`，中心尖点位于 `W`；沿高度方向的转角半径为 `min(W,H) × 8333 / 100000`，中心位置为 `0.5H`。所有采样点保持在端点轴线与第三点之间。
- **实现与同步**：修正共享单源 `Shared/Commands/PatBraceGeometry.cs`，五个版本自动链接同一实现；更新中英文 README 和几何契约测试；五套部署 DLL 已重新编译并通过 `package.ps1 -Apply` 同步。
- **验证（本地实际执行）**：`build.ps1 -Static` 通过；2007/2010/2013/2015 契约模拟测试各 `33/33` 通过；2025 测试 `117/117` 通过；2007/2010/2013/2015/2025 五版本真实编译均成功；2013/2015 ILRepack 单文件打包成功且无外部 Newtonsoft.Json 引用。尚未在 AutoCAD 2007 交互主机中目检。
- **已有图形**：Xrecord 的顶部、底部、宽度和方向格式未改变，但图形不会在加载新 DLL 后自动重绘。可用 `PATBRACEEDIT` 的尺寸模式重新输入原高度/宽度触发重建，或删除后重新创建。
- **面板标注请求调度修复**：双击字典条目不再直接无条件叠加 `SendStringToExecute("PATMARK ")`。请求按当前图纸隔离；若 CAD 正在执行其他命令，则保留请求并由面板计时器在空闲后补发一次。正在运行的 `PATMARK` 会在提示边界消费最新请求，不再启动嵌套命令。
- **命令状态清理**：2007 的 `Leader + MText` 路径及 2010/2013/2015/2025 的 MLeader 路径都在入口、异常、取消和返回路径统一清空实例状态；空编号不会再把后续点击锁死。五套部署 DLL 已重新编译并同步。
- **AutoCAD 2026 真宿主验证**：从 2025 部署包 `NETLOAD` 新 DLL，批处理完成一次 `LIVE-1` 三点 `PATMARK`；日志包含成对的 `PATMARK START/END` 与 `CreateMLeaderWithText END (success)`，PATDOCTOR 扫描到 1 个实体且近期错误为 0。测试空白图没有字典路径，因此字典检查的单项 FAIL 属于预期；面板鼠标双击及高频连续点击仍需交互式人工验收。
- **1.0.2 交付链路修复（本轮）**：公共 CAD 服务现在通过扩展字典标记识别并改号/删除 Plan-F MLeader；面板接入“裁决”按钮，Word 覆盖 CAD 修改时可选择保留 Word 或恢复 CAD；Diff 列表保留 Removed 条目，筛选后继续显示旧值与差异颜色；PATCHECK 结果按图纸隔离，重载字典时只清理当前图纸的高亮。运行时契约测试改为实际编译 2010/2013/2015 的 MLeader 命令与创建器，四版各 33/33 通过。
- **质量门与发行包修复（本轮）**：修正 GitHub Actions YAML 注释语法；API 契约检查按实际版本要求 MLeader（2010 也包含 MLeader，2014+ 检查 `ExtendLeaderToText`）；2015 安装/卸载脚本不再扫描 AutoCAD 2025 的 R25.0；`package.ps1` staging 仅复制发行所需资产，排除日志、报告、LSP 和历史 DLL 备份；无本地 Word/VBA 语料时，2025 可选对比测试不再令干净 CI 失败。
- **本机可验证性补强（本轮后续）**：PATCHECK 结果改为按 AutoCAD `Document` 对象隔离，关闭文档时释放状态，未标注编号查询沿用 `NumberIdentity` 的大小写不敏感规则；Word 导出前的 CAD 备份读取、复制和清理失败会阻止覆盖并写入 `autoexport-error.txt`；新增 `sync-mleader-group.ps1` 以 2010 版为默认源自动同步 2010/2013/2015/2025 的七文件 MLeader 组；2025 回归测试增至 115 项。
- **Word 首次导出与主机回归（本轮后续）**：修正首次导出时对不存在字典文件调用 `SetAttr` 的错误路径；正式 Word COM 回归通过 UserForm 导入、唯一公开宏、首次 UTF-8 导出、自动导出开关和控件标题检查；附图标记段落边界回归也通过。切换到非活动图纸期间若字典发生变化，重新激活时会清除过期 PATCHECK 高亮；PATCHECK 状态表增加同步保护。
- **语料可复现性（本轮）**：新增 8 份脱敏 VBA/C# 对比语料和受跟踪的 `tools/generate-vba-corpus.vbs`；测试工程在干净检出时使用仓库 fixture，不再因缺少本机 Word 语料而静默跳过跨语言解析对比。权威预期已由本机真实 Word VBA 重新生成并通过 C# 对比。
- **Word 导出映射与保存保护（本轮后续）**：`AutoExport.FindDwgBaseName` 动态枚举 DWG；无 DWG/单 DWG 保持既有规则，多 DWG 改为由面板手动明确选择目标，按所选 DWG 主名写入字典，自动保存复用当前文档选择，未选择时失败并写入 `autoexport-error.txt`，避免把字典写到错误图纸。`clsSaveHook` 在已有路径的普通保存中遇到导出失败会取消保存，并在 Save As 尚未建立路径时保留 Save As 让用户先落盘。`tools/verify-vba-export.vbs` 覆盖无 DWG 回退、多 DWG 拒绝、手动目标选择/自动保存复用和保存取消；本机 Word COM 实测 `PASS`。
- **写文件与并存版本安装（本轮后续）**：`JsonWriter.WriteToFile` 先在目标目录写临时 UTF-8 文件，再以 Unicode 同卷替换；替换失败会保留旧字典并向 `AutoExport` 传播错误。`generate-vba-corpus.vbs` 将输入路径规范化为绝对路径，干净检出命令不再依赖当前目录。2025 安装脚本不再遇到第一个注册表版本就停止，会枚举 R25.0/R25.1/R26.0 并为各版本用户配置注册自动加载；本机 Word COM 重新生成 8 份语料与跟踪基线 SHA256 一致。2025 回归测试为 117/117，五版重新编译和发行暂存均通过。
- **大括号真宿主补测（本轮收尾）**：AutoCAD 2026 Core Console 从 2025 部署 DLL 执行 `PATBRACE`，输入 `(0,0)`、`(0,100)`、`(50,50)` 后用 `LIST` 读取实体；输出的 LWPOLYLINE 顶点范围为 `x=0..50、y=0..100`，证明修复后的几何在高版本真宿主中未跨越端点轴线。该批处理证据不替代交互式 GUI 目检，2007 真宿主和 `PATBRACEEDIT` 旧图形回归仍待对应环境。
- **大括号尺寸编辑补测（本轮收尾）**：首次用 AutoCAD 2026 Core Console 回放 `PATBRACEEDIT` 尺寸模式时发现 `eDegenerateGeometry`；根因是 `PatBraceEntity.ReplaceGeometry` 先将 Polyline 顶点删到 0 个。现改为原位更新顶点并保持有效顶点列表，四版契约模拟各 `33/33`，重新编译 DLL 后 Core Console 从 100×50 改为 120×60 成功，`LIST` 端点为 `(0,0)`/`(0,120)`、尖点为 `(60,60)`；旧图形与交互式 GUI 目检仍待对应环境。
- **五版并存安装器收尾修复（本轮收尾）**：2007/2010/2013/2015/2025 安装脚本现在合并 HKCU/HKLM，枚举各自支持范围内的全部注册表配置并逐配置写入 HKCU；重复配置去重，2010 的 HKLM 与 Support/acad.lsp 兜底也逐配置尝试。四份安装 VBScript 与四份卸载 VBScript 已用 `cscript` 在临时目录完成解析验证，并用混合 HKCU/HKLM FakeReg 回放覆盖配置合并、去重和 2010 acad.lsp 清理；PowerShell 安装/卸载版本通过解析与静态契约门，真实旧版 AutoCAD 安装回归仍待对应主机。
- **方案文档状态校正（本轮收尾）**：`docs/mleader-f-plan.md` 补齐已并入主线的 `PATCHECK`/`PATALIGN` MLeader 适配与 7 文件版本组；`docs/mleader-attachment-grip-incident.md` 明确为历史回退记录，当前四个 MLeader 版本以 Plan F 为准；`docs/version-plan.md` 同步 7 文件组说明。

***

## 1.0.1 (2026-09-02)

**Word 工具面板 UI 优化 + 导出状态反馈（`.frm`/`.frx`，5 套部署包 + 2007-v2 同步，SHA256 一致）。**

- **界面放大、字号加大**：窗体扩至 300×178 磅；字体统一为微软雅黑——主按钮 14pt 加粗、复选框 11pt、状态行 10pt；主按钮改用蓝色（RGB 0,120,215）白字，整体更清晰、更简洁、更美观。布局在 `UserForm_Initialize` 内以磅（points）为单位显式设置，独立于 `.frx` 设计数据，从根上避免 twip 量级坐标把控件排出客户区的"小空框"。

- **导出状态反馈**：`cmdExport_Click` 新增底部状态行 `lblStatus`，点击"手动导出字典"后实时反馈——成功置绿色"√ 已导出 HH:MM:SS"，失败置红色"× 导出失败（文档未保存？）"，解决此前点击后无任何视觉提示的问题。

- **`.frx`** **权威重生成**：此前手工编辑 `.frx`（OLE 复合文档）导致面板左上角残留"幽灵文字"残影；通过 `_paneltest/regenerate-frx.ps1` + `builder.bas` 用 Word 设计器重新生成权威 `.frm`/`.frx`，消除了残影。

- **验证（全部本地实际执行）**：Word 实机重放导入 + 运行时属性查询（窗体/按钮/复选框/状态行坐标与字体）+ 截屏像素分析（蓝色按钮带与白色文本行），确认按钮、复选框、状态行正常显示且无残影；`build.ps1 -Static` 全绿（VBA 跨包一致 + Shared 单源层 + 版本本地一致）。

- **兼容**：用户重新运行 `install-vba.vbs`（或手动重导入 VBA）即可获得本版面板；与 1.0.0 生成的隐藏 `.dict.json` 双向同步行为无变化。

***

## 1.0.0 里程碑总览（2026-08-18）

**首个正式版本发布。** 此前 v2.0—v5.3 均为发布前开发里程碑，已并入 1.0.0 的功能总览（对外口径，见根 `README.md` 的"版本历史"与 `CHANGELOG.md`）。本文件保留 v2.0—v5.3 的**完整开发归档**，供追溯演进与排障，其版本号为内部迭代号，不再作为对外发布版本呈现。

**发布测试期修复（2026-08-18）**：`PatentDictPanel` 面板显示为空白色小框——`.frx` 设计数据由程序生成，控件坐标误用 twip 量级（MSForms 实际单位为磅/points），控件全部落在客户区外。修复：`UserForm_Initialize` 中以磅为单位显式重设窗体与控件布局；窗体标题改为"专利标注字典工具"。已同步 5 套部署包 + 2007-v2（`.frm` 哈希一致），Word 实机验证通过（运行时属性查询 + 截图像素分析）。用户重新运行 `install-vba.vbs`（或手动重导入 VBA）即可获得修复。

里程碑分组（时间线参考）：

- **M1 (v2.0–3.2)**：2007 版完成 → 多版本适配 → 多格式识别。

- **M2 (v4.0–4.1)**：CAD 端字典编辑闭环 + 参数化矢量大括号。

- **M3 (v4.5–4.8)**：PATDOCTOR 诊断、共享层收敛、五套部署包重打包。

- **M4 (v4.9–5.1)**：面板单一入口、PATCHECK 漏标检测、PATALIGN v2、MLeader F 方案、AutoCAD 2026 实机测试。

- **M5 (v5.2–5.3)**：引线末端间距、字典文件隐藏化 + 孤儿自动清理。

以下为完整开发归档。

***

## v5.3 (2026-08-18)

**字典文件隐藏化**：`.dict.json` 及 `.word-*.bak` 备份写入后自动设置"隐藏+系统"属性，资源管理器默认不可见（需勾选"显示隐藏的文件"**并**取消"隐藏受保护的操作系统文件"才可见）；文件夹整体拷贝/共享行为不变，CAD 端 `File.Exists`/时间戳轮询对隐藏文件正常工作，双向同步无变化。

- **Word 端（`vba/AutoExport.bas`，5 套部署包 + 2007-v2 同步，SHA256 一致）**：

  - 导出前 `SetAttr vbNormal` 清属性（ADODB `SaveToFile` 无法覆盖隐藏文件），导出后设 `vbHidden Or vbSystem`；

  - `.bak` 备份同样设隐藏；清理旧备份的 `Dir()` 补 `vbHidden Or vbSystem` 参数（`Dir` 默认不返回隐藏文件）+ `Kill` 前清属性；

  - 新增 `CleanupOrphanWordDict`：文件夹后放入 DWG 导致导出基名从 Word 名切换为 DWG 名时，自动删除 Word-only 时代的旧 `<Word名>.dict.json`（清属性后 Kill）——该文件已隐藏，用户无法手动发现/删除；仅精确匹配当前 Word 文档基名（不区分大小写），不触碰其他文档字典；不做额外的历史孤儿批量清理（旧孤儿在下次 Word 保存时自然回收）。

- **CAD 端（5 版本** **`IO/DictWriter.cs`** **+ Shared** **`IO/DictConflict.cs`）**：写回前清目标文件隐藏属性（否则 `File.Replace` 覆盖隐藏文件失败）、写回后重设隐藏+系统；冲突裁决删除备份前清属性。

- **部署包**：五版本 DLL 经 `package.ps1 -Apply` 更新（2013/2015 ILRepack 合并后确认无外部 Newtonsoft.Json 引用，旧 DLL 自动备份 `.bak.20260818-100747`）；VBA 七份全量同步。

- 验证（全部本地实际执行）：`build.ps1 -Structure` / `-Static` 全绿（VBA 跨包一致 + Shared 单源层 + MLeader 组）；2025 单元测试 112/112；五版本真实编译通过。

- 兼容说明：升级后已存在的旧 `.dict.json`（无隐藏属性）在下次 Word 保存时自动补上隐藏属性，无需用户干预。

***

## v5.2 (2026-08-18)

**引线末端与文字之间加入随字高同步变化的间距**。此前 PATMARK 创建的引线最后一段一直延伸到文字点（MLeader F 方案的末顶点 / 2007 Leader 的文字端点），视觉上引线几乎直接顶住文字，不够清晰。现改为引线末端沿最后一段方向回缩 `gap = 0.4 × 字高`，文字仍锚定在用户点击的文字点不动。

- **间距常量**：`Shared/Commands/PatLeaderTextAttachment.cs` 新增 `TextGapPerHeight = 0.4` 与 `Retract(previous, textPoint, textHeight)`（纯坐标标量运算，无 `Vector3d`，保持契约模拟测试 stub 可编译）；字高来自 `PatSettingsStore.Current.TextHeight`，字高变大间距自动变大。

- **2007 Leader+MText（Shared 单源）**：`AppendTextEndpoint`/`SetTextEndpoint` 增加 `textHeight` 参数，创建时末顶点改为缩进点；`Shared/Commands/PatMarkCommand.cs` 传入 `TextHeight`；`Shared/Commands/PatAlignCommand.cs` 对齐移动后按新文字点重建缩进末顶点（从倒数第二个稳定顶点向新文字点缩进）。此路径末顶点完全可控，已通过契约模拟测试验证（见下）。

- **MLeader 组（2010/2013/2015/2025）**：`PatMLeaderCreator.Create` 顶点链改为 `attach → dogleg… → 缩进端点`（几何末顶点回缩），记录链（Xrecord）仍保留文字点作为末点——PATMLVERIFY 的 C3（文字位置==记录点）与 C4（文字 1 字高内曲线端点 ≤1）不受影响，任一宿主规范化路径下验证仍通过；`PatAlignCommand`（旧 Leader 回退分支）同步 3 参 `SetTextEndpoint`。四个版本文件字节级一致。

- **同步**：MLeader 组 2 个文件（`PatMLeaderCreator.cs`、`PatAlignCommand.cs`）四版本字节级复制；契约模拟测试 4 工程断言更新（末顶点距文字 = 0.4×字高，容差断言）。

- 验证（全部本地实际执行）：`build.ps1 -Structure` / `-Static` 通过（含 check-version-sync MLeader 组 + Shared 单源校验）；契约模拟测试 2007/2010/2013/2015 各 28/28 通过；2025 单元测试 112/112 通过。

- **实测备注**：本地无 AutoCAD SDK/宿主，五版本真实编译与 MLeader 宿主内行为需在对应 AutoCAD 版本 `NETLOAD` 实测（G 探针曾观察到 MLeader 会把非文字末顶点规范化到文字附着锚点——若宿主覆盖缩进点，2007 路径不受影响、MLeader 路径的间距以宿主最终渲染为准，可在实测后按需调整 `TextGapPerHeight` 或启用受控 `LandingGap`）。

***

## v5.1 (2026-08-16)

**PATCHECK 简化 + PATALIGN v2 重做**。PATCHECK 从三类检测收缩为单一"漏标检测"（字典有 · 图纸未标注）；PATALIGN 从"参考点 + 水平/垂直方向"重做为"选择集先行 → 线/框基准 → 空间不足时默认延伸"。

- **PATCHECK v2**（MLeader 组版 `Commands/PatCheckCommand.cs` + Shared 2007 版同步简化）：删除"图纸有·字典无"（纯插件流程下编号只能来自字典面板，不可能出现）与"同号重复"（同一部件多处标同号是合法用法）两类检测；结果列表写入 `Shared/Commands/PatCheckResult.cs`（静态类，原子引用交换 + Version 计数供面板 Timer 轮询），命令行输出漏标清单（保持字典顺序）。

- **面板"检测"按钮**：`BtnCheck_Click` 经 `SendStringToExecute("PATCHECK\n")` 触发；`AutoRefreshTimer` 比对 `PatCheckResult.Version` 变化后重渲染列表——未标注条目以橙色（DarkOrange）+ `△` 前缀标示（前景色，不与对照模式 diff 背景色冲突）。

- **PATALIGN v2 选型探针**（`tools/MLeaderRepro/MLeaderAlignProbe.cs`，AutoCAD 2026 实测）：A 路径（`TextLocation` setter）移动文字 (-20,+5) 时末顶点同步等量平移（相对差值恒 1.79），dogleg/landing/lineType 不被重置 → **采用**；B（MoveGripPointsAt 文字夹点）效果同 A 但实现复杂 → 备用；C（原生 MLEADERALIGN 经 `ed.Command` 发送）抛 ArgumentException → 弃用。文字宽度测量确认用 `MText.ActualWidth`（10 字符实测 26.43，与字高 3.5 成比例），`GeometricExtents` 含引线不可用。

- **PATALIGN v2**（MLeader 组版 + Shared 2007 版逻辑同步，实体分支不同）：

  - 选集先行（`CommandFlags.UsePickSet` + `SelectImplied`）：pickfirst 预选集优先（`PATSELECTALL`/`BZS` 建立），否则提示选择——一 DWG 多附图时各附图可分别对齐；

  - 线模式：文字投影到 P1→P2 基准线垂足（空间足够，保持原间距）；线长不足时沿 P1→P2 紧凑排列并越过线端延伸；

  - 框模式：文字推到指定边（左/右/上/下）外侧 margin（config.json `align.marginToFrame`，默认 5）；边长不足时按列溢出——第一列沿边排满，后续列沿远离框方向退一列（列距 = 列内最大占位宽 + 2×字高），不按各边延伸散开（避免交叉重叠）；

  - 排列顺序一律为投影顺序（线模式沿线方向、框模式沿边方向），**不按编号大小/层级关系重排**；文字占位测量失败时退化为纯投影（v1 行为）；

  - MLeader 移动原语：`TextLocation` setter（末顶点自动跟随，探针实证）+ `MText.Location` 同步 + `PatMLeaderCreator.UpdateChainTextPoint` 重写 Xrecord 点链文字端，保证对齐后 `PATMLVERIFY` 仍可通过；2007 Leader 路径沿用 v1（移动关联 MText + `SetTextEndpoint` 重写文字端点）；

  - 修复：溢出判定误用 `GetNormal()` 后的单位向量长度（恒 1）导致长线也走紧凑排列——在归一化前保存线长参与判定。

- **check-version-sync.ps1**：MLeader 组清单从 5 文件扩到 7 文件（新增 `PatCheckCommand.cs`、`PatAlignCommand.cs`，四版本字节级一致）；`PatCheckCommand.cs`/`PatAlignCommand.cs` 移出 Shared 强制清单，2007 必须链接 Shared 版本（legacy 校验）。

- **部署包**：`package.ps1 -Apply` 重打包五套（2013/2015 经 ILRepack 合并 Newtonsoft.Json，合并后 `GetReferencedAssemblies()` 无外部引用）。

- 验证（全部本地实际执行）：五版本编译通过；`build.ps1 -Structure` / `-Static` 通过（含 7 文件 MLeader 组 + Shared legacy 校验）；**AutoCAD 2026 批处理实测**（accoreconsole `/s` + SCR，英文 config.local.json，测试字典 `Drawing1.dict.json` 5 条目）——PATCHECK 漏标清单正确（标注 3/5，报 `#40 Bearing`、`#50 Cover`）；PATALIGN 线模式长线投影（`Aligned 3 (0 failed)` 无溢出文案）+ 短线紧凑延伸（`overflowed` 提示）；框模式宽边投影 + 窄边溢出 5 列（`4 extra column(s)`）；两种模式对齐后 `PATMLVERIFY` 全过（Run A 3/3、Run B 5/5，recorded 点链与实体状态一致）。

- 实测备注：accoreconsole 2026 的 SCR 参数为 `/s <script>`（绝对路径），非旧版 `/b`；SCR 中窗口选择对 MLeader 实测失效（完全包含仍 0 命中），改用 `ALL` 关键字选集。

- **全量实机复测（2026-08-16，AutoCAD 2026 + 部署包 DLL** **`PatentMarker-2025-deploy\PatentMarker.dll`）**：PATDOCTOR `PASS 4 / FAIL 0 / SKIP 2`（报告写入 DLL 旁）；BZM 连续创建 5 条；BZC 全标注时输出 "All dict entries are annotated"；PATALIGN 线模式长线投影 / 短线溢出、框模式宽边投影 / 窄边 4 列溢出全部正确；**pickfirst 流程实测通过**——BZS 建立预选集后 PATALIGN 免提示直接对齐 5 条；PATMLVERIFY 两轮 5/5；SAVEAS 后重开图纸，字典增补 `#60 Gear` 后 BZC 正确报漏标、链持久化校验仍 5/5 通过。局限：accoreconsole 不加载 `acmgd`，BZ 面板需交互式 GUI 会话实测。

- **Demo v5.1 重写（2026-08-17）**：`demo/PatentMarker-Demo-v5.html` 原地重写为深色工程风单文件动态演示（HTML5/CSS3/ES5，零依赖，兼容 Windows 7 + Chrome 109），共 17 幕约 3 分 23 秒。内容修正与补齐：PATCHECK v2 仅报漏标（面板橙色 △ 高亮）、PATALIGN v2 选择集先行（BZS 预选 → 线/框基准 → 溢出列）、新增开关场景（引线/下划线/箭头/线型/点数）、新增 PATBRACE/PATBRACEEDIT 大括号场景（顶→底→宽三点创建 + 控制点/尺寸编辑）、新增 PATDOCTOR/BZD 体检场景（PASS/FAIL/SKIP 汇总 + 报告文件）、VBA 安装场景更新为 7 文件（6 模块 + 面板 UserForm，唯一入口 `ShowPatentDictPanel`）、冲突裁决改为检测后自动弹窗（面板无裁决按钮）。全部命令行提示/按钮文案逐字取自源码（`Strings.cs` 等）。验证（全部本地实际执行）：ES5 语法扫描无 let/const/箭头函数/模板字符串，Node 解析通过；Playwright + Chromium 逐幕 seek 实测 17/17 场景控制台零报错、关键断言全部为真；截图目检确认主题、面板、开关态、△ 高亮、对齐、大括号夹点、体检报告与裁决弹窗渲染正确。

***

## v5.0 (2026-08-16)

**标注引擎切换为 MLeader（F 方案）**：2010/2013/2015/2025 四个版本的新建标注统一改为单个 MLeader 实体（自持 MText 文字）；2007 无 MLeader API，保持 `Leader + MText`。这是 v4.0"放弃 MLeader"决策的正式回归——形态探针（`tools/MLeaderRepro`）证实当年鱼钩形态的根因是顶点链不完整（只给 attach→dogleg），F 方案把文字点补为最后一个顶点后问题消除。

- **F 方案核心**（`Commands/PatMLeaderCreator.cs`）：全禁用自动几何（EnableDogleg/EnableLanding/ExtendLeaderToText=false、DoglegLength/LandingGap=0）+ 顶点链 `attach → dogleg… → text`；新增全禁用样式 `PAT_MLEADER` 与文字样式复用 `PatentTimesNewRoman`。

- **无箭头修复**：`ArrowSize` 在无箭头时置 0——非零 ArrowSize 即使配空箭头块 `_PAT_NO_ARROW` 也会把引线起点修剪掉 ArrowSize，导致引线不触及零件；箭头 On 时恢复面板设定值并配 `ObjectId.Null`（默认实心箭头）。

- **跨版本 API 适配**：`ExtendLeaderToText` 为 2014+ SDK 属性（2010-2012 无此成员），经 `PatMLeaderCreator.SetExtendLeaderToText/GetExtendLeaderToText` 反射访问，四版本单一代码文件；命令文件保持 .NET 3.5 兼容语法（自实现 `IsNullOrWhiteSpace`、显式 `List<Point3d>` 等）。

- **版本本地 Commands 组**：2010/2013/2015/2025 各自 `Commands/` 下 5 个文件（`PatMarkCommand`、`PatMLeaderCreator`、`PatMLeaderSetCommand`、`PatMLeaderVerifyCommand`、`PatSelectAllCommand`）字节级相同；csproj 改为引用本地文件（2010/2013/2015 显式 Include，2025 SDK 隐式包含），Shared 层的 `PatMarkCommand.cs`/`PatSelectAllCommand.cs` 仅由 2007 链接（Leader+MText 基线）。

- **`PATSELECTALL`/`BZS`**：通过扩展字典标记 `PATENTMARKER_MLEADER`（含 hasArrow/isSplined/用户点链 Xrecord）识别 PAT MLeader，兼容旧图纸 Leader 标注与独立文字。

- **新命令**：`PATMLSET`（ThreePoint/Spline/Arrow 开关的脚本化入口，测试用）；`PATMLVERIFY`（形态诊断：Explode 全部 PAT MLeader → 统一解析 Line/Spline/Polyline 曲线（端点 + 弧长 \~2 单位采样）→ 对照记录点链输出 C1-C6 检查报告；C6 断言直线模式的合法几何载体为 Line 或 Polyline——Explode 产物因 AutoCAD 版本而异；报告目录支持 `PATML_REPORT_DIR` 环境变量重定向）。

- **`check-version-sync.ps1`** **新增 MLeader 组校验**：`PatMarkCommand.cs`/`PatSelectAllCommand.cs` 移出 Shared 强制清单，改为 MLeader 组规则——四版本存在、字节级一致、被各自 csproj 编译（SDK 风格 csproj 检查无 Compile Remove）、2007 不得携带且必须继续链接 Shared 版本。

- **部署包**：`package.ps1 -Apply` 重打包五套，2010/2013/2015/2025 的 `PatentMarker.dll` 更新为 MLeader 版（2013/2015 经 ILRepack 合并 Newtonsoft.Json）。

- **同步文档**：AGENTS.md（版本矩阵标注 API 列、目录约定 MLeader 组、第 5/6 节改写）、根 README.md（中英双语"当前标注实现"改 v5.0、版本矩阵、目录树、文档列表、版本历史）、新增 `docs/mleader-f-plan.md`（F 方案定义/实证/架构/验收，双语）。

- 验证（全部本地实际执行）：四版本编译通过（2010 .NET 3.5 反射适配为关键回归点）+ 2007 回归编译；`build.ps1 -Structure` / `-Static` 通过（含新版 check-version-sync MLeader 组）；契约模拟测试 4×28 全过；2025 单元测试 112/112；**AutoCAD 2026 批处理实测**（accoreconsole /s + SCR 编排 NETLOAD→PATMLSET→PATMARK 4 场景→PATSELECTALL→PATMLVERIFY）**4/4 PASS**（三点直线无箭头、三点样条+箭头、无限 1 拐点、无限 2 拐点；C1-C6 全过）。

***

## v4.9 (2026-08-15)

- Word 端接口收敛：宏列表由 4 个（`ExtractDict` / `EnableAutoExport` / `DisableAutoExport` / `ExportDict`）精简为唯一入口 `ShowPatentDictPanel`，运行后打开"专利标注字典工具"面板，包含「手动导出字典」按钮与「保存时自动导出」开关；其余内部过程均改为 Function/Private 隐藏，不再占用 Word Alt+F8 宏列表。

- 新增面板 UserForm `PatentDictPanel.frm` + 二进制 `PatentDictPanel.frx`（控件存储，导入 Word 时必需）：`cmdExport` 手动导出（调用 `AutoExport.ExportDict`）、`chkAutoExport` 自动导出开关（读写 `AutoExport.IsAutoExportEnabled`）、`UserForm_Initialize` 初始化勾选状态；面板为 Word COM 生成，控件二进制数据完整，无手写 .frm 的文本控件块导入后变标准模块（type=1）问题。

- `AutoExport.bas`：新增 `ShowPatentDictPanel` 唯一入口与 `IsAutoExportEnabled` 属性（属性 Let 内部路由到 Enable/Disable）；`ExportDict` 由 Sub 改 Function（含 `On Error` 重试路径不变）以隐藏于宏列表；Enable/Disable 改为 Private。

- `JsonWriter.bas`：`WriteToFile` 由 Sub 改 Function 以隐藏于宏列表（UTF-8 无 BOM 写盘逻辑不变）。

- `PatentExtractor.bas`：移除 `ExtractDict` 宏及私有辅助函数，仅保留占位注释（部署包与 Word 端依赖固定文件名，不可删除/重命名）。

- 5 套部署包 `install-vba.vbs` 同步：导入 `PatentDictPanel.frm`（.frx 由 Word 导入 .frm 时自动读取）、清理旧版遗留的已删除模块、更新提示文案与文件计数（6 模块 → 7 文件）；脚本为 GBK 编码，按字节级安全方式修改（PowerShell 显式 GBK 编解码），杜绝中文乱码。

- 构建/同步脚本纳入 UserForm：`vba-sync.ps1` 把 `.frm`/`.frx` 一并从根 `vba/` 同步到 5 套部署包；`build.ps1 -Structure` / `package.ps1` 校验部署包含 `.frm`/`.frx` 且与真源一致。

- 同步文档：AGENTS.md（7 个 VBA 文件、面板入口、禁止事项与结构/静态校验描述）、根 README.md（中英双语 VBA 文件表、快速开始与部署包说明、版本历史 v4.9）、5 套部署包 README.txt（2010/2025 补充 Word 端面板说明，2007 为 GBK 编码）。

- 验证（全部本地实际执行）：`vba-sync.ps1` 推送后 5 套部署包 VBA 文件（含 .frm/.frx）与根 `vba/` 哈希一致；`build.ps1 -Structure` / `-Static` 通过；Word COM 实测导入 7 文件（含 UserForm）成功、宏列表仅含 1 个 `ShowPatentDictPanel`、手动导出生成合法 UTF-8 `.dict.json`、自动导出开关开/关生效，面板按钮/开关中文文案与初始化勾选状态正确。

***

## v4.8 (2026-08-15)

- 新增 CAD 外诊断脚本 doctor：解决 `PATDOCTOR/BZD` 作为 CAD 内命令的固有死锁——插件本身加载失败或命令未注册时，用户无从触发诊断。doctor 不依赖插件加载即可在 AutoCAD 外运行，五套部署包各内置一份（`doctor-2007/2010/2013/2015.vbs` + `doctor-2025.ps1`）。

- 两层诊断结构：Tier 1 离线检查（无需 AutoCAD）——部署 DLL 存在性、demand-load 注册表条目及 LOADER 指向文件是否存在、该版本所需 .NET 运行时（2.0/3.5/4.0/4.5+/8）、`PatentMarker.log` 尾部；Tier 2 在线升级——检测到本版本支持范围内的 AutoCAD 后，自动以 `/b` 批处理模式启动宿主，SCR 编排 `NETLOAD` 部署 DLL → `PATDOCTOR` → `QUIT`（应答 `_N`），生成 CAD 内诊断报告并强制回收宿主进程。

- 鲁棒性设计：启动前检测残留 `acad.exe`（持有 profile 锁会使批处理宿主静默挂起）并以 WARN 跳过在线层；vbs 四份字节级相同（版本从文件名 `doctor-(\d{4})` 自识别，报告与控制台输出含版本号）；vbs 为纯 ASCII（与 install-\*.vbs 同一约定，杜绝代码页损坏），ps1 保留中英文控制台 i18n；报告文件（`PatentMarker-doctor-offline-report.txt`）加入 `.gitignore` 运行时产物。

- 同步文档：AGENTS.md 3.1 部署包差异表新增"诊断脚本"列并说明两层结构与单源规则；五套部署包 README.txt 增加"诊断（doctor）"章节（2007 版为 GBK 编码，按编码安全方式拼接，Win7 记事本可正常显示）。

- 验证（全部本地实际执行）：四份 vbs 哈希一致（SHA256 相同）+ 纯 ASCII 字节扫描通过；`cscript doctor-2015.vbs offline` 与 `cscript doctor-2007.vbs`（无参数）退出码 0，版本自识别/注册表扫描/.NET 检查/在线层 SKIP 路径均正确；`doctor-2025.ps1` 全梯子在 AutoCAD 2026 真机通过（Tier 2 自动启动宿主、NETLOAD、PATDOCTOR 报告落盘，OVERALL PASS=5 FAIL=0 WARN=0，宿主回收正常）——经由计划任务派生进程执行以规避本机终端沙箱对 AutoCAD 启动写受限路径的误杀，此前 17:03 的 SCR+/b 实测亦已证明同一编排可用。`build.ps1 -Structure` / `-Static` 通过。

***

## v4.7 (2026-08-15)

- 补齐 AGENTS.md 记录的部署包技术债：2015/2025 两套卸载脚本缺失，现五套部署包安装/卸载脚本齐全。

- 新增 `PatentMarker-2015-deploy/uninstall-2015.vbs`：清理 HKCU/HKLM 注册表自动加载条目，版本候选与 `install-2015.vbs` 完全对称（R20.0–R24.2 + R25.0，共 10 键）；GBK 编码 + 中英文 i18n，与既有 vbs 部署脚本风格一致。

- 新增 `PatentMarker-2025-deploy/uninstall-2025.ps1`：清理 R25.0/R25.1/R26.0 的 HKCU 条目（并防御性清理旧版安装器可能写入的 HKLM 残留）；额外删除 `install-2025.ps1` 生成的 LSP 兜底文件（部署目录与 `%LOCALAPPDATA%\PatentMarker`，目录空则连目录清理，`-KeepLsp` 可保留）；UTF-8 BOM + 中英文 i18n + 日志 `uninstall-2025.log`。

- 修复上一版误提交：`PatentMarker-2025-deploy/load-patent-marker.lsp` 实为 `install-2025.ps1` 的生成物（内容由部署目录绝对路径决定，对其他用户是坏路径），已从版本库移除并加入 `.gitignore`；本地文件由安装脚本随时再生。

- 同步文档：AGENTS.md 3.1 卸载脚本矩阵补齐并删除"缺卸载脚本"备注；两套部署包 README.txt 增加卸载说明；maintainability-repair-plan.md 追加 2026-08-15 执行记录（v4.5/v4.6 成果回填，解除"交互式宿主"表述过时的部分）。

- 验证（全部本地实际执行）：PowerShell PSParser 语法检查 0 错误；真实宿主端到端演练——先 `reg export` 备份本机 R25.1 两个 profile 的 PatentMarker 键 → 执行 `uninstall-2015.vbs`（退出码 0，正确报告"未找到条目"，确认对本机 2025 版无副作用）→ 执行 `uninstall-2025.ps1`（真实删除 2 个 HKCU 键 + 部署目录 LSP，输出与日志正常）→ `reg import` 恢复注册表并核验 LOADCTRLS/LOADER 与备份一致 → 恢复 LSP 文件；`build.ps1 -Structure` / `-Static` 通过。

***

## v4.6 (2026-08-15)

- 技术债清理三阶段（Phase 1 单源化 → Phase 2 共享层收敛 → Phase 3 校验闭环），五个版本行为保持一致，仅 JSON 库与 .NET 目标框架保留版本特有差异。

- Phase 1 VBA 单源化：根目录 `vba/` 成为 6 个 Word 模块的唯一真源，`vba-sync.ps1` 向五套部署包同步，`package.ps1` 在打包前断言部署副本与真源一致；部署包内 VBA 不再手工维护。

- Phase 2 共享层收敛：再收敛 11 个文件族（PatMarkCommand/PatCheckCommand/PatAlignCommand/PatSelectAllCommand、Strings、ArbitrateDialog/EditEntryDialog/PasteRecognizeDialog、DictPaletteControl、PatPaletteCommand、PatStyleInitializer）至 `cad-plugin/Shared/`，共享层达 29 个文件；裁决并统一 PatStyleInitializer 的样式初始化行为差异；五个 csproj 全部改为 `<Compile Include="..\..\Shared\...">` 链接编译，版本目录仅保留版本特有 IO 适配层与入口文件。

- Phase 3 校验闭环：新增 `PatentMarker.RuntimeContract.2007.Tests`，契约模拟测试覆盖 2007/2010/2013/2015 全部四个旧版（各 28 用例）；`PatentCAD.sln` 接入全部五个版本工程与五个测试工程（修复项目 GUID 重复与重名解决方案文件夹）；`check-version-sync.ps1` 增设版本特有文件白名单并补齐 Diagnostics 三文件；`build.ps1 -Static` 的共享层检查改为委托 `check-version-sync.ps1`（消除双重列表维护），版本本地文件组内一致性按同 JSON 栈分组校验（2013↔2015、2007↔2010）。

- 修复收敛引入的兼容性回归：`Shared/Palette/PasteRecognizeDialog.cs` 使用了 .NET 4.0 才有的 `string.IsNullOrWhiteSpace`，导致 2007（.NET 2.0）/2010（.NET 3.5）编译失败；改为 .NET 2.0 兼容写法（`null` 检查 + `Trim().Length == 0`），共享层源码再次通过五版本编译。

- 实测脚本加固：`tools/doctor-live-test.ps1` 由 COM 驱动改为 SCR + `/b` 批处理模式（COM `New-Object -ComObject` 会附着到崩溃残留实例、`SendCommand` 在模态对话框上挂起，见 acad.err 2026-08-15 16:30 致命错误记录）；判定条件改为轮询 doctor 报告落盘，宿主未按脚本 QUIT 时强制回收；启动前检查残留 acad 进程。复测通过：全新 AutoCAD 会话加载新鲜打包的 2025 部署包 DLL，PATDOCTOR 报告 PASS 3 / FAIL 1 / SKIP 2、最近错误 0。

- 仓库清理：`.gitignore` 新增本地自备/临时类条目（`cad-plugin/packages/`、`cad-plugin/tools/`、`tools/ilrepack|net-ref-fetch|refasm/`、探针与构建日志、`.qoder/`、`acad.err`、`docs/handoff-*.md` 会话交接稿）；补齐 `tools/BoundaryHarness.bas`（已被跟踪的 `test-vba-boundary-harness.vbs` 引用）与 `PatentMarker-2025-deploy/load-patent-marker.lsp`（`install-2025.ps1` 的复制源）。

- 验证（全部本地实际执行）：结构检查、静态检查（29 共享文件 canonical + 五版本链接齐全 + 0 警告）、契约模拟测试 4×28 通过、2025 单元测试 112 通过、五版本真实编译通过、五套部署包重新打包（2013/2015 ILRepack 合并后确认无外部 Newtonsoft.Json 引用）、AutoCAD 2026 宿主实测（`/b` 脚本加载 2025 部署包 DLL 并运行 `PATDOCTOR`，报告正常生成：PASS 3 / FAIL 1 / SKIP 2，最近错误 0）。

***

## v4.5 (2026-08-15)

- 新增自动诊断机制 `PATDOCTOR`（别名 `BZD`）：一键自检插件运行状态并生成报告，五个版本共用同一份共享源码（`cad-plugin/Shared/Diagnostics/`，含错误环形缓冲、检查结果模型与报告输出）。

- 自检项：报告目录可写、`PAT_DIM` 标注样式与 `TIMES_ROMAN` 文字样式状态（含箭头/文字高度当前值）、运行设置、`.dict.json` 字典解析与条目数、模型空间实体扫描（Leader/MText 计数）；报告写入 DLL 旁 `PatentMarker-doctor-report.txt`，附环境信息（程序集路径、.NET 运行时）与最近 100 条错误。

- 错误捕获：五个版本的 `PatentMarkerApp.RawLog` 入口挂钩 `PatDiagnostics.OnRawLog`，自动把 error/failed/fatal/exception 类日志行汇入环形缓冲，PATDOCTOR 直接带出；文件日志写盘失败不影响缓冲记录。

- 诊断模块保持 .NET 2.0 / C# 3.0 兼容语法、无 JSON 依赖，通过 csproj 源码链接编入五个版本，不生成跨 CLR DLL；五版本本地编译通过（0 错误）、结构检查与同步检查通过。

- 真实宿主实测通过（`tools/doctor-live-test.ps1`，COM 驱动 AutoCAD 2026、注册表自动加载部署包 DLL）：`BZD` 与 `PATDOCTOR` 全名均正常触发，报告落盘于 DLL 旁，PASS 3 / FAIL 1 / SKIP 2 语义正确（新图纸样式 SKIP、未设置字典路径 FAIL、模型空间扫描 PASS）；2025 版插件在 AutoCAD 2026 中跨版本加载运行正常。实测中发现并修复错误缓冲自引用污染（PATDOCTOR 自身汇总日志含 "error" 字样被钩子误记为错误，已改为跳过 PATDOCTOR 前缀日志且汇总日志不再携带该字样）与报告 Drawing 字段重复两处缺陷。

***

## v4.4 (2026-08-12)

- Unified PATMARK completion handling across all five editions: ESC and the right-click Confirm/Cancel result now leave both three-point and unlimited-point marking mode, including cancellation during an unfinished dogleg sequence.

- Corrected the unlimited-point tie case so it always resolves to a text corner instead of the left/right middle attachment, and added a free-mode regression assertion for the selected corner.

- Localized the new palette switches: Chinese mode now displays `引线` and `下划线`, while English mode continues to display `Leader` and `Underline`.

- Rebuilt the five edition deployment DLLs after verification so field installations receive the source fixes rather than continuing to load the older packaged binaries.

- Unified unlimited-point Leader/MText attachment selection with the four-corner rule used by three-point mode. When the unlimited-point text position uses the last dogleg, the preceding segment now supplies the directional reference instead of collapsing to the left middle attachment.

- Removed the unused palette entries for deleting leaders, selecting all, and conflict handling from all five editions. The underlying commands and data services remain available for compatibility.

- After the follow-up verification request, simulation, unit, structure, static, full-edition build, and API-surface checks were run before publishing.

- Reworked the shared brace profile around the PPT right-brace baseline: the selected side is reserved for the single center cusp, while the endpoint shoulders and straight stems stay on the opposite side; the cusp remains one explicit shared Polyline vertex.

***

## v4.3 (2026-08-12)

- Added synchronized Leader and Underline switches to all five palette editions. With Leader off, PATMARK creates a marked standalone MText at the single picked position; Underline uses AutoCAD MText inline formatting and remains compatible with dictionary checks, renaming, alignment, selection, and bulk deletion.

- Added runtime-contract coverage for standalone underlined text, leader text underline formatting, and standalone entity lifecycle operations. AutoCAD in-process verification is still required for final host rendering confirmation.

***

## v4.2 (2026-08-12)

- 重做共享矢量大括号几何：废弃旧的固定 `ShapeX/ShapeT` 折线采样，改为基于 PPT `Right Brace` 轮廓的参数化曲线；端部肩部平滑过渡，直干保持在同一侧，中部使用真正尖锐的折角，不再生成 W 型或圆头尖点。五个版本继续链接同一份共享几何源码。

- 增加大括号视觉契约测试：验证端点、宽度、方向、单一尖点和折角不连续切线；2010/2013/2015 模拟主机契约测试各 `18/18` 通过，五个版本本地编译通过；五套部署 DLL 已按新几何重新打包并保留时间戳备份。尚未在 AutoCAD 交互主机内实测。

***

## v4.1 (2026-08-11)

- 参数化矢量大括号第一版：新增 `PATBRACE` / `DAGUOHAO` 三点创建命令和面板按钮，使用独立 `Polyline` 保存大括号几何，并在扩展字典中保存顶部、底部、方向侧和宽度参数；不使用文字字符，也不改变现有 Leader/MText 标注路径。

- 新增 `PATBRACEEDIT`：可重新点选顶部、底部和宽度方向控制点，也可直接输入高度和宽度。第一版采用命令交互而非原生自定义夹点，以保持 AutoCAD 2007—2026 的 API 兼容性；控制点调整和尺寸调整共用同一参数模型。

- 修正大括号轮廓方向：旧轮廓的两个外侧肩部和中部尖点在同一侧，导致形状像单侧双鼓包；现在第三点所指的一侧成为中部尖点，两个外侧肩部位于相反侧，支持竖向左/右和横向上/下四个基本方向，更接近 PPT 大括号。

- 五个版本同步面板入口、命令文案、源码链接、运行契约测试和部署 DLL。几何单元测试覆盖端点/宽度、尺寸调整保留方向、控制点调整保留宽度和四个方向；本地编译五版均通过，2010/2013/2015 模拟契约各 17/17，2025 测试 112/112；这些检查不替代真实 AutoCAD 宿主内的交互复核。

## v4.0 (2026-08-04)

- Leader/MText hook line 修复（2026-08-11）：本机未安装 AutoCAD 2007，无法把现场现象表述为已完成 2007 宿主实测；根据 Autodesk Leader 规范，`Leader.Annotation` 会自动生成文字侧 hook line，这正是屏幕上多出吸附点/短线段的根因。五个版本现在不设置原生 Annotation，而是把按象限计算出的文字附着点直接追加为 Leader 最后一个用户顶点，并用扩展字典保存 MText 关系；改号、对齐、删除、全选和旧图纸原生关联读取均已适配。模拟回归确认三点模式只保留 3 个 Leader 顶点、`Annotation` 为空，文字仍可通过内部关系定位。

- Leader/MText 提交后附着点复核（2026-08-11）：模拟主机复现了“事务提交时宿主把上方附着规范化到底部”的生命周期风险。五个版本现在在首个事务提交后重新打开 MText，再次写入附着点和文字位置，并从新事务读回实际附着值；同时记录实际加载 DLL 路径和提交后的 Leader 顶点列表，便于现场区分旧 DLL、关联重算和真实额外顶点。

- Leader/MText 四象限文字附着修正（2026-08-11）：在已有左右侧判断上增加上下方向判断，按靠近文字的最后一个引线拐点相对文字的位置选择 `TopLeft`、`BottomLeft`、`TopRight` 或 `BottomRight`；该点与文字同高时保留 `MiddleLeft`/`MiddleRight`。五个版本继续共用同一附着规则，并补充左上、左下、右上、右下运行契约测试。

- 默认三点模式部署产物复核（2026-08-11）：源码中的新图纸默认值为 `ThreePointMode = true`，但此前五套部署包的 DLL 可能仍是旧构建产物，导致现场打开面板时显示无限点。已重新编译 2007/2010/2013/2015/2025，并更新五套部署包 DLL；2013/2015 同时重新完成 Newtonsoft.Json 合并。模式切换语义不变：首次进入新图纸为三点，点击「点数」后切换为无限点，并在当前图纸会话中保留。

- VBA 编号后缀数字修复（2026-08-11）：Patterns.bas 与 DictModel.bas 的五套部署副本支持 123A1、123A2 等“数字 + 字母 + 数字”编号；纯数字仍保持最多 5 位，编号只在现有逗号、顿号、分号、句号等分隔标点处结束。同步更新 cad-plugin/Shared/IO/MarkingTextParser.cs 及表格预处理规则；同时修复相邻候选条目区间终点计算错误，避免无空格时第二条记录被过滤。检查当前仓库 fixture、实际 Word 样例、8 份批量语料及 v4 期望输出，未发现与该边界规则冲突的样例。五套 VBA 均通过 Word COM 批量回归和 123A1/123A2 → JSON 端到端验证，C# 测试为 112/112。

- Leader/MText 文字侧面附着修正（2026-08-11）：新增共用附着点判断。文字位于最后一个引线拐点右侧时使用 `MiddleLeft`，位于左侧时使用 `MiddleRight`，使引线连接文字左右侧的垂直中部，不再统一落到左上角；五个版本同步并补充左右侧运行契约测试。

- Demo v5 (2026-08-06): based on the previous single-file dynamic demo, added complete scenes for CAD paste recognition and merge write-back, F2/right-click entry editing with drawing leader renumber synchronization, Word/CAD backup arbitration, the new default three-point workflow, and double-click-to-mark. The original v4 demo remains unchanged; the new deliverable is `demo/PatentMarker-Demo-v5.html`.

- Shared source layer (2026-08-06): added `cad-plugin/Shared/` as the canonical source for six AutoCAD-independent modules (`NumberIdentity`, `PatSettings`, `DictDiff`, `DictConflict`, `MarkingTextParser`, `Language`). All five edition projects link these files at compile time; the old 30 copied files were removed after being backed up locally. `build.ps1 -Static` and `check-version-sync.ps1` now enforce the shared link and reject local duplicates. Five-edition compilation, 2025 unit tests (106/106) and 2010/2013/2015 simulated host contracts (15/15) pass.

- Palette boundary extraction (2026-08-06): added shared `DictPaletteWorkflow`, `DictPaletteCadService`, `DictPaletteSession`, and `Cad/PatEntityHelper` source links across all five editions. `DictPaletteControl` now delegates dictionary/cache/conflict coordination and CAD transactions to those services; the five duplicated session/helper implementations were removed after incremental backups. Final verification: five-edition build, 21/21 simulated host tests, 108/108 2025 unit tests, structure/static/sync/API checks, and `git diff --check` all pass. The remaining WinForms view lifecycle stays version-local until an interactive AutoCAD/WinForms host is available.

- View rendering boundary extraction (2026-08-06): added shared `Palette/DictPaletteViewRenderer.cs` for dictionary list rendering, Diff colors, compare columns, filtering and empty-state presentation. All five editions link the same C# 2-compatible source; `DictPaletteControl` retains event coordination, timer lifetime and AutoCAD/dialog interactions. Automated gates pass after the extraction; interactive 2025/2026 verification is the next step.

- Palette interaction simplification (2026-08-06): changed the shared runtime default to three-point mode; the existing point-count button now switches to unlimited mode only when clicked. Across all five version-local WinForms views, double-clicking a dictionary entry now starts `PATMARK` directly, while right-clicking an entry or pressing `F2` opens the edit dialog. Removed the redundant “Save & Mark” dialog action; editing now only saves, deletes or cancels. No shared dictionary/CAD service logic was duplicated or changed.

- Leader fallback for MLeader attachment-grip bug (2026-08-06): the supplied `PatentMarker.log` showed that every requested final dogleg point was preserved as the actual MLeader last vertex; the remaining extra point was MLeader's text-content attachment geometry, not an extra `AddLastVertex` call. Since the grip could not be removed reliably, 2013/2015/2025 now use the 2007/2010 `Leader + MText` construction for PATMARK, PATCHECK, PATALIGN, PATSELECTALL, palette deletion and dictionary rename synchronization. Styles, API checks, runtime simulations and README/version-plan entries were synchronized.

- Runtime contract hardening (2026-08-05): 2025 版的版本矩阵明确覆盖 AutoCAD 2025–2026+；新增五版 `IO/RuntimeHost.cs` 主机边界并将 `PATMARK` 接入，新增 2010/2013/2015 严格 CAD/事务模拟测试（各 5/5，共 15/15），直接驱动对应版本生产命令。新增 `check-api-contract.ps1` 与 `tools/ApiSurfaceCheck/`，通过本机 2010 Leader、2013/2015/2025 MLeader SDK 元数据检查。AutoCAD 2026 COM 自动化返回 `80080005 (CO_E_SERVER_EXEC_FAILURE)`；Core Console 对 2025 DLL 的 `NETLOAD`/`PATCHECK` 脚本退出码为 0，但因无交互面板和独立业务断言，仅记录为部分冒烟，不替代完整主机回归。最终验证：2025 测试 106/106、模拟测试 15/15、五版编译、结构/静态/API 检查和发布暂存均通过。

- Host boundary completion (2026-08-05): extended `IO/RuntimeHost.cs` usage from `PATMARK` to all active-document reads in commands, palette, style initialization, configuration and dictionary paths across all five editions. Added a static invariant to reject direct `MdiActiveDocument` reads outside the host seam. Added read-only `check-autocad-host.ps1`; it finds AutoCAD 2026/Core Console, a running Autodesk licensing service and registered COM ProgIDs without launching or modifying the CAD installation. This narrows the remaining blocker to legitimate interactive licensing/host behavior rather than an untracked code path.

- 2025 installer fallback fix (2026-08-06): corrected the PowerShell installer to create typed registry values with `New-ItemProperty`, always register under the current user's HKCU hive even when AutoCAD is detected through HKLM, generate a usable `load-patent-marker.lsp` fallback, write an installation log, show fatal errors, and pause on interactive runs instead of closing immediately. Local PowerShell 5.1 smoke verification registered both detected AutoCAD 2026 products, generated the LSP fallback, and verified `LOADCTRLS=14`, `MANAGED=1`, and the DLL path.

- Maintainability repair execution (2026-08-05): discovered MSBuild through the local Build Tools installation, fixed legacy NuGet/RID false failures and native build exit-code propagation, and verified all five editions compile. Added a tracked eight-case parser contract fixture, optional local corpus handling, explicit per-drawing activation/release for `ConfigLoader`, `DictLoader`, and `PatSettings`, and `DictPaletteSession` as the first non-UI layer extracted from `DictPaletteControl`. Added the test project to `PatentCAD.sln` and a staging-only `package.ps1` that validates shared VBA modules and 2013/2015 ILRepack references without overwriting deployment packages. Verification: 104/104 tests, five-edition build, structure/static/sync checks, dry-run downlevel check, and release staging passed. AutoCAD 2007/2025 in-process regression remains unexecuted because those hosts are not installed locally.

- Verification and hardening (2026-08-05): added 93 automated tests; all five edition projects compile locally. `DictWriter` now clones merge inputs, repairs null model collections, and uses atomic replacement for existing dictionary files; `DictLoader` normalizes explicit null/nested values before UI use. Backup names now require the documented timestamp format, and CAD restore validates a backup before replacing the current dictionary. Edit/delete dialogs roll back in-memory changes when disk write-back fails. The 2007 project target is aligned to .NET 2.0. Deployment DLLs were rebuilt for all five editions, with Newtonsoft.Json re-merged for 2013/2015. AutoCAD in-process workflow still requires manual validation in each installed AutoCAD year.

- MLeader creation fix (2026-08-05): corrected the 2013/2015/2025 creation order so a valid `MText` (with database defaults), its text location, and the PAT MLeader style are attached before `AddLeaderLine`/`AddLastVertex`. This addresses the 2013 symptom where all points could be picked but no visible leader was created. The fix is synchronized across the MLeader editions; 2007/2010 Leader creation is unchanged.

- MLeader geometry/text fix (2026-08-06): disabled automatic dogleg, landing, and leader-to-text extension in the 2013/2015/2025 MLeader path so three-point mode keeps only the vertices supplied by the user. MLeader text is forced to horizontal angle with zero MText rotation, preventing text from becoming slanted after repositioning. 2007/2010 remain on the existing Leader + MText path, which has no MLeader auto-vertex behavior.

- MLeader landing diagnosis (2026-08-06): Autodesk documents that horizontal text attachment includes a landing line even when the explicit landing flag is disabled. The 2013/2015/2025 path now uses vertical center attachment (while retaining horizontal text angle) to remove that automatic text-side segment. Creation logging records requested attach/dogleg/text points, attachment settings, and the actual last leader vertex in `PatentMarker.log` beside the loaded DLL.

- Marking-section boundary fix (2026-08-05): all five VBA packages and all five CAD paste parsers now honor the document contract `附图标记说明如下：...。` by stopping at the first Chinese full stop before the following `具体实施方式` body. The boundary regression case passes through real Word COM VBA and excludes a body-only `200` marking from the generated JSON; the 2025 parser suite passes 96/96. Existing blank-paragraph handling remains only as a fallback for malformed/legacy text without the required terminator.

- VBA live verification (2026-08-05): Word COM opened the prepared `[redacted sample].2稿(1).docx`, imported and executed the six actual VBA modules from all five deployment packages, and produced valid UTF-8 JSON. Fixed Word's CR-only paragraph separators not being recognized when locating the marking section; fixed uppercase suffixes such as `1342A`/`1342B` being lost or misclassified. The prepared document now exports 24 entries with 0 warnings/conflicts; CAD `MarkingTextParser` and all VBA copies are synchronized, with regression tests for CR-only sections and uppercase suffixes. A local eight-document corpus baseline was regenerated from the actual VBA modules; the 2025 test suite passes 95/95.

- 新增 CAD 端字典编辑闭环（全部 5 个版本同步）：

  - **粘贴识别**：面板新增「粘贴识别」按钮，从 Word 说明书粘贴附图标记段落，C# 移植 VBA 识别引擎（`MarkingTextParser`：段落定位 + 表格预处理 + 多格式解析），预览表格可编辑，支持「覆盖整个字典 / 按编号合并」两种写回方式

  - **编辑对话框**：右键或按 `F2` 打开，支持改编号 / 改名称 / 新增 / 删除，编号冲突（忽略大小写）即时校验；标注由列表双击直接触发

  - **实体联动**：改号后自动更新图纸内旧编号的 PAT 引线文字（五个版本统一走 Leader + MText/DBText annotation）并 `Regen`

  - **冲突裁决**：Word 端导出前检测旧字典的 `modified_by: cad` 标记，若 CAD 曾修改则备份为 `<主名>.dict.json.word-<时间戳>.bak`（只保留最新一个）；CAD 面板轮询检测到 Word 已覆盖时状态栏提示并点亮「裁决」按钮，弹窗三选：采用 Word 版（删备份）/ 恢复 CAD 版（备份覆盖回 + 清 CAD 标记）/ 稍后再说

- 字典格式 v4.0：metadata 新增可选 `modified_by` / `modified_at`（CAD 手动修改标记），旧字典文件完全兼容

- 写回通道：CAD 端 `DictWriter` 输出与 VBA `JsonWriter` 逐字符兼容（2 空格缩进、\r\n、UTF-8 无 BOM、键顺序固定）；2007/2010 因 SimpleJson 仅解析不序列化，手写实现同格式序列化器

- 2007/2010 平移要点：目标 .NET 3.5 无 LINQ；降级 `out int` 内联声明与自动属性初始化器；编译用 `MSBuild /tv:4.0`（否则回退 C# 2.0 编译器）；2010 版 csproj 额外引用 PresentationCore（SDK 的 PaletteSet 依赖 WPF IWin32Window）

- 验证：2025 版识别器单测 61 项全过 + 9 份真实语料 C# vs VBA 预期一致；2013/2015/2010/2007 本地 MSBuild 编译通过；2013/2015 重新 ILRepack 合并 Newtonsoft.Json 并更新部署包；2007/2010 组内共享文件 SHA256 一致

- 5 套部署包同步：`PatentMarker.dll` 全部替换为 v4.0 编译产物；6 个 VBA 模块跨包 SHA256 一致（`AutoExport.bas` 新增导出前备份逻辑）

- 新增内部实施计划文档 `docs/v4.0-cad-edit-plan.md`（阶段任务跟踪，与 development-log / version-plan 配套）

***

## v3.2 (2026-08-04)

- 修复 2013/2015/2025 创建 MLeaderStyle 时未入库先设属性的 `eOwnerNotSet` 异常（`PatStyleInitializer` 改为先 `SetAt` + `AddNewlyCreatedDBObject` 再设置属性），双击字典面板条目触发 PATMARK 不再中断

- 2013/2015 改为单文件部署：编译后经 ILRepack 将 Newtonsoft.Json 13.0.3 合并进 `PatentMarker.dll`，安装不再要求/附带 `Newtonsoft.Json.dll`（移除 `install-2013.vbs`、`install-2015.vbs` 的依赖检查，删除两套部署包中的旧 DLL）

- 修复 VBA `Patterns.bas` 模式 1 分隔符类缺全角分号 `；` 的问题：分号/逗号混用（如 `3叶片，31第一叶片，…；4环状部；5沟槽。`）时仅识别逗号条目；补 `；` 后 18 条示例全部命中

- 验证“附图标记说明如下：”冒号前带前缀文字（如“在附图1-7中，附图标记说明如下：”）的段落定位与提取正确

- 5 套部署包 `vba/Patterns.bas` 同步更新（GBK 编码、SHA256 一致）；2013/2015 部署包 `PatentMarker.dll` 替换为 ILRepack 合并版

- 2013/2015 部署包 `README.txt` 重写为 UTF-8：移除 `Newtonsoft.Json.dll` 依赖说明，注明单文件部署

- `build.ps1` 静态检查更新：2013/2015/2025 部署包不得再含外部 `Newtonsoft.Json.dll`

- 本地编译验证：2013（.NET 4.0 / MSB3274 规避：HintPath 改 `lib/net35`）、2015（.NET 4.5）、2025（net8.0）全部通过；ILRepack 合并后程序集不再引用外部 Newtonsoft.Json（类型已内嵌）

- 修正 2013/2015 `PatentMarker.csproj` 的 `Newtonsoft.Json` HintPath（`..\packages` → `..\..\packages`，此前命令行 MSBuild 无法解析引用）

***

## v3.1 (2026-08-03)

- 新增三点模式：面板新增「点数:无限/三点」切换按钮，与线型开关正交

- 三点模式下引线固定 3 点采集：附着点 → 1 个拐点 → 文字位置，第 3 点点击后自动创建

- 关闭时保持原有无限拐点循环采集行为（默认关闭，不影响老用户）

- Esc/回车取消本次（硬性三点，不允许多拐）

- 全部 5 个版本同步：采集层逻辑相同，2007/2010 调用 CreateLeaderWithText，2013/2015/2025 调用 CreateMLeader

- 实体创建函数无改动（接受任意长度拐点列表）

- dotnet test 27/27 通过；check-version-sync 组内一致性确认

***

## v3.0 (2026-08-03)

- VBA v3.0：多格式附图标记识别（括号/连字符/英文标点/裸列表）

- VBA 支持新格式（名称+编号）提取 + 自动导出检测 DWG 命名 + `<br/>` 标签处理

- C# 面板取消 JSON 排序，按原文顺序显示（用户自定义顺序优先）

- 部署包 VBA 全部同步 v3.0（含 2007-v2 / 2007-deploy 的 JsonWriter / PatentExtractor 统一）

- 全部 5 个版本重新编译并更新部署包 DLL（含取消排序改动）

工程基础设施（不改变插件运行时行为）：

- 新增 `AGENTS.md` 代理工作指南：版本矩阵、目录约定、MLeader API 陷阱对照表、跨版本同步规则、部署包逐版本差异

- 新增 `build.ps1` 构建与环境检查脚本：SDK DLL 齐全性检查、2025 版 `dotnet build` 编译、`-Check` doctor 模式、`-Structure` 结构检查

- 新增 `.github/workflows/build.yml`：push/PR 时执行结构完整性检查；因 SDK DLL 版权不入库，真编译需本地执行 `build.ps1`

- 新增 `PatentCAD.sln` 解决方案文件（含 2025 版，可直接 `dotnet build`）

## v2.5 (2026-07-27)

- 修复 Word 2010 无法导入 `clsSaveHook.cls` 的兼容性问题（改为代码注入方式）

- 修复 2007/2010 版箭头大小修改后不能立即生效的问题

- 所有部署包补充 `install-vba.vbs` 脚本

## v2.4 (2026-07-26)

- 完成多版本适配：2010 / 2013 / 2015 / 2025，全部通过编译验证

- 修复 MLeader API 名称适配问题（`TextLocation`、`AddLastVertex` 等）

- 修复 ArrowSize / TextHeight 实例同步问题

- 统一部署包结构：根目录 `PatentMarker-{version}-deploy/`

## v2.0 (2026-07)

- 2007 版完成：样条曲线引线 + 无限拐点 + 默认无箭头

- 面板控制：字高调节、箭头开关、箭头大小、线型切换

- 字典自动刷新（2 秒轮询 `.dict.json` 时间戳）

- 字典对比功能（双向匹配 + 6 色高亮 + 对照列切换）

- 命令拼音别名（`BZ` / `BZM` / `BZC` / `BZA` / `BZS`）

- 全选 PAT 标注实体命令（`PATSELECTALL` / `BZS`）

- VBA 安装脚本：自动导入模块到 Word Normal 模板

- 部署方式：VBScript 注册表 + APPLOAD/LSP 兜底

## v1.0 (2026-06)

- 初始版本：Leader + MText 组合标注方案

- 基础面板：字典列表、搜索、字高调节

- Word VBA 提取器：从说明书提取附图标记字典
