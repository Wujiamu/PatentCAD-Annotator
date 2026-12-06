============================================
PatentMarker 2007 安装说明
部署文件版本和哈希见 PatentMarker-release.txt。
============================================

【系统要求】
  - Windows 7 SP1 (64位)
  - AutoCAD 2007 (32位)
  - Word 2010
  - .NET Framework 2.0/3.5 (Win7 自带)

【文件内容】

  PatentMarker.dll            CAD 插件主程序
  install-2007.vbs            步骤1: 安装 CAD 插件 (三层自动加载)
  install-2007.bat            步骤1: BAT 快捷方式
  uninstall-2007.vbs          卸载 CAD 插件
  doctor-2007.vbs            诊断脚本 (CAD 外排查, 见下方【诊断】)
  PatentMarker.dotm           Word 全局加载模板 (由根 vba\ 唯一真源生成)
  install-vba.vbs             步骤2: 安装 Word 模板到 Startup (不修改 Normal.dotm)
  uninstall-vba.vbs           可恢复卸载 Word 模板
  load-patent-marker.lsp      CAD 加载脚本 (安装时自动部署)
  vba\                        Word VBA 源文件 (8 个组件、9 个物理文件)
    Patterns.bas              VBA 模块
    DictModel.bas             VBA 模块
    JsonWriter.bas            VBA 模块
    PatentExtractor.bas       VBA 模块
    AutoExport.bas            VBA 模块
    PatentMarkerBootstrap.bas VBA 启动入口模块
    clsSaveHook.cls           VBA 类模块
    PatentDictPanel.frm/.frx  面板 UserForm（窗体及二进制布局）

【安装步骤】

  步骤1: 安装 CAD 插件 (DLL)
  ---------------------------
  1. 将整个文件夹复制到任意 C 盘位置 (如 D:\PatentMarker\)
  2. 双击 install-2007.vbs
  3. 脚本将自动执行三层加载策略:
     - 第1层: 写 HKCU 注册表 (LOADCTRLS=14, 启动时加载)
       R17.0–R17.2 注册表合并 HKCU/HKLM 中的全部 ACAD- 配置，重复配置只写入一次
       有管理员权限时同时写 HKLM
     - 第2层: 部署 acad.lsp 到 ACAD 支持路径
       扫描注册表支持路径/AcadLocation\Support/%APPDATA%
       在首个可写目录创建 acad.lsp 实现自动加载
     - 第3层: 部署 load-patent-marker.lsp 手动加载兜底
  4. 启动 AutoCAD 2007
  5. 若插件未加载 (ACAD 2007 可能不读 HKCU):
     方案A: 用 APPLOAD (推荐)
       - 打开 APPLOAD 对话框
       - 在"启动组"下点"内容"
       - 添加 load-patent-marker.lsp
       - 重启 AutoCAD
     方案B: 用 NETLOAD
       - 输入 NETLOAD 命令
       - 选择 PatentMarker.dll

  步骤2: 安装 Word 全局模板 (Startup)
  ------------------------------------
  1. 关闭所有 Word 窗口
  2. 双击 install-vba.vbs
  3. 脚本自动解析 Word Startup 路径，逐字节校验后安装 PatentMarker.dotm
  4. 安装器不打开、保存或替换 Normal.dotm，也不要求信任 VBA 工程对象模型 (AccessVBOM)
  5. 正常重启 Word；全局模板通过 AutoExec 初始化保存事件
  6. 如需卸载，运行 uninstall-vba.vbs；脚本只处理本产品文件并保留可恢复备份
  注意: 当前候选模板仅在 Word 16.0 64 位完成 L4；Word 2010 和 32 位 Office 仍需现场验收。
  失败保护: 已有 JSON 被占用或设为只读时，普通保存会取消并保留原内容与文件属性；解除故障后可再次保存。
  Save As 边界: 改名/换目录时先更新旧路径；请在新路径再普通保存一次或手动导出。

  步骤3: 验证
  -----------
  1. Word 端: 运行 ShowPatentDictPanel (打开工具面板)
     -> 生成 <dwg名>.dict.json (隐藏文件, 资源管理器默认不可见)
  2. AutoCAD 端: 输入 BZ (或 PATPALETTE)
     -> 打开标注显示面板
  3. 双击面板项目, 输入 BZM 标注

【附图标记说明 支持格式】

  VBA 宏从 Word 文档中自动识别"附图标记说明"段落,
  提取零件编号与名称的对应关系, 输出为 JSON 文件。

  一、章节标题识别 (以下格式均可自动定位):
    - 附图标记说明如下：
    - 附图标记说明：
    - 附图说明如下：
    - 附图说明：
    - 附图：
    - 标记说明如下：
    - 标记说明：
    - 标记：
    - 图面说明如下：
    - 图面说明：
    - 零部件说明：
    - 参考标记说明：

  二、编号格式:
    - 纯数字: 100, 1100, 2442
    - 数字+字母后缀(A-F): 1342A, 1342B, 1102C
    - 多编号共享名称: 1102A、1102B连接件

  三、分隔符 (编号与名称之间):
    - 冒号: 100：板式换热器
    - 中文冒号: 100:板式换热器
    - 顿号: 100、板式换热器
    - 句号: 100．板式换热器
    - 英文句点: 100.板式换热器
    - 分号: 100；板式换热器
    - 英文分号: 100;板式换热器
    - 逗号: 100，板式换热器
    - 破折号: 100—板式换热器
    - 短横线: 100-板式换热器
    - 斜杠: 100/板式换热器
    - 空格: 100 板式换热器
    - 无分隔: 100板式换热器

  四、条目间分隔:
    - 分号: 100板式换热器；110板片；
    - 逗号: 100板式换热器，110板片
    - 顿号: 100板式换热器、110板片
    - 换行: 每行一个条目
    - 混合格式均可识别

  五、中文数字枚举格式:
    - 一、弹簧
    - 二、连接件
    - 三：壳体
    - 支持: 一~二十

  六、输出示例 (JSON):
    {
      "100": "板式换热器",
      "110": "板片",
      "1342A": "过渡连接板部",
      "1342B": "凹陷板部"
    }

