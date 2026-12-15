# Knowledge Video Motion · 知识与口播剪辑动效库

**持续更新中 · 2026-12-15**　共 83 个可编辑示例，包含 73 个主编号和 10 个变体。每个示例都有 3 到 5 秒的 MP4 预览。

把口播稿、字幕或录屏交给 Skill，它会按句判断什么时候留真人、什么时候切录屏、哪些词值得强调，并给出入场时机和画面停点。适合知识讲解、AI 工具教程、产品对比和录屏演示。没有真人时，主画面可以换成商品、操作界面或纯信息图。

[按场景选动效](动效选用目录.md) · [按文案选镜头](references/script-motion-routing.md) · [查看可编辑源码](references/effects-index.md) · [下载轻量源码包](https://github.com/wenquancheng093-tech/knowledge-video-motion/raw/refs/heads/main/downloads/video-motion-editor.zip)

## 看六个示例

| 围绕人物介绍工具 | 输入后展开结果 | 轮流展示三个方案 |
|:---:|:---:|:---:|
| [![多张卡片从人物前后绕过](demos/gallery/TH-024-deck.gif)](demos/TH-024-deck-preview.mp4) | [![按钮展开成输入框和结果卡](demos/gallery/TH-047.gif)](demos/TH-047-preview.mp4) | [![三张卡片轮换至中间](demos/gallery/TH-004-center.gif)](demos/TH-004-center-preview.mp4) |
| [TH-024-deck · 卡片环绕](references/presenter-scenes.md#th-024-deck) | [TH-047 · 按钮展开成结果卡](references/continuity.md#th-047) | [TH-004-center · 三卡轮换](references/continuity.md#th-004-center) |
| **从成片讲回工程** | **在转折处更换关键词** | **把分镜放到时间线上** |
| [![成片缩回剪辑时间线](demos/gallery/TH-035.gif)](demos/TH-035-preview.mp4) | [![新词将旧词推出](demos/gallery/TH-022.gif)](demos/TH-022-preview.mp4) | [![三张分镜卡依次落轨](demos/gallery/TH-050.gif)](demos/TH-050-preview.mp4) |
| [TH-035 · 反拉进时间线](references/ai-editing-cues.md#th-035) | [TH-022 · 关键词碰撞替换](references/caption-trio.md) | [TH-050 · 分镜卡依次落轨](references/continuity.md#th-050) |

这次在原有 **23 个 FX 知识排版示例**的基础上，加入 **60 个 TH 口播与录屏示例**。最新一组包括[同轮廓匹配切、按钮展开、逐帧播放、盲测揭晓、分镜落轨和三个变体](references/continuity.md)。[TH-049 盲测](demos/TH-049-preview.mp4)请打开声音，先听 A、B，再看答案。

## 怎么用

### 先给一段文案

> 调用 knowledge-video-motion。这是 9:16 的 AI 教程，我有真人口播和电脑录屏。文案是“以前我得一句句删口头禅。现在把录音拖进来，点击识别，先试听，再删掉多余的词。”请按原句排镜头，写清哪句切录屏、哪个词触发动效、最后停在哪里。成片里去掉示例编号和解释小字。

| 听到哪句 | 画面怎么剪 | 停在哪里 |
|---|---|---|
| 以前我得一句句删 | 留真人讲问题，TH-016 | 让观众听完痛点 |
| 把录音拖进来 | TH-001，人物让位，录屏接管主画面 | 真实文件出现在导入区 |
| 点击识别 | TH-008，从全局切到控件近景 | 保留按钮响应和识别结果 |
| 先试听，再删掉多余的词 | 先播放原声，再用 TH-036 说明删词和波形的对应关系 | 保留剪点前后各一小段声音，检查语义是否完整 |

只有文案时用触发词定位。有实际录音后再定帧。预览长度只用于挑选动作，成片按口播节奏和阅读量调整。能否直接导出视频或工程取决于运行环境和素材。

### 安装与更新

在 Codex 中使用完整版，首次安装运行

```sh
git clone https://github.com/wenquancheng093-tech/knowledge-video-motion.git ~/.codex/skills/knowledge-video-motion
```

之前用 Git 安装过的用户可在保留好本地改动后更新

```sh
git -C ~/.codex/skills/knowledge-video-motion pull --ff-only
```

新会话里继续调用 `knowledge-video-motion`。如需向支持上传 Skill ZIP 的工具导入源码，可下载[轻量包](downloads/video-motion-editor.zip)，包内标识为 `video-motion-editor`。两版用同一套编号。轻量包省去 MP4 和原版 FX 工程，保留全部 83 个可编辑示例的源码和选用规则。两版任选其一即可。

### 浏览与编辑

克隆或解压完整仓库后，在浏览器中打开 [examples/index.html](examples/index.html)。GitHub 网页里点 HTML 会看到源码，下载到本地后即可离线选片。可以搜“预算”“录屏”“盲测”，也可以按编号找同组变体。

| 目标 | 打开哪里 |
|---|---|
| 选动作，查看应用场景和注意点 | [四列目录与 MP4](动效选用目录.md) |
| 改 48 个网页示例的文字和动画 | [网页示例](examples/web/) · [使用说明](references/local-use.md) |
| 编辑 14 个人物场景，换文案或预览透明人像 | [人物选片台](examples/presenter/index.html) · [导出步骤](references/presenter-scenes.md#edit) |
| 修改 21 个 Python 示例 | [本地渲染](references/local-use.md) · [八个新示例](references/continuity.md) |
| 使用原有 23 个 FX 的 HyperFrames 工程 | [原版工程与数据文件](examples/README.md) · [配方卡](references/recipes/) |
| 根据画幅、人像、商品和旁白重新排版 | [主体适配](references/adaptation-guide.md) · [人像小窗](references/speaker-float.md) |
| 批量查询编号、源码和预览 | [JSON 目录](references/catalog.json) · [命令行检索](scripts/motions.py) |

目前有 82 个横屏预览和 [1 个竖屏预览](demos/TH-004-portrait-preview.mp4)。横竖屏适配时应重新安排阅读顺序和安全区。示例中的人物、价格、数据和界面均为示意，正式制作请替换成已核实的素材。

[Skill 指令](SKILL.md) · [新增示范规范](references/demo-standard.md) · [第三方依赖](THIRD_PARTY.md) · [MIT License](LICENSE)

公开版仅含抽象剪辑方法、自制图形与演示，不收录对标原片、原作者工程或私人收集链接。
