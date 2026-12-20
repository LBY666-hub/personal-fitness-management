# 墨鸢 · 训练台｜个人健身管理系统（GitHub Pages 静态版）

这个目录可以直接作为 GitHub Pages 的站点根目录。`index.html` 是离线单文件：CSS、JavaScript、61 张动作与封面图全部内嵌，不依赖外部文件或服务器。

## 功能

- 训练计划：默认六练，也可新建/编辑计划，自由设置训练日、组数、次数、休息。
- 动作库：60 个内置动作，含固定器械、自由重量、自重核心、心肺有氧；每项有图片、要点和肩腕注意。可以新增、编辑、删除自定义动作，并上传图片。
- 负荷：训练计时、时长、整次 RPE、sRPE、主项容量、近 7 天与前 4 周周均、8 周趋势。
- 自由训练：不按计划，自己挑动作；每组记录重量、次数与完成状态，自动汇总容量和 sRPE。
- 伤病：右肩/右腕默认记录，可新增、编辑、归档和记录每日痛感；附常见伤病定义。
- 饮食：按年龄、性别、身高、体重、活动量、目标，用 Mifflin–St Jeor 公式计算 BMR、TDEE、热量和三大营养素；饮食类型分综合、增肌、减脂、力量、耐力五类。

## 文件

- `index.html`：完整训练台，打开即用。
- `.nojekyll`：让 GitHub Pages 原样发布静态文件，不经过 Jekyll。

## 发布到 GitHub Pages

1. 在 GitHub 新建一个公开仓库，命名为 `个人健身管理系统`。
2. 把本目录里的 `index.html`、`.nojekyll`（以及可选的 `README.md`）上传到仓库根目录。
3. 打开仓库 **Settings → Pages → Build and deployment**。
4. Source 选 **Deploy from a branch**，Branch 选 `main`，目录选 `/(root)`，点击 **Save**。
5. 等一分钟左右，访问 `https://LBY666-hub.github.io/个人健身管理系统/`（浏览器地址栏可能会把中文显示为百分号编码）。

如果用 Git 命令行，在本目录执行：

```powershell
git remote add origin https://github.com/LBY666-hub/个人健身管理系统.git
git push -u origin main
```

远程仓库还没有创建时，这条命令会失败；先在 GitHub 网页上新建公开仓库即可。

## 数据放在哪

这不是云端数据库，数据只保存在**当前设备的当前浏览器**里：

- 计划、草稿、勾选、打卡、历史与伤病使用 `localStorage`，键名 `moyuan-fitness-v3`。
- 换手机、换浏览器或清站点数据不会自动同步。
- 打开页面右上角「备份」，可以导出 JSON，再到另一台设备导入。
- 如果浏览器禁止本地存储，网页仍能在当前会话里使用，但刷新后会丢；建议用 Chrome、Edge、Safari 等系统浏览器，并允许网站数据。

## 更新页面

重新构建后，覆盖本目录的 `index.html`，提交并推送即可。首次打开会读取旧版 `moyuan-training-hub-v2` 的训练历史和状态打卡，迁移到新版。

构建源码位于上一级目录，入口是 `build_v3.py`。
