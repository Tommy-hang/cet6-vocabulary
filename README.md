# CET-6 FlashMaster 1600 · 大学英语六级核心拓展词汇库

> 面向已具备高中维克多词典基础、临近 CET-6 考试的备考者打造的 **1,600 核心拓展词汇精学系统**（32 个 Unit × 50 词，累计 **2,091 条考义**、含 **482 个一词多义/熟词僻义词**，辐射 **4,500+ 学术词形**）。

🔗 **在线背测网页（GitHub Pages）**：<https://tommy-hang.github.io/cet6-vocabulary/>  
✍️ **直通配套写作 & 翻译语料馆（在线网页）**：<https://tommy-hang.github.io/cet6-writing/>（[仓库](https://github.com/Tommy-hang/cet6-writing)）  
🎯 **直通真题审题与高分逻辑精讲馆（在线网页）**：<https://tommy-hang.github.io/cet6-writing2/>（[仓库](https://github.com/Tommy-hang/cet6-writing2)）

---

## 核心特色

1. **三层精准分级，直击六级真题提分区**：
   - **Tier 1（Unit 01–05，250 词）**：维克多较难核心词 & 六级阅读高频 **⚡熟词僻义** 排雷专项（如 `account / address / harbor / maintain / novel / subscribe / yield` 等）。
   - **Tier 2（Unit 06–21，800 词）**：AWL 学术核心词表差集 & 六级阅读/听力超高频实词。
   - **Tier 3（Unit 22–32，550 词）**：高频核心进阶实词 + 科技 AI、经济金融、法治社科、心理情感、生态环保、医疗健康主题专项词。
2. **词典级单条编纂规格**：
   - 英/美双音标 + 浏览器原生英/美双音朗读；
   - 一词多义标明 `【★高频考义】` 与 `【⚡熟词僻义】`，**每条义项均独立配备六级/学术语境原声例句及自然中译**；
   - 配套近义同义替换、反义词、词形变换与高频搭配。
3. **三合一交互式背测网页（平板/移动端触控深度优化，零依赖纯前端）**：
   - **一键专注模式（隐藏菜单栏）**：点击顶栏 `🧘 专注` 即可完全收起顶栏、底栏与冗余控件进入无干扰全屏刷词（自动启用屏幕防息屏 Wake Lock），随时点击右上角悬浮胶囊或按 `Esc` 退出；
   - **平板触控手势 & 底部拇指评分栏**：支持卡片左右滑动切词、轻触卡片翻面、底部吸底三分评分栏免滚动直达、以及 **一键撤回（↩）** 防误触；
   - **学习地图 & 断点续学**：32 个 Unit 分 Tier 快速筛选、进度条实时可视化，支持一键直达 `⚡ 熟词生义专刷` 与自动记录连续打卡天数；
   - **边背边测三模式**：`闪卡精背` · `四选一速测` · `语境例句拼写填空`（支持渐进字母提示、禁用移动端自动纠错），错词自动回炉巩固；
   - **三套护眼主题 + 字号/语速调节**：支持 `晴昼白 / 暖纸护眼 / 深邃暗夜`、4 档字号与 3 档朗读语速，顶栏直通 **配套写作与翻译语料站**；
   - **全库检索 & 词表遮挡自测**：支持 1,600 词分页浏览、词表内直接遮挡中文自测并即时切换掌握状态；
   - **本地持久化 + JSON 导入/导出备份**：学习进度保存在浏览器 `localStorage`，支持随时导出备份换设备恢复。
4. **开箱即用的多端配套资料**：
   - **4 份 Anki 闪卡 CSV**（UTF-8-BOM，含 HTML 排版与 `Unit/Tier` 标签）；
   - **3 份英文遮挡自测表**（适合打印或平板自测）；
   - **32 份结构化 Markdown 精读手册** + **12 组阅读同义替换矩阵 & 30 组核心词根词缀速查**。

---

## 仓库目录结构