【命令一览】

  CAD (AutoCAD):
    BZ  /  PATPALETTE    打开面板
    BZM /  PATMARK       标注选中对象
    BZC /  PATCHECK      漏标检测：报告"字典有 · 图纸未标注"清单
    BZA /  PATALIGN      对齐标注文字（先选标注，再选线/框基准）
    BZS /  PATSELECTALL  全选标注实体
    BZD /  PATDOCTOR     插件自检并生成诊断报告
    DAGUOHAO / PATBRACE 三点创建独立矢量大括号
    PATBRACEEDIT        通过控制点或输入高度/宽度调整大括号
    第三点决定中部尖点方向和宽度；完整轮廓保持在端点轴线与尖点之间，直干位于所选宽度中线

  Word (VBA, Startup 全局模板):
    ShowPatentDictPanel  唯一的 Alt+F8 操作入口，打开"专利标注字典工具"面板
    在面板选择手动导出、保存时自动导出和 JSON 显示/隐藏。AutoExec/AutoExit 不显示在宏列表。
    面板功能: "手动导出字典"按钮 + "保存时自动导出"开关
     导出规则: 目录无 DWG 时使用 Word 文件名；有多个 DWG 时点击“手动导出字典”选择目标，
       按所选 DWG 主名生成字典。自动保存只复用当前文档已选目标，未选择时拒绝写入并记录
       autoexport-error.txt。已有路径的普通保存在导出失败时会取消保存，Save As 会先允许建立路径。
     诊断日志: %LOCALAPPDATA%\PatentMarker\Logs\word-vba-YYYYMMDD.tsv


【诊断】

  插件无法加载或 BZD 命令不可用时，无需进入 AutoCAD 即可排查。
  双击 doctor-2007.vbs，或命令行运行:
      cscript doctor-2007.vbs
  - 离线层: 检查 PatentMarker.dll、自动加载注册表及 LOADER 指向、
    所需 .NET Framework 2.0、PatentMarker.log 尾部
  - 在线层: 自动以批处理模式启动 AutoCAD 2007~2009，
    NETLOAD 部署 DLL 并执行 PATDOCTOR 生成 CAD 内诊断报告
  - 仅做离线检查: cscript doctor-2007.vbs offline
  - 报告输出到本目录 PatentMarker-doctor-offline-report.txt
    （以及 CAD 内诊断报告 PatentMarker-doctor-report.txt）
  - 运行在线层前请先关闭已打开的 AutoCAD

【卸载】

  1. 运行 uninstall-2007.vbs (删除 CAD 注册表)
  2. 运行 uninstall-vba.vbs (可恢复移除本产品 Word Startup 模板)
  3. 删除部署文件夹

【常见问题】

  问: CAD 插件未加载
  答: 安装脚本已部署三层自动加载 (注册表+acad.lsp+手动LSP),
      正常启动 AutoCAD 应自动加载。若仍未加载:
      用 APPLOAD 添加 load-patent-marker.lsp,
      或 NETLOAD 加载 PatentMarker.dll。

  问: VBA 安装提示 Word 正在运行
  答: 保存工作并关闭所有 Word 窗口后重试。安装器拒绝在 Word 运行时替换全局模板。

  问: 如何确认自动导出钩子是否初始化
  答: 打开工具面板查看诊断状态，并检查
      %LOCALAPPDATA%\PatentMarker\Logs\word-vba-YYYYMMDD.tsv。
      当前安装器不会访问或修改 Normal.dotm，也无需启用 AccessVBOM。

  问: CAD 找不到 dict.json
  答: dict.json 必须与 .dwg 文件在同一文件夹,
      且文件名相同 (如 drawing.dwg 对应 drawing.dict.json)。


  问: 为什么在文件夹里看不到 dict.json 文件?
  答: 1.0.0 起 dict.json 为隐藏+系统属性, 资源管理器默认不显示。
      如需查看: 文件夹选项 -> 查看 -> 勾选"显示隐藏的文件、
      文件夹和驱动器", 并取消勾选"隐藏受保护的操作系统文件"。
      文件夹整体拷贝/共享不受影响。
  问: 附图标记说明识别不到
  答: 确保文档中包含上述"章节标题识别"中列出的标题格式,
      且标题后紧跟编号-名称内容。

CAD 修复说明（2026-10-01）
  面板标注、大括号、对齐和检测可切换至最新请求，按图纸隔离。
  用户直接启动的原生或其他命令结束后，面板才补发请求。
  本包真实 SDK 编译通过；对应旧年份 CAD 桌面验收尚未执行。
  详细范围、证据与 DLL SHA-256 见源码 docs/cad-acceptance-20261001.md。
