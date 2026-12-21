# 可练（Keli）· 个人健身管理系统

**当前版本：v1.1.0（Android 版 / 网页版同步更新）**

可练是一个**本地优先、离线可用**的训练记录应用：自定义计划、动作库、自由训练、sRPE 负荷、伤病痛感、饮食参考、体重围度趋势，数据只保存在设备本地，不上传服务器。

它从一份离线单文件 HTML 发展而来（此前的网页版版本为 v3.2.0）：网页版可以直接在浏览器打开；Android 版用 Capacitor 把同一份 Web 应用封装成原生应用，并补上了后台休息提醒、原生备份导出和正式签名。本次网页版也同步更新了身体记录、字体和界面。

[在线网页版](https://lby666-hub.github.io/personal-fitness-management/) · [下载 Android 版](https://github.com/LBY666-hub/personal-fitness-management/releases/latest) · [版本总览](https://github.com/LBY666-hub/personal-fitness-management/releases)

| 首页 | 身体趋势 | 组间休息 |
|:---:|:---:|:---:|
| ![首页](docs/screenshots/home.png) | ![身体趋势](docs/screenshots/body.png) | ![组间休息](docs/screenshots/timer.png) |

| 历史记录 | 启动动画 | 图标 |
|:---:|:---:|:---:|
| ![历史记录](docs/screenshots/body-history.png) | ![启动动画](docs/screenshots/boot.png) | ![图标](docs/screenshots/icon.png) |

## Android v1.1.0 更新内容

- **组间休息后台本地通知**：用 Android `AlarmManager` + 通知渠道 `rest_timer`，锁屏、切到后台或打开其他应用时，计时结束也会弹出系统通知并响铃／震动。暂停、重置、改时长会取消还未触发的提醒；Android 13+ 首次启动计时会请求通知权限。回到 App 时页面计时器会按结束时间自动对上剩余秒数。
- **体重、围度趋势**：新增「身体记录」页。可按日期记录体重、腰围、臀围、胸围、臂围、大腿围，支持编辑和删除；有 SVG 趋势图、近 30 天变化、历史列表。保存体重会同步到饮食计算的体重资料。数据随备份 JSON 一起保存和恢复。
- **视觉整理**：全局字体从宋体／衬线体换成 MiSans / HarmonyOS Sans / Noto Sans / 微软雅黑 无衬线字体；首页主标题去掉装饰性标点，用底纹标签表达「训练重点 / 动作数 / 组数」等信息；小标题、指标卡、历史记录也使用浅色底纹区分层级。
- **保留的 v1.0.0 能力**：橙色渐变底 + 白色线条哑铃图标、启动时逐笔画出哑铃的开机动画、Android 16 edge-to-edge 安全区适配、IndexedDB 本地存储、备份导出到 `下载/可练/`、导入备份、release 签名。

> 注意：Android 端「组间休息后台通知」需要首次启动计时时允许通知权限（Android 13+）。如果拒绝，只在 App 内计时，锁屏后可能不会响。

## 功能总览

- **训练计划**：默认「六练滚动 · 护肩版」，可新建、编辑、删除计划；增删训练日、调整动作顺序和组数／次数／休息；实时的「下一练」轮换。
- **动作库**：108 个内置动作（固定器械、自由重量、自重核心、心肺）+ 自定义动作和图片；关键词搜索、器械／肌群筛选；动作的解剖原理卡和对应解剖文章。
- **训练记录**：按训练日打卡，记录时长、整次 RPE、sRPE、主项重量 × 次数 × 组数、肩腕痛感；支持不按计划的自由训练。
- **指南**：解剖、负荷、伤病、饮食四个分段；10 篇解剖笔记、46 个肌束／区域卡片、sRPE 趋势、伤病和饮食参考。
- **身体记录**：体重与五项围度的趋势、历史、前后变化。
- **组间休息**：30 / 60 / 90 / 120 / 180 秒，暂停、重置、提示音与震动；原生端增加后台本地通知。
- **数据**：IndexedDB 本地数据库（容量远大于 localStorage）；旧 localStorage 数据首次启动自动迁移；备份导出为 JSON，导入时可预览条数。
- **界面**：橙色主题、无衬线字体、底纹标签；适配 Android 16 的状态栏、刘海与底部手势区。

## 下载安装

1. 打开 [Releases](https://github.com/LBY666-hub/personal-fitness-management/releases)，下载最新 Android 版 APK（`keli-v1.1.0-release.apk`）。
2. 在手机上允许「安装未知来源应用」后安装。要求 Android 8.0+。
3. 如果之前装过旧的 **debug** 测试包：debug 与 release 签名不同，不能直接覆盖。请先在旧版「数据与备份 → 导出全部数据」，卸载旧版，再安装新版本并「导入备份」。
4. 已经装过 release v1.0.0 的，可以直接覆盖升级到 v1.1.0，原有数据保留。

**在线网页版**：[https://lby666-hub.github.io/personal-fitness-management/](https://lby666-hub.github.io/personal-fitness-management/)  
网页版与 Android 版的数据彼此独立（浏览器存储与手机 App 存储不互通）；跨端／换手机请使用 JSON 备份。

## 数据与备份

- 训练数据保存在 App 私有目录的 IndexedDB（数据库 `moyuan-fitness`，store `kv`，key `state`）；旧版 localStorage 数据首次启动自动迁移。
- **导出**：右上角下载图标 →「导出全部数据」。原生 App 会保存到手机的 `下载/可练/可练_备份_日期_时间.json`；网页版走浏览器下载。
- **导入**：同一个弹窗点「导入备份」，从系统文件选择器选择以前导出的 JSON；会先显示条数预览，确认后覆盖当前数据。
- 卸载 App 或系统设置里「清除数据」会删除本机数据；**换手机或重装前一定先导出备份**。
- 没有后端、分析 SDK 或广告 SDK；核心资源全部内嵌，离线可用。Manifest 中声明了网络访问（Capacitor 模板自带）、通知、振动、精确闹钟权限；不申请存储或相机权限。导出备份使用 MediaStore，不需要存储权限。
- 备份 JSON 含身体资料、训练和伤病记录，请按个人隐私数据保管。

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
- `gradle/wrapper/gradle-wrapper.properties` 默认使用腾讯云 Gradle 镜像（开发环境访问 `services.gradle.org` 会跳到 GitHub 导致失败）；海外网络可以改回官方地址。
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
  app/src/main/res/...         橙色哑铃图标、橙色启动图、通知图标、strings、样式
docs/screenshots/              实机截图（首页 / 身体趋势 / 历史记录 / 组间休息 / 启动动画 / 图标）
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

## 版本记录

| 版本 | 平台 | 主要变化 |
|---|---|---|
| **v1.1.0** | Android / 网页 | Android：后台休息本地通知、体重／围度趋势、无衬线字体与底纹标签视觉整理；网页版同步更新体重／围度趋势与视觉 |
| v1.0.0 | Android | 首个 release 签名版：更名「可练」、橙色哑铃图标、开机动画、安全区修复、IndexedDB、原生备份导出 |
| v3.2.0 | 网页 | 恢复橙色主视觉总览；108 个动作；10 篇解剖笔记、10 张解剖图、46 个肌束分区 |
| v3.1.0 | 网页 | 公式饮食；自由训练；自定义动作与图片上传 |
| v3.0.0 | 网页 | 活力橙改版；新建／编辑计划；sRPE 负荷；伤病与饮食 |
| v2.0.0 | 网页 | 早期六练滚动训练台 |

更早的网页版源码和说明保留在 git tag `v2.0.0`、`v3.0.0`、`v3.1.0`、`v3.2.0` 中；Android 版本使用 `android-v*` 标签。

## 已知限制 / 后续路线

- 目前是 **小范围测试版**，不计划上架应用商店；没有正式隐私政策、备案或软著等上架材料。
- 后台休息通知依赖系统通知权限。若在系统设置里关闭「可练」的通知、开启勿扰模式，或系统深度省电策略限制后台，提醒可能不响。精确闹钟权限（`USE_EXACT_ALARM`）已声明，在部分深度定制系统上仍可能被修改。
- **体重／围度趋势**是手动记录，不会自动同步体重秤或手环；目前支持体重、腰围、臀围、胸围、臂围、大腿围。
- 不支持云同步、账号、多设备自动同步；跨设备请用 JSON 备份／导入。没有相机拍照入口。
- 还没有做多语言、深色模式、平板专门布局。
- 网页版与 Android 版数据互不相通，需要手动导出／导入。
- 本仓库暂未添加开源许可证文件；公开仓库前请先决定授权方式。

## 第三方素材与许可

- 内置动作照片来自 [Free Exercise DB](https://github.com/yuhonas/free-exercise-db)，应用内已做文字标注。
- 解剖图来自使用者的运动解剖学视频笔记（原作者「好人松松」「小崔的健身笔记」），**原说明注明仅用于个人训练参考**。
- 涉及健康与训练的内容不替代医学诊断；胸痛、晕厥、异常气短、关节肿胀或麻木无力时停止训练并及时就医。
- 其余训练文案、饮食计算和界面代码来自本项目。
