# 在本地使用

## 先试一句口播

启用 Skill 后把这段话粘到对话里，或直接换上自己的素材。

> 帮我把这段口播排成 9:16 的镜头表。真人出镜，有电脑录屏。文案是“以前我得一句句删口头禅。现在把录音拖进来，点识别，先试听，再删掉多余的词。”请给每段写清触发词、动效编号、录屏取景、字幕重点和停点。没有必要做动效的地方保留原镜。

能读到素材时再按声音实测时间。看结果里是否出现了「先试听」这个必要步骤，是否保留真实识别结果。没有录屏时应列出需要补的画面。

## 找到案例

解压后保留文件结构。用现代浏览器打开[案例浏览器](../examples/index.html)，输入「录屏」「小窗」「预算」或编号。网页离线运行。也可以只看[四列目录](effects-index.md)。完整仓库可直接预览 83 个案例，其中 62 个通过网页绘制，21 个播放预渲染 MP4 并显示修改后重新渲染的命令。点击 TH-049 的音量控件可听两段铃声。轻量包省略 MP4，仍可按说明本地渲染。对话端无需执行示范程序即可使用文字配方。

有 Python 3 时，可以在含 SKILL.md 的目录里运行[检索脚本](../scripts/motions.py)。编号会列出同组变体，多个检索词取交集。

```sh
python3 scripts/motions.py TH-004
python3 scripts/motions.py 卡片 比较
```

## 修改样例

- **网页**　48 份入口在 examples/web。复制 HTML 时保留同目录下的 motion.js。改标题、短句、数据和起止时间，刷新后查看。动画使用原生浏览器接口，和桌面编辑器的缓动可能略有差异。需逐帧取样时用浏览器加载带 ?still 的网页并调用 window.sceneTimeline.freeze(秒数)。
- **人物**　用[选片台](../examples/presenter/index.html)切换 14 个场景，改字、调进度、预览透明人物图。保存的 JSON 只含文案。需要批量输出时查看[导出步骤](presenter-scenes.md)。命令行渲染使用示意人物，实际主体另行替换。
- **Python**　TH-024 至 TH-036 的 13 个基础款分别在 layers、cues、weekly 三个目录。[讲清楚变化的八种剪法](continuity.md)在 continuity 目录，包括 TH-046 至 TH-050 和三个变体。准备 Python 3、Pillow、FFmpeg 和支持中文的本地字体，确保 ffmpeg 可执行。找不到字体时将环境变量 MOTION_FONT 指向可读的中文字体文件。每次指定新的输出文件名。这 21 个示例中，TH-049 带两段本地合成的铃声，其余为静音。示范数据不能作为实测结果。

```sh
python3 examples/layers/render.py TH-024 orbit.mp4
python3 examples/cues/render.py TH-028 cues.mp4
python3 examples/weekly/render.py TH-036 trim.mp4
python3 examples/continuity/render.py TH-049 listen.mp4
```

示例不包含原始人物、产品及录音。剪正式片时沿用动作关系，按实际素材替换内容，核实授权、字幕与时间，不把示意内容当实测结果。
