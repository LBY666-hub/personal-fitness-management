# 可练 Android v2.1.1 版本说明

发布日期：2026-12-27

v2.1.1 是设置/主题、返回体验与记录编辑删除能力的大版本更新。state 升级到版本 6；数据库仍为 `moyuan-fitness`，旧 v5 状态与旧备份会自动迁移/规范化。可直接从 v1.2.2 / v1.2.1 / v1.2.0 / v1.1.0 覆盖升级。

## 更新内容

### 1. 设置页与备份入口

- 顶栏保留「组间休息计时」按钮，位置与行为不变。
- 原备份下载图标改为齿轮「设置」。
- 新增完整设置页 `#settings`：
  - **外观主题**：8 套主题卡片，选择后立即应用并自动保存；
  - **数据与备份**：数据条数、存储状态、上次导出备份时间、导出全部数据、导入备份、清空全部数据；
  - **关于**：版本与本地数据说明。
- 原记录页“本地备份”卡仍保留为备用入口；主要入口在设置页。

### 2. 8 套主题（CSS 语义 token）

- 主题：**活力橙**（默认）、**曜石黑**、**藏青**、**雾蓝**、**豆沙**、**鼠尾草**、**奶油多巴胺**、**极光霓虹**。
- “莫代尔”按“莫兰迪”低饱和灰调实现。
- 语义 token 覆盖页面、卡片、弹窗、文字、边框、强调色、主按钮、训练统计、首页模块、图表标签等；动作照片不染色。
- 主题选择：
  - 立即生效；
  - 写入 `state.settings.theme`（IndexedDB）；
  - 同时写 `localStorage` 主题镜像，启动时在首屏渲染前应用，避免闪回默认主题；
  - 退出 App、强制停止、重启手机、覆盖升级后保持上次主题；
  - 旧备份没有 `settings.theme` 时保留当前设备主题，不强制重置。
- 每个主题包含深色/浅色的 system color-scheme、状态栏/theme-color 适配。
- 主题选择不会改变数据内容。

### 3. 固定白金色 App 图标

- 应用内 Logo（顶栏品牌图标）与 favicon 改成**高饱和白金色渐变 + 白色哑铃**，不跟随主题变化。
- Android 原生 launcher 图标资源同步改成固定白金色：
  - `mipmap-*/ic_launcher*.png` 重新生成；
  - adaptive icon 背景渐变 `#FFF8D6 → #FFD400 → #FFB300`；
  - `values/ic_launcher_background.xml` 设为 `#FFD400`。
- 启动 Splash 仍保留品牌橙色；桌面/应用内品牌图标固定白金色。
- 不使用 activity-alias 动态换图标，功能边界更简单、没有启动器重载风险。

### 4. 返回逻辑与 Android 返回桥接

- 路由状态机：底部/顶部 tab 使用 replace，子页面使用 push。
- 子页面返回上一个界面，而不是退出或回到默认总览。
- 弹窗/计时器打开时返回键优先关闭弹层。
- 直接通过 `#hash` 打开子页面时，自动在历史中补父级页面，返回不会退出 App。
- 在 tab 根页面：第一次返回显示「再按一次返回桌面」，短时间内第二次才真正退出（移动到后台）。
- 浏览器返回恢复先前页面并尝试恢复滚动位置。
- Android 原生接入：
  - `MainActivity.onBackPressed()` 处理旧版返回键；
  - Android 13+ 注册 `OnBackInvokedCallback`（Manifest 开启 `android:enableOnBackInvokedCallback="true"`），处理预测性返回；
  - 统一调用网页 `window.__KELI_BACK_HANDLER__`，网页返回 false 时兜底；
  - `KeliNative.exitApp()` 在双击根页返回时调用 `moveTaskToBack(true)`，保留任务状态。
- 设置页有可见「← 返回」链接，遵循同一返回栈。

### 5. 我的计划永久删除

- 「我的计划」卡片新增「删除」操作（与管理并排）。
- 永久删除前弹确认框，说明影响范围与不可撤销。
- 删除时同时清理：
  - 计划本体；
  - 该计划的 `planVersions` 与 `planArchive`；
  - 该计划的 `drafts`、`done`、`nextByPlan` 记录。
- **训练历史保留**，不删除；历史仍可查看。
- 当前激活计划被删时自动切到下一个计划；没有剩余计划则 `activePlanId=null`。
- 允许删除最后一个计划；计划页空状态正常。
- 原有「归档计划」仍保留，归档与删除语义不同。

### 6. 记录修改与删除

- **每日状态打卡**：可按日期编辑；新增「删除当天」。
  - 删除只移除所选日期打卡，不影响训练记录。
- **单日伤病痛感**：可按日期编辑；新增「删除这天痛感」。
  - 只移除所选日期痛感与备注，伤病本身保留。
- **手动 1RM / PR**：动作详情新增「清除 1RM」，确认后删除该动作的 1RM 记录。
- **身体记录**：保留原有编辑/删除；新增日期冲突保护：编辑到已有身体记录的日期时拒绝并提示，不产生同日重复。
- **训练历史**：新增「编辑 / 删除」：
  - 可改日期、时长、整次 RPE、右肩/右腕痛感、备注、已有逐组重量/次数/完成状态；
  - 自动重算 sRPE、完成组数、总容量、历史日期排序；
  - 旧计划无逐组明细的历史支持改主项重量、次数、组数，重算主项容量；
  - 删除/编辑不会调整计划轮换或 `nextByPlan`；
  - 编辑训练不会自动重写“手动 1RM”记录。
