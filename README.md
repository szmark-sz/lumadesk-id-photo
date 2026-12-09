# 微光 LumaDesk · 本地证件照制作工具

微光是面向 Windows 的离线证件照与人像修图工具。照片处理及模型推理在本机完成。

## 发布状态

仓库已公开，Windows x64 下载包与完整工作台源码待发布。

## 使用方法

完整解压 Windows x64 下载包，打开 `LumaDesk.exe`。启动器使用系统已安装的 Microsoft Edge，也可以用 Edge 或 Chrome 打开 `LumaDesk.html`。导入正面人像后，点击 **一键证件照**，默认生成 295 × 413 像素、300 DPI 的白底一寸 JPG。

- 支持白、蓝、红底，一寸、二寸、自定义尺寸及 4 × 6 英寸冲印排版。
- 支持原图并排对比、祛瑕、质感磨皮、影棚背景清理与碎发修补。
- 支持批量调色、ZIP 导出和网格排版。贴在主体头发上的残留可用修补笔处理。
- 保存后的证件照请按受理机构要求核对底色、构图与尺寸。

## 构建

完整源码发布后，安装 Python 3.9+ 与 Go 1.23+，执行 `python build.py`。构建阶段会下载及校验模型和依赖。软件运行时可离线使用。

## 开源许可

- 项目自有源码与文档采用 [MIT License](LICENSE)。
- MODNet 摄影人像模型使用 [Apache 2.0](MODNet-LICENSE.txt)，上游仓库为 [ZHKKKe/MODNet](https://github.com/ZHKKKe/MODNet)，构建脚本固定 ONNX 权重版本并校验 SHA-256。
- ONNX Runtime Web 1.17.3 使用 [MIT](ONNX-Runtime-LICENSE.txt)，另附[第三方声明](ONNX-Runtime-ThirdPartyNotices.txt)。

**关键词**：证件照、一键证件照、证件照换底、离线修图、人像抠图、ID photo、passport photo。
