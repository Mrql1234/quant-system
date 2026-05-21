# 自动量化交易系统

## 当前状态

当前目录用于港股 / A 股自动量化交易系统的需求定义、架构设计与后续实现。

开发环境建议按市场区分：

- 若首发做港股：主开发环境优先使用 `WSL`
- 若首发做 A 股并依赖 `QMT / MiniQMT`：主开发环境优先使用 `Windows`

在市场尚未最终确定前，当前目录先保留在 Windows 路径下，后续再把研究、执行和运维模块迁到 WSL 即可。

## 文档入口

- MVP 文档：`docs/mvp.md`
- 协作规范：`AGENTS.md`

## 建议入口文件

- 研究与回测入口：`research/main.py`
- 执行服务入口：`execution/src/main.cpp`
- 风控服务入口：`risk/src/main.cpp`
- 调度与监控入口：`ops/server/main.py`

## 建议开发命令

当前已建立基础目录骨架，以下为建议的后续开发命令：

- 研究环境启动：`python research/main.py`
- 执行服务编译：`cmake -S execution -B execution/build && cmake --build execution/build`
- 风控服务编译：`cmake -S risk -B risk/build && cmake --build risk/build`
- 运维服务启动：`python ops/server/main.py`

## 建议技术方向

- 研究 / 回测：`Python`
- 交易执行 / 风控：`C++`
- 运维与监控：`Python + PostgreSQL + Redis`

## 仓库托管建议

- 远端主仓优先：`GitHub`
- 国内访问需要时增加：`Gitee` 镜像仓
