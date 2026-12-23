# 参与 OpenAerial 150

中文 · [English](CONTRIBUTING.en.md) · [提交问题或复现记录](https://github.com/OpenAerial/openaerial150/issues)

**反馈硬件问题**时请提供板卡修订、器件型号、对应图号或位号、带比例尺的装配照片，以及预期尺寸和实测值。[设计核验记录](tests/README.md)列出了仍需实测的间隙与接口。

**分享仿真结果**时请附提交号、WSL 2 或原生 Ubuntu 环境、启动命令、`result.json` 和相关[模块日志](software/ros2/README.md)。说明是否改动场景、参数或依赖。上传前移除账号、令牌和无关的本地路径。

## 提交改动

- 更新选型时同步 [product.json](product.json)、[整机 BOM](hardware/bom/README.md) 和中英文说明。注明传感器的安装、供电及标定变化。
- 修改结构时保留可编辑源码、装配变换和相应导出。修改电路时一并更新工程引用、原理图、板级 BOM、制造参考和复核记录。说明哪些结果来自计算、仿真或实测。
- 记录第三方资料来源、修改和[适用许可](docs/licensing.md)。请勿提交无权分发的外购件模型或本地依赖缓存。

在仓库根目录使用 Python 3.9 或更新版本运行以下检查。无需安装 CAD 或 EDA。

```bash
python3 tests/check_hardware.py
python3 tests/check_links.py
```

[自动检查](.github/workflows/checks.yml)还会检查仿真脚本语法和两个启动入口。修改仿真行为时请另附[闭环运行结果](simulation/README.md)。
