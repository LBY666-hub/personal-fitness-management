# 可练（Keli）· 个人健身管理系统

**当前版本：v2.1.2（Android 版 / 网页版同步更新）**

可练是一个本地优先、离线可用的训练记录应用：自定义计划、单日推荐训练、逐组记录、1RM / PR、sRPE 负荷、伤病记录、饮食参考、体重围度趋势与解剖指南。数据只保存在设备本地，不上传服务器。

[在线网页版](https://lby666-hub.github.io/personal-fitness-management/) · [下载 Android 版](https://github.com/LBY666-hub/personal-fitness-management/releases/latest) · [版本总览](https://github.com/LBY666-hub/personal-fitness-management/releases) · [v2.1.2 版本说明](docs/release-notes-v2.1.2.md)

| 总览 | 训练统计 | 计划 |
|:---:|:---:|:---:|
| ![总览](docs/screenshots/home.png) | ![训练统计](docs/screenshots/stats-month.png) | ![计划](docs/screenshots/plan.png) |

| 推荐训练 | 身体记录 | 动作库 |
|:---:|:---:|:---:|
| ![推荐训练](docs/screenshots/recommended-session.png) | ![身体记录](docs/screenshots/body.png) | ![动作库](docs/screenshots/library.png) |

| 解剖与部位索引 | HIIT 指南 | 1RM / PR 指南 |
|:---:|:---:|:---:|
| ![指南](docs/screenshots/guide-glutes.png) | ![HIIT 指南](docs/screenshots/guide-hiit.png) | ![PR](docs/screenshots/guide-intensity.png) |

| 设置 · 主题 | 曜石黑 | 奶油多巴胺 |
|:---:|:---:|:---:|
| ![设置](docs/screenshots/settings.png) | ![曜石黑](docs/screenshots/theme-obsidian.png) | ![奶油多巴胺](docs/screenshots/theme-cream.png) |

## v2.1.2 更新内容

- **图标视觉刷新：陶瓷白 · 金线**：v2.1.1 的满版亮金黄 + 白线哑铃改成陶瓷釉白底 + 一整枚古金 / 香槟金线哑铃；金色亮度降低、无大面积黄底，白色成为主角。
- **统一品牌图标**：Android 5 个 density 的 legacy / round / adaptive foreground PNG、adaptive icon 背景渐变、网页 favicon、应用内顶栏 Logo 全部切换；启动 Splash 仍保留品牌橙色。
- **功能不变**：设置页、8 套主题、原生/预测性返回、计划永久删除、记录编辑/删除、自动 PR 重算等均与 v2.1.1 一致；state 仍为版本 6，数据库不变。
- `versionCode 10 / versionName 2.1.2`；可直接从 v2.1.1 覆盖升级。

## v2.1.1 更新内容

- **设置页与备份入口**：顶栏保留组间休息按钮，原备份下载图标改为齿轮「设置」；设置页包含「外观主题 / 数据与备份 / 关于」，备份导出、导入、清空、数据条数与上次导出时间都在设置页。
- **8 套主题（CSS 语义 token）**：活力橙（默认）、曜石黑、藏青、雾蓝、豆沙、鼠尾草、奶油多巴胺、极光霓虹。选择立即生效并同时写入 state.settings.theme 与 localStorage 镜像；刷新/强杀/重启后保持上次主题；旧备份无 settings 时保留当前设备主题。
- **固定白金色 App 图标**：应用内 Logo、favicon 与 Android launcher 图标统一为高饱和白金色渐变 + 白色哑铃；不跟随主题变化（没有 activity-alias 换图标）。启动 Splash 仍保留品牌橙色。
- **返回逻辑**：tab 使用 replace、子页面使用 push；子页面返回上一页，弹层打开时优先关弹层，深链打开子页面有父级兜底，tab 根页第一次返回提示「再按一次返回桌面」、第二次才移到后台。Android 13+ 注册 OnBackInvokedCallback，旧版走 onBackPressed，统一调用网页返回处理器。
- **我的计划永久删除**：计划卡片新增删除；清理版本/归档/草稿/勾选/下一练指针；保留训练历史；允许删除最后一个计划。
- **记录编辑/删除**：新增打卡删除、单日痛感删除、1RM 清除；训练历史可编辑/删除，重算 sRPE、容量、完成组数与排序；自动估算 PR 记录 historyId，并在编辑/删除后按剩余历史重算；手动 1RM 不受自动重算影响；身体记录编辑到已有日期会拒绝，防止同日重复。
- **数据模型**：state 版本 6；新增 settings.theme、oneRm.historyId；旧 v5 状态与备份可迁移/导入；数据库仍为 `moyuan-fitness`。
- 本轮未加入：撤销 Toast、补记月历、自动本地快照、主题跟随系统。

## v1.2.2 更新内容

- **总览与计划分工**：底部「训练」改名为「计划」；总览改为今日状态看板，计划页分为 `推荐计划 / 我的计划 / 版本与归档` 三个二级标签，不再重复展示推荐计划库和我的计划列表。
- **训练统计**：原「本周训练」升级为训练统计，支持周/月切换、上一周期/下一周期、回本周/回本月；统计训练次数、总时长、总容量、sRPE。周视图按天显示 sRPE 柱，月视图按周分段显示。
- **首页内容增强**：新增训练统计、最近 PR（有 1RM 数据时最多 3 条）、最近一次训练、身体趋势迷你曲线卡；空状态也有明确记录入口。
- **身体趋势内容扩充**：有记录时新增周均变化、BMI、腰高比、腰臀比 4 张指标卡；趋势图支持 30 天 / 90 天 / 全部范围和区间最低 / 最高 / 平均；所有衍生指标只用已录入数据计算。
- **备份展示**：数据与备份弹窗和导入预览新增身体记录条数；导出 JSON 包含完整 `bodyMetrics`（体重、腰围、臀围、胸围、臂围、大腿围、备注）与 1RM/PR。仍是手动全量 JSON 备份，日常数据本地 IndexedDB 自动保存，没有云同步。
- 数据模型、state 版本 5 与迁移逻辑不变；数据库仍为 `moyuan-fitness`，可直接覆盖升级（versionCode 8 / versionName 1.2.2）。

## v1.2.1 更新内容

- **删掉工程/提示词式文案**：精简首页与训练 hero 的长说明、推荐计划 intro / footnote、动作库与指南标题下的长解释、饮食页设计说明、目标按钮的规格说明、自由/计划训练的底部功能说明、解剖索引的生成方法说明等。保留操作标签、数据、功能提示与安全/来源信息。
- **新增 HIIT 类别与指南页**：动作库新增 `HIIT` 类别；新增 16 个 HIIT 动作：空拳、壶铃双手摇摆、壶铃深蹲推举、杠铃踏板上步、战绳交替甩、波比跳、高抬腿、开合跳、跳绳、自重深蹲跳、连续跳箱、壶铃单臂抓举、空中自行车、大锤砸击、药球过顶砸地、收膝跳；并把原有的登山跑、单臂壶铃摆荡、提膝登阶归入 HIIT。HIIT 共 19 个动作。新增 10 张 FreeDB 实拍图 + 6 张 AI 矢量动作示意图；动作库总数 216。
- **HIIT 指南**：新增 `HIIT` 标签（位于「有氧」与「强度」之间），共 4 个动作分区（原地节奏、自重循环、弹道负重、全身联动/踏板上步）以及强度、剂量、恢复、禁忌说明。
- 数据模型与迁移不变；数据库仍为 `moyuan-fitness`，v1.2.0 可直接覆盖升级（versionCode 7 / versionName 1.2.1）。

## v1.2.0 已有内容

- **首页与导航重做（v1.2.0 历史记录）**：底部导航改为 `总览 / 训练 / 动作 / 记录`（v1.2.2 起把「训练」改名为「计划」并拆分总览/计划职责）。总览围绕“今天想练什么”展开：自由训练、单日推荐计划、今日状态、近 7 天负荷、身体趋势；记录中心用二级标签分为训练、身体、饮食、伤病。旧路由 `#body`、`#guide`、`#load` 等仍可重定向。
- **推荐计划库（15 个单日计划）**：胸 / 肩 / 背 / 腿 / 核心各 3 个，标 `1 天`；新用户不再默认生成“六练滚动”计划。每个推荐动作带组数、次数范围、休息秒数与 **%1RM 强度范围**。
- **打开推荐计划 = 可编辑的推荐训练**：
  - 进入与自由训练相同的逐组记录界面，预装推荐动作、组数、次数和 `%1RM` 起始重量；
  - 设置 1RM 后按 `1RM × 低端%` 预填（2.5 kg 取整），次数取上限；每组重量、次数、完成 ✓ 可直接改，也可加组、删组、复制组；
  - 只统计已完成组的容量；未完成组不计。完成记录包含每个动作每一组的实际重量/次数/完成状态、推荐目标、`volumeKg`、`workingSets`；
  - 训练记录页新增「看每组明细」，可查看每动作每组的实际数据与容量；
  - 训练时长继续手填，没有训练计时按钮；顶部组间休息计时保留。
- **1RM / PR**：动作详情新增 `My 1RM / PR` 卡片，可手动保存 1RM；完成训练后按 Epley 公式估算 1RM，超过已有记录超过 1% 则更新为估算 PR，并保存来源组；指南新增「强度」文章解释 1RM、%1RM、PR、训练效果区间与安全边界。
- **动作库 108 → 216**：v1.2.0 新增 38 个变式 + 54 个动作（胸 6、肩 6、背 6、肱二头 5、肱三头 5、小臂 5、核心 6、臀 5、腿 10）；v1.2.1 再加 16 个 HIIT 动作。共 216 个动作，全部有图片、解剖映射与指南主要归入。图片来自 Free Exercise DB（裁切压缩后嵌入）；无合适实拍的动作使用原创 AI 矢量示意图（v1.2.0 的 4 张 + v1.2.1 的 6 张）。
- **指南按解剖学拆分并扩充**：
  - `臀` 与 `腿` 分开；手臂拆成 `肱二头`、`肱三头`、`小臂`；新增 `有氧` 页；
  - 总纲新增“指南索引规则”；胸/肩/背/核心补充纤维分区、协同肌与证据边界；肱二头/肱三头/小臂/臀/腿新增起止、功能、长度—张力、动作选择与训练应用；
- 指南标签顺序：`总纲 / 胸 / 肩 / 背 / 肱二头 / 肱三头 / 小臂 / 核心 / 臀 / 腿 / 有氧 / HIIT / 强度 / 呼吸 / 供能 / 蛋白质`。
- **新的部位 ↔ 动作逻辑索引**：
  - 动作详情新增 `GUIDE INDEX`：列出主要归入的肌束/分区（可点击跳转指南）与协同/参与；
  - 动作库新增 9 个“解剖部位”筛选：胸、肩、背、肱二头肌、肱三头肌、小臂、核心、臀、腿；卡片显示 `主 … · 参与 …`；
  - 搜索支持解剖分区名、肌名与主要发力肌文本；一个动作可以同时出现在多个相关部位；
  - 主要归入来自解剖笔记的分区动作表，协同来自主要发力肌文本的交叉索引；这是教学索引，不是 EMG 实测。
- **默认数据改为 0 / 空**：新用户 `profile` 全空/0，默认伤病记录为空，不再预装个人示例身高体重、目标或伤病。旧版本升级时：未改动过的示例身体资料（24/178/90/1.725/减脂）且没有任何身体记录时才清为 0；旧默认的两条无日志伤病种子会移除；自定义计划、历史、打卡、身体记录等真实数据保留。旧版本备份导入仍按 normalize 处理。
- **饮食单目标因果链**：减脂/维持/增肌由唯一目标控制总热量与宏量；资料不全时显示 “—” 与填写提示，不会用默认身体数据算伪结果；不再有第二组训练类型选择。
- **计划版本与归档、自由训练组复制、去掉计时**：保存/编辑自动生成版本，可看历史版本与归档恢复；自由训练每组可复制到下一行并保持未完成；旧计划训练日仍保留原勾选/主项汇总流程（推荐训练与自由训练已逐组记录）。
- **保留 v1.1.0 能力**：后台休息本地通知、身体记录/围度趋势、原生备份导出、无衬线字体与安全区适配、启动动画。

## 功能总览

- **训练计划**：新建/编辑/删除/归档计划，增删训练日与动作，组数/次数/休息；实时下一练轮换；推荐计划库覆盖 5 个部位。新用户不会自动带“六练”默认计划；v2.1.1 起支持真正删除计划并清理关联草稿/版本而保留历史。
- **自由/推荐训练**：逐组重量、次数、完成记录；复制组；手填时长与整次 RPE，计算 sRPE 与完成组容量；推荐计划带 %1RM 预填。
- **1RM / PR**：手动 1RM 与训练后估算 1RM，带日期、来源与 PR 提示；随备份保存；自动估算 PR 带历史来源引用，编辑/删除训练后可重算；手动 1RM 可清除但不随历史自动变化。
- **训练记录与首页统计**：sRPE 趋势、周负荷、每次训练概要；首页训练统计支持周/月及历史周期；自由/推荐训练可展开「看每组明细」；v2.1.1 起训练历史可编辑日期/时长/RPE/痛感/备注/逐组数据并删除，自动重算统计。
- **动作库**：216 个内置动作 + 自定义动作与图片；按器械类别（含 HIIT）、解剖部位筛选；搜索动作/器械/肌群/解剖分区；GUIDE INDEX 双向索引。
- **解剖与指南**：16 个指南标签，覆盖解剖分区、HIIT、训练强度/PR、呼吸、供能与蛋白质；肌束分区对应动作可点开详情。
- **身体记录**：体重与五项围度的趋势、历史、前后变化；周均变化、BMI、腰高比、腰臀比指标卡；30/90 天/全部范围与区间统计。
- **伤病与饮食**：个人伤病记录（默认空）、饮食目标链与参考示例。
- **组间休息**：30 / 60 / 90 / 120 / 180 秒，暂停、重置、提示音与震动；Android 端支持后台本地通知。
- **数据**：IndexedDB 本地数据库（`moyuan-fitness`，容量远大于 localStorage）；旧 localStorage 数据首次启动自动迁移；JSON 备份导出/导入与预览条数（含身体记录、1RM/PR、打卡、自定义动作等）。
- **界面**：v2.1.1 起 8 套主题（默认活力橙），固定白金色 App 图标，无衬线字体；适配 Android 16 edge-to-edge 状态栏、刘海与底部手势区；硬件返回与预测性返回统一接入。

## 下载安装

1. 打开 [Releases](https://github.com/LBY666-hub/personal-fitness-management/releases)，下载最新 Android 版 APK（`keli-v2.1.2-release.apk`）。
2. 在手机上允许「安装未知来源应用」后安装。要求 Android 8.0+。
3. 如果之前装过旧的 **debug** 测试包：debug 与 release 签名不同，不能直接覆盖。请先在旧版「数据与备份 → 导出全部数据」，卸载旧版，再安装新版本并「导入备份」。
4. 已经装过 release v1.1.0、v1.2.0、v1.2.1、v1.2.2 或 v2.1.1 的，可以直接覆盖升级到 v2.1.2，原有自定义计划、训练历史、身体记录、1RM/PR、草稿和主题设置保留；未改动的旧示例资料/默认伤病会按迁移规则清理。
5. 升级前仍建议先导出一份 JSON 备份。

APK 的 SHA-256 与版本说明分别见 [docs/SHA256SUMS.txt](docs/SHA256SUMS.txt) 和 [docs/release-notes-v2.1.2.md](docs/release-notes-v2.1.2.md)。

**在线网页版**：<https://lby666-hub.github.io/personal-fitness-management/>  
网页版与 Android 版的数据彼此独立（浏览器存储与手机 App 存储不互通）；跨端／换手机请使用 JSON 备份。网页版使用 `moyuan-fitness` 本地数据库，同样会把未改动的旧示例资料迁移为空。

## 数据与备份

- 训练数据保存在 App 私有目录的 IndexedDB（数据库 `moyuan-fitness`，store `kv`，key `state`）；旧版 localStorage 数据首次启动自动迁移。
- **导出**：右上角下载图标 →「导出全部数据」。原生 App 会保存到手机的 `下载/可练/可练_备份_日期_时间.json`；网页版走浏览器下载。导出为完整 state 的 JSON，包含训练、身体记录、1RM/PR、计划、打卡、自定义动作与计划版本。
- **导入**：同一个弹窗点「导入备份」，从系统文件选择器选择以前导出的 JSON；会先显示训练 / 身体记录 / 计划 / 伤病条数预览，确认后覆盖当前数据。
- 卸载 App 或系统设置里「清除数据」会删除本机数据；**换手机或重装前一定先导出备份**。
- 没有后端、分析 SDK 或广告 SDK；核心资源全部内嵌，离线可用。Manifest 中声明了网络访问（Capacitor 模板自带）、通知、振动、精确闹钟权限；不申请存储或相机权限。导出备份使用 MediaStore，不需要存储权限。
- 备份 JSON 含个人资料、训练、身体记录、1RM/PR 和伤病记录，请按个人隐私数据保管。

## 本地构建

### 环境

- Node.js **24+**（Capacitor CLI 9.2.0 要求 `node >= 24.0.0`）
- Android Studio / Android SDK：Platform 37、Build-Tools 37.0.0、Platform-Tools
- JDK：本次构建使用 Android Studio 自带的 JBR 25
- Gradle：9.8.2（由 `gradlew` 自动下载）
- 工程路径必须是纯英文；放在含中文字的目录下时 Android Gradle 插件会拒绝构建。

### 构建

```bash
npm install
npx cap sync android
cd android
./gradlew assembleDebug        # Windows 用 gradlew.bat assembleDebug
```

输出：`android/app/build/outputs/apk/debug/app-debug.apk`

### Release 签名

1. 生成并妥善备份自己的 keystore（**不要提交到 git**）：

```bash
keytool -genkeypair -keystore keli-release.jks -alias keli-release \
  -keyalg RSA -keysize 4096 -validity 10000
```

2. 把 `android/keystore.properties.example` 复制为 `android/keystore.properties`，填入 keystore 路径和密码。
3. 构建：

```bash
cd android
./gradlew assembleRelease      # 或 gradlew.bat assembleRelease
```

输出：`android/app/build/outputs/apk/release/app-release.apk`

- `keystore.properties`、`*.jks`、`*.keystore` 已在 `.gitignore` 中排除。
- 发布新版时 `versionCode` 必须递增；签名密钥一旦丢失，就无法覆盖升级已发布的正式版。
- `gradle/wrapper/gradle-wrapper.properties` 默认使用腾讯云 Gradle 镜像；海外网络可以改回官方地址。
- 仓库里的 `android/app/src/main/assets/public` 等是 `npx cap sync android` 生成的，已被 `.gitignore` 排除；克隆后先执行 `npm install && npx cap sync android`。

在 Android Studio 中打开 `android` 目录（不是仓库根目录）。首次同步会下载 Gradle 插件依赖。

## 项目结构

```text
index.html                     GitHub Pages 在线网页版入口（与 www/index.html 同步）
.nojekyll                      GitHub Pages 原样发布静态文件
www/index.html                 单文件 Web 应用（样式、脚本、数据、图片全部内嵌）
capacitor.config.json          Capacitor 配置（appId、appName、SystemBars 等）
android/                       Capacitor 生成的安卓工程
  app/src/main/java/com/moyuan/fitness/MainActivity.java
  app/src/main/java/com/moyuan/fitness/NativeExport.java    保存备份 + 通知/闹钟桥接
  app/src/main/java/com/moyuan/fitness/RestTimerAlarm.java  结束时刻的精确闹钟
  app/src/main/java/com/moyuan/fitness/RestTimerReceiver.java  发「休息结束」通知
  app/src/main/res/...         橙色哑铃图标、启动图、通知图标、strings、样式
docs/screenshots/              截图（首页 / 推荐计划 / 推荐训练 / 动作库 / 指南）
docs/release-notes-*.md        版本说明
docs/SHA256SUMS.txt            APK 校验值
tools/make_icons.py            重新生成图标与启动背景（Pillow、numpy）
package.json / package-lock.json
android/keystore.properties.example
```

实现要点：

- `capacitor.config.json` 的 SystemBars 使用 `insetsHandling: "native"`、`initialViewportFitValueHint: "cover"`、`style: "DARK"`。网页用 `env(safe-area-inset-*)`（并带可覆盖的 CSS 变量）给顶栏、底部导航、toast、悬浮按钮留出安全区。
- `NativeExport` 向 WebView 注入 `window.KeliNative`：`saveJson` 在 Android 10+ 用 MediaStore 写入公共「下载/可练」目录；`scheduleRestTimer` / `cancelRestTimer` 控制后台休息闹钟，并在 Android 13+ 请求通知权限。
- 休息计时结束时 `RestTimerReceiver` 在通知渠道 `rest_timer` 上发送高优先级通知「休息结束 / 可以开始下一组」，锁屏可见、带默认提示音和振动。
- 网页是单文件；改完 `www/index.html` 后执行 `npx cap sync android` 才会进入 APK。根目录 `index.html` 也需要同步更新（用于 GitHub Pages）。
- 启动动画只在原生 App 中播放（依据 `Capacitor.isNativePlatform()`），浏览器不显示；系统「减少动态效果」时静态显示 Logo。
- 手机端的数据备份入口隐藏了不可靠的「打印当前页」；桌面浏览器仍保留浏览器打印。
- 推荐训练的 %1RM、1RM/PR 与逐组数据都保存在同一个 state 中，随备份 JSON 一起导出/导入。指南与动作索引数据是内嵌静态数据，不依赖网络。

## 版本记录

| 版本 | 平台 | 主要变化 |
|---|---|---|
| **v2.1.2** | Android / 网页 | 图标视觉刷新：陶瓷白 + 金线哑铃；统一 launcher / adaptive / favicon / 应用内 Logo；功能与 v2.1.1 一致 |
| v2.1.1 | Android / 网页 | 设置页与 8 套主题；固定白金色 App 图标与原生 launcher 图标；原生/预测性返回统一；计划永久删除；训练历史编辑/删除与自动 PR 重算；打卡/痛感删除、1RM清除；state v6 |
| v1.2.2 | Android / 网页 | 总览/计划分工；训练统计支持周/月和历史周期；首页训练统计、最近 PR、身体趋势迷你曲线；身体趋势衍生指标与范围统计；备份弹窗显示身体记录数 |
| v1.2.1 | Android / 网页 | 删除工程/提示词式说明文案；新增 HIIT 类别、16 个 HIIT 动作、HIIT 指南页；动作库 216 个 |
| **v1.2.0** | Android / 网页 | 导航与首页重构；15 个带 %1RM 的推荐计划；推荐训练 = 逐组可编辑记录与真实容量；1RM/PR 卡片与指南；动作库 200 个；指南按臀/腿、肱二头/肱三头/小臂拆分并扩充；9 部位解剖索引；默认资料 0/空与安全迁移 |
| v1.1.0 | Android / 网页 | Android：后台休息本地通知、体重／围度趋势、无衬线字体与底纹标签视觉整理；网页版同步更新体重／围度趋势与视觉 |
| v1.0.0 | Android | 首个 release 签名版：更名「可练」、橙色哑铃图标、开机动画、安全区修复、IndexedDB、原生备份导出 |
