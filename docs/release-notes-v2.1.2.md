# 可练 Android v2.1.2 版本说明

发布日期：2026-12-27

v2.1.2 是 **图标 / 品牌视觉刷新** 版本：把 v2.1.1 的「高饱和满版金黄 + 白线哑铃」改成 **陶瓷白 + 金线哑铃**。功能、数据模型与数据库不变；可从 v2.1.1 直接覆盖升级。

## 变更内容

### 陶瓷白 · 金线图标

- 背景：陶瓷釉白，带很轻的暖白釉面渐变（白 → 暖白 → 陶瓷灰白），不再使用满版高饱和黄色。
- 主图形：一整枚哑铃全部用古金 / 香槟金线绘制；没有暖墨部分、没有额外字。
- 线条颜色：顶部亮香槟金 `#CAA45C` → 中段古金 `#A87E37` → 底部深金 `#805D25`。
- 背景上保留极轻的釉面高光、右下暖灰和一圈细釉边，避免白色图标在白桌面消失。
- 统一应用范围：
  - Android launcher legacy / round / adaptive foreground PNG（5 个 density，覆盖全部 mipmap 资源）
  - adaptive icon 背景渐变：`#FFFFFF → #F8F4EC → #ECE5D9`
  - 网页 favicon（圆形陶瓷白 + 金线）
  - 应用内顶栏品牌 Logo（`.seal`）改为陶瓷白圆底 + 金线哑铃
- 启动 Splash 仍保留品牌橙色；其中白线哑铃随同新的几何比例微调，未改成陶瓷底。陶瓷白只用于桌面图标、favicon 与顶栏 Logo。
- 图标不随 8 套主题变化（仍是固定品牌图标）。

### 保持不变

- state 版本 6；数据库 `moyuan-fitness` 不变。
- 设置页、8 套主题、原生/预测性返回、计划永久删除、记录编辑/删除、PR 重算等 v2.1.1 功能不变。
- 签名、包名、minSdk 26、targetSdk 37 不变。

## 版本与签名

- `versionCode 10 / versionName 2.1.2`；包名 `com.moyuan.fitness`
- minSdk 26（Android 8.0+），targetSdk 37
- release 正式签名，证书 CN=Keli，SHA-256 `02f563f5c48a19ce300d8009f04180aa5d23fff2bfd96aeb67a6e96b32c5900c`（与历史版本一致）
- APK 大小：**14,486,121 字节**
- APK SHA-256：**`C198575EE2E0C45D6FB75A7ED93444218A2845F46502C268D66CD66F5AD4875E`**

## 验证

- 自动化：`test-v211-ui.cjs` 全通过；`test-v211-crud.cjs` 全通过；`test-production-v12.cjs` 全通过；无 pageerror。
- 生产 HTML 标题 `可练`，brand-sub `v2.1.2`，生产数据库 `moyuan-fitness`，state 6；`www/index.html` 与 Android assets 内 HTML SHA 一致。
- Gradle `assembleRelease`：`BUILD SUCCESSFUL`；`aapt` 确认 versionCode 10 / versionName 2.1.2；V2 签名通过且证书与 v1.2.2 / v2.1.1 一致。
- 真机（Redmi K60 Pro，Android 16）：
  - 从 v2.1.1（versionCode 9）覆盖安装到 v2.1.2（versionCode 10）：`Success`；
  - 旧数据保留（首页仍显示 420 sRPE、1 次训练、60 分钟、继续自由训练草稿）；
  - 系统「应用信息」页确认版本 2.1.2，并显示新的陶瓷白 + 金线 launcher 图标；
  - 打开 App 后顶栏品牌 Logo 为陶瓷白圆底 + 金线哑铃，原主题（活力橙）保留；
  - 首页仍能正常加载，页面无异常。
- 真机截图：
  - `phone-v212-home.png` / `phone-v212-final-home.png`
  - `phone-v212-app-info.png`（系统应用信息：版本 2.1.2 + 新图标）
- 自动化/真机取证文件归档于项目工作区 `process/截图与预览/v2.1.2-真机/`。

## 说明

- 图标以陶瓷白金线 SVG 提案为源，按 Android adaptive safe zone 与 5 个 density 栅格化；后续若继续微调，从该 SVG 出发。
- 陶瓷白是暖纸白，不是偏冷的蓝白；金线是偏古金 / 香槟金，不是亮柠檬金。
- 这是 v2.1.2 的全部变更；未加入 v2.1.1 尚未实现的撤销 Toast、补记月历、自动本地快照、主题跟随系统。