```text
cet6-vocabulary/
├── index.html                           # CET-6 FlashMaster 1600 交互式背测网页（GitHub Pages 入口）
├── data/
│   ├── manifest_1600.json               # 32 Unit × 50 词 = 1,600 唯一主词清单
│   ├── unit_01.json ~ unit_32.json      # 32 个结构化词汇 JSON 源文件
│   └── vocab_bundle.js                  # 编译生成的前端离线词库包
├── scripts/
│   └── build_vocab.py                   # 校验脚本 & 全套产出物一键编译器
├── docs/
│   ├── 00_词汇库总索引.md                 # 全库 32 Unit 总导航
│   ├── 04_阅读黄金同义替换与词根速查.md      # 12 组同义替换矩阵 + 30 组高频词根词缀
│   ├── 01_维克多较难词与熟词生义/           # Tier 1（Unit 01–05）
│   ├── 02_AWL学术核心与真题超高频/         # Tier 2（Unit 06–21）
│   └── 03_高频进阶与八大主题词/            # Tier 3（Unit 22–32）
├── anki/                                # 4 份 Anki 闪卡 CSV 导入包
└── checklists/                          # 3 份英文遮挡自测表
```

---

## 快速使用指南

### 1. 直接在线背测
访问 **<https://tommy-hang.github.io/cet6-vocabulary/>**（或克隆后直接双击根目录 `index.html`）。

**键盘快捷键**（桌面端 / 外接平板键盘）：
- `Space`：翻面 / 进入下一题
- `1` / `2` / `3`：闪卡模式标记 `陌生` / `模糊` / `已掌握`；四选一模式按 `1`–`4` 直接选 A–D
- `A` / `U`：朗读英音 / 美音
- `←` / `→`：上一词 / 下一词
- `Z`：撤回上一条评分
- `Shift+F` / `Esc`：进入 / 退出专注模式

**平板 / 移动端手势**：
- **轻触卡片**翻面 · **左滑**下一词 · **右滑**上一词 · 顶栏点击 **`🧘 专注`** 隐藏菜单栏进入沉浸刷词（建议在 Safari / Chrome 点击「添加到主屏幕」获得原生应用全屏体验）。

### 2. 导入 Anki 闪卡
1. 下载 `anki/` 目录下的任意 CSV 文件（推荐全量 `CET6_全部1600核心拓展词_Anki导入.csv` 或分层卡包）。
2. 打开 Anki → `文件` → `导入` → 选择 CSV 文件。
3. 字段分隔符选 `逗号`，勾选 **允许在字段中使用 HTML**，依次映射到 `正面`、`背面`、`标签` 后点击导入。

### 3. 本地校验与重新编译
如需增改 `data/unit_XX.json` 词条并同步重新生成全部 Markdown、Anki CSV、自测表与前端数据包：

```bash
python scripts/build_vocab.py
```

仅执行严格校验（检查重复词、音标、释义与例句完整性）：

```bash
python scripts/build_vocab.py --check
```

---

## 版权与许可协议（License & Copyright）

[![License: CC BY-NC-ND 4.0](https://img.shields.io/badge/Content%20License-CC%20BY--NC--ND%204.0-lightgrey.svg)](https://creativecommons.org/licenses/by-nc-nd/4.0/deed.zh-hans) ![Code: All Rights Reserved](https://img.shields.io/badge/Code-All%20Rights%20Reserved-red.svg)

本项目采用 **双许可保护策略**（详见根目录 [LICENSE](LICENSE)）：

- **教程与词库内容（`docs/`、`data/`、`anki/`、`checklists/`、`README.md`）**：采用 **[CC BY-NC-ND 4.0（署名-非商业性使用-禁止演绎）](https://creativecommons.org/licenses/by-nc-nd/4.0/deed.zh-hans)** 许可协议。欢迎个人备考者免费学习与原样分享（**必须署名 `Tommy-hang` 并附本仓库与站点链接**），**严禁任何形式的商业售卖、付费课程/付费群引流及未授权改写、去署名或重新打包分发**。
- **网页前端与脚本代码（`index.html`、`scripts/`、`.github/`）**：**Copyright © 2026 Tommy-hang. All Rights Reserved（保留所有权利）**。个人用户可通过官方站点免费在线使用；未经作者书面授权，禁止复制、修改、重新托管、二次分发或商用。
- **第三方考纲引文声明**：涉及的 CET-6 考纲及历年考试相关表述版权归原命题机构（教育部教育考试院）所有，仅作非商业学习研究之用。