- **自动估算 1RM / PR 一致性**：
  - 新生成的估算 PR 带 `historyId` 指向来源训练；
  - 编辑/删除带该来源的训练后，按剩余详细训练历史重新计算对应自动 PR；
  - 若没有剩余可估算数据则移除该自动 PR；
  - 手动 1RM 不参与自动重算；
  - 旧数据没有 `historyId` 时仍可读取；旧估算 PR 在没有可重算信息时不会被随意清除（仅对受影响动作且 source=estimated 的现存记录执行重算）。
- 删除与编辑使用统一的确认弹层（危险操作 `.btn-danger`），保存后立即持久化并重渲染当前页。
- 搜索/选择器/各类旧功能不变。

### 7. 数据模型与兼容

- `state.version`：**6**（fresh / normalize / DB record / export 均升级）。
- 新增：
  - `settings.theme`；
  - `oneRm[exerciseId].historyId`（可选，仅估算记录）。
- 旧 v5 备份/状态可导入：`settings` 缺失时默认主题 orange，导入时若备份无主题则保留当前设备主题。
- 数据库仍为 `moyuan-fitness`，store `kv`、key `state`；无需额外数据迁移步骤。
- 本轮未实现的设计扩展：删除撤销 Toast、补记月历、自动本地快照、主题跟随系统；这些不在 v2.1.1 范围内。

## 版本与签名

- `versionCode 9 / versionName 2.1.1`；包名 `com.moyuan.fitness`
- minSdk 26（Android 8.0+），targetSdk 37
- release 正式签名，证书 CN=Keli，SHA-256 `02f563f5c48a19ce300d8009f04180aa5d23fff2bfd96aeb67a6e96b32c5900c`（与历史版本同一证书）
- APK 大小：**14,472,561 字节**
- APK SHA-256：**`275F0B339021ACA6B4797FE273A3DDA921A97FD52A232B3474D2463DA036A56C`**

## 验证

### 自动化（Chrome / Playwright，无 pageerror）

- `test-v211-ui.cjs`：顶栏齿轮/休息计时保留、8 主题、默认 orange、刷新持久化、固定白金色 seal（不同主题 computed background 完全相同）、设置返回、overview→body 返回、推荐训练返回计划、弹窗优先、tab 根页双击提示、深链父级兜底、浏览器返回。
- `test-v211-crud.cjs`：计划永久删除与级联清理（保留历史）、删除最后一个计划、打卡删除、单日痛感删除、1RM 清除、身体日期冲突、训练历史编辑/删除、sRPE/容量/完成组数重算、估算 PR 重算与删除、空历史页。
- `test-production-v12.cjs`：v2.1.1 生产 HTML、version 6、生产数据库、216 动作/HIIT、旧数据迁移与默认值清理均通过。
- v1.2.x 回归（v122、v123-body、v124-home、v125-stats、v126-backup、v12b/c/d/e、v121、v123-backdate）已同步适配导航/备份入口变化并通过。

### Android 构建

- `cap sync android` 成功；`www/index.html` 与 `android/app/src/main/assets/public/index.html` 哈希一致。
- `gradlew assembleRelease`：`BUILD SUCCESSFUL`；构建过程中 native back / Manifest / launcher icon 改动均编译通过。
- `aapt`：versionCode 9 / versionName 2.1.1；targetSdk 37。
- `apksigner`：V2 通过，证书 SHA-256 与历史版本一致。

### 真机（Redmi K60 Pro，Android 16）

- 从 v1.2.2（versionCode 8）通过 `adb install -r` 覆盖安装到 v2.1.1（versionCode 9）：`Success`，`dumpsys package` 确认 versionCode 9 / versionName 2.1.1。
- 数据保留：旧训练 420 sRPE、1 次训练、继续自由训练草稿等原本数据仍可见；状态从 v5 正常迁移到 v6。
- 主题：
  - 设置页可选 8 套；
  - 手机切到「曜石黑」后强制停止并从桌面重开，仍是曜石黑；
  - 最后切回默认「活力橙」，停留在总览页；
  - 应用内金色 Logo 在深色/橙色主题下保持不变。
- 原生返回：
  - 从设置按系统返回回到总览，App 留在前台；
  - 在总览根页第一次按返回显示「再按一次返回桌面」，第二次返回桌面（`topResumedActivity` 变为 Launcher）；
  - Manifest predictive back callback 与旧 `onBackPressed` 路径均已接入。
- 真机截图：`process/截图与预览/v2.1.1-真机/`（home、settings、settings-obsidian、reopen（暗色持久化）、back-root-first、back-from-settings、settings-back-orange、final-home-orange）。

## 已知限制

- 设置页主题切换不会改变动作照片、示意图或启动 Splash 的橙色；桌面图标固定白金色，不随主题变化（按需求）。
- 当前真机自动返回只验证了设置返回、根页双击退出；HTML 自动化覆盖了弹窗优先、深链兜底、浏览器返回；真机上实际点开弹窗返回未作为本轮截图证据。
- 未实现撤销 Toast / 补记月历 / 自动本地快照 / 主题跟随系统。
- 主题较深层页面（如部分旧记录页的细小图表/插图）仍可能保留少量暖色细节；主要页面、首页、计划、设置、统计、身体页及主题色已通过视觉检查。
- 尚未上架应用商店；无云同步。
