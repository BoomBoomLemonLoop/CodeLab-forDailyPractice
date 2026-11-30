# CodeLab-for-DailyPractice

面向 CFD、燃烧动力学、有限体积法、Python/C++ 与小型涡喷相关研究。

## 导航与状态


| 模块 | 内容 | 当前状态 |
| --- | --- | --- |
| [FVM 扩散](fundamentals/finite-volume-method/01-diffusion/README.md) | 一维扩散、解析解、守恒与网格收敛 | Tested：解析解数值验证通过 |
| [Cantera 0D](simulations/cantera/zero-dimensional-ignition/README.md) | 绝热定容 H2/air 自燃 | Tested：守恒与采样检查通过，未做物理 validation |
| [论文复现](reproductions/papers/emu-2024-surrogate/README.md) | 等待原始论文与目标图表 | Planned |
| [复现模板](templates/reproduction-case/README.md) | 参数、出处、验证与局限记录 | Implemented |
| [仿真计划](simulations/README.md) | OpenFOAM、Fluent、旋转接口 | Planned |
| [原创研究](research/README.md) | TVC、离心压气机、代理优化、teapot effect | Planned |
| [参考索引](references/README.md) | 六个上游项目与阅读路线 | 已整理，未复制源码 |
| `src/codelab/` | 可安装命名空间；有真实复用需求后才提取工具 | Implemented |
