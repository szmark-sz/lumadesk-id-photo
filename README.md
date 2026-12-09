# 微光 LumaDesk · 本地证件照制作工具

微光是一款面向 Windows 的离线证件照和人像修图工具。导入照片后，可以一键完成证件照构图、人像抠图、换底和 JPG 导出。照片和模型推理均在本机处理，无需登录。

## 下载和使用

下载 [Windows x64 压缩包](https://github.com/szmark-sz/lumadesk-id-photo/releases/latest)，完整解压后打开 `LumaDesk.exe`。启动器会用系统已安装的 Microsoft Edge 打开独立工作台。也可以用 Edge 或 Chrome 直接打开同目录中的 `LumaDesk.html`。请保留同目录的模型和运行时文件。

1. 导入一张正面人像。
2. 点击照片库中的 **一键证件照**，默认生成白底一寸照。
3. 需要其他规格时，在 **证件照** 面板选择蓝底、红底、二寸或自定义尺寸，再生成并下载。
4. 需要细修时，在 **修图与美颜** 中调整参数，并用 **并排对比** 核对效果。

默认一寸照为 295 × 413 像素，JPG 写入 300 DPI。也可以导出 4 × 6 英寸冲印排版。提交前请按受理机构要求核对规格、底色、取景和修图限制。

## 主要功能

| 功能 | 说明 |
| --- | --- |
| 证件照 | 一键构图、本地人像抠图、白蓝红换底、尺寸与位置调整、冲印排版 |
| 人像精修 | 小斑点修补、质感磨皮、肤色提亮、影棚背景清理 |
| 碎发 | 自动清理轮廓外碎发，贴在主体头发上的残留可用修补笔取样处理 |
| 批量修图 | 逐张自动调色、同步参数、批量导出 JPG ZIP |
| 自动排版 | 按网格排列照片，支持完整保留画面或填满裁切 |
| 效果对比 | 切换原图，或在工作台中并排查看 |

![测试原图、精修结果和一键证件照](retouch.jpg)

[查看碎发修补局部对比](flyaway.jpg)。演示采用虚构人像及模拟瑕疵。

## 从源码构建

需要 Python 3.9+ 和 Go 1.23+。构建阶段需要网络下载固定版本的模型与运行时。构建后的软件在断网环境中运行。

```sh
python build.py
```

生成的 `dist/LumaDesk/` 包含网页工作台、离线模型、依赖许可和 Windows x64 启动器。`dist/LumaDesk-Windows-x64.zip` 是完整压缩包。启动器源码位于 `main.go`，工作台源码位于 `LumaDesk.html`。

已在断网 Chromium 上验证碎发修补、撤销和一键证件照下载。Windows 启动器已交叉编译，仍待 Windows 实机验证。

## 开源许可

- 项目自有源码与文档采用 [MIT License](LICENSE)。
- 人像抠图使用 MODNet 摄影人像模型。上游项目采用 [Apache 2.0](MODNet-LICENSE.txt)，项目仓库为 [ZHKKKe/MODNet](https://github.com/ZHKKKe/MODNet)，ONNX 权重来自 [指定转换文件](https://huggingface.co/xiaofennuonuo/comfyui/blob/bd57830/modnet_photographic_portrait_matting.onnx)。构建脚本校验权重 SHA-256。
- 推理使用 [ONNX Runtime Web 1.17.3](https://github.com/microsoft/onnxruntime/tree/v1.17.3)，采用 [MIT](ONNX-Runtime-LICENSE.txt)，随包保留 [第三方声明](ONNX-Runtime-ThirdPartyNotices.txt)。
- 示例照片与对比图用于演示。项目自有源码许可证适用于自有源码和文档，第三方组件保留各自许可。

**关键词**：证件照、一键证件照、证件照换底、离线修图、人像抠图、批量修图、ID photo、passport photo。
