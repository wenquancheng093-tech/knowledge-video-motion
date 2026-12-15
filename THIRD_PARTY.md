# 第三方依赖与素材

- **GSAP**：可编辑示例通过 `examples/package.json` 安装 GSAP 3.14.2；仓库不提交 GSAP 的发行文件。GSAP 由 GreenSock 提供，遵循其 [Standard “No Charge” License](https://gsap.com/standard-license/)，不受本仓库 MIT License 覆盖。
- **HyperFrames CLI**：示例工程的检查与渲染命令使用 `hyperframes@0.8.152`。该工具作为使用者运行时的外部依赖，不随仓库发布。
- **字体**：仓库不提交字体文件。预览视频制作时使用 Noto Sans SC；可编辑工程默认使用系统中文无衬线字体。若自行安装 Noto 字体，请遵循其 [SIL Open Font License](https://github.com/google/fonts/tree/main/ofl/notosanssc)。
- **参考视频**：私人收集的参考链接、原视频、截图和原作者工程均不随仓库发布。示例使用重新制作的占位图形与文本。

## 离线示例的可选依赖

浏览完整仓库里的 HTML、Canvas 和 MP4 无需安装外部脚本。编辑和导出时，21 个 Python 示例使用 Pillow、FFmpeg 与本机中文字体。14 个人物示例的批量导出使用 Node.js、Playwright、Chromium 和 FFmpeg。这些运行时和字体文件均不随仓库分发。A/B 盲测示例中的铃声由代码合成。

轻量 ZIP 包含本项目的源码与 MIT 声明。原版 FX 工程通过 npm 安装的依赖不在轻量包中。
