# Python 课程学习项目

这是我的 Python 课程学习仓库，用于保存课堂示例、课后练习和课程实验。
内容按课程章节推进，代码以练习基础语法、编程思维和常用库的使用为主。

## 目录结构

```text
python_course/
├── cource_source_code/   # 课堂示例代码（Chapter01 ~ Chapter11）
├── exercises/            # 课后练习
│   ├── chapter01/
│   ├── chapter02/
│   └── pta_comprehensive_exercises/   # PTA 综合练习
├── labs/                 # 课程实验（lab01 ~ lab08）
│   └── lab_report/       # 实验报告（空白模板与已完成报告）
├── license               # MIT 许可
└── README.md
```

## 课程示例

`cource_source_code/` 按教材章节组织，每章包含语法示例和配套小案例：

| 章节 | 主要内容 | 典型案例 |
| --- | --- | --- |
| `Chapter01` | 模块的导入与使用 | `first_proj.py` |
| `Chapter02` | 代码格式、标识符、变量、数据类型、运算符 | 打印购物小票、身体质量指数、间隔时间计算器 |
| `Chapter03` | 条件语句、循环语句、跳转语句 | 会员等级评定、房贷计算器、登录检测 |
| `Chapter04` | 字符串及常见操作、格式化 | 制作名片、文字排版工具、过滤不良词语 |
| `Chapter05` | 列表、元组、集合、字典 | 成语接龙、手机通讯录、词频统计 |
| `Chapter06` | 函数、参数传递、作用域、特殊函数 | 学生管理系统、智能聊天机器人、饮品自动售货机 |
| `Chapter07` | 文件基础操作、文件与目录管理、数据格式化 | 文件备份、用户账户管理 |
| `Chapter08` | 类与对象、封装、继承、多态、运算符重载 | 自定义列表、生词本、人机猜拳游戏 |
| `Chapter09` | 异常概述、异常捕获、抛出与自定义异常 | 反诈查询系统、头像格式检测 |
| `Chapter10` | 标准库、第三方库与综合案例 | 二十四节气倒计时、绘制彩虹、小猴子接香蕉 |
| `Chapter11` | pygame 小游戏项目 | 飞机大战（`game.py` 及配套模块） |

文件名以 `2-3变量和数据类型.py` 这种形式开头的，是与教材小节对应的语法示例；其余为综合案例。

## 课后练习

- `exercises/chapter01/`：`draw_five_stars.py`（绘制五角星）
- `exercises/chapter02/`：`5_1.py`、`5_2.py`
- `exercises/pta_comprehensive_exercises/`
  - `comprehensive_exercises_02/`：`practice_01` ~ `practice_20`
  - `comprehensive_exercises_03/`：`practice_01` ~ `practice_05`

每个练习题目录下包含 `main.py`（解答）和 `readme.md`（题目、输入输出格式与样例）。

## 实验项目

`labs/` 下每个实验都是一个独立的 [uv](https://docs.astral.sh/uv/) 项目，源码位于 `src/<实验名>/main.py`，入口函数统一为 `main()`。

| 实验 | 内容 |
| --- | --- |
| `lab01` | 开发环境安装与配置（仅有说明文档 `lab01.md`） |
| `lab02` | 变量、数据类型与运算符：时间间隔计算器、打印购物小票 |
| `lab03` | 条件与循环：会员等级评定、物流费用计算 |
| `lab04` | 字符串操作：制作名片、过滤不良词语 |
| `lab05` | 组合数据类型：成语接龙、中文数字对照表 |
| `lab06` | 函数与面向对象：聊天机器人、商品推荐 |
| `lab07` | 文件与目录操作：文件备份 |
| `lab08` | 类与特殊方法：自定义列表、生词本、航天器信息查询 |

`labs/lab_report/` 存放实验报告：

- `src_report/`：学院统一的实验报告模板（一 ~ 十）
- `finished_report/`：已完成的实验报告，`pdf/` 下为导出版本

## 环境要求

- Python `3.12`（各实验目录的 `.python-version` 均固定为 3.12，`pyproject.toml` 要求 `>=3.12`）
- [uv](https://docs.astral.sh/uv/)：用于管理实验项目的虚拟环境与依赖
- 操作系统：Windows、macOS 或 Linux

依赖说明：

- 大部分示例和课后练习只使用 Python 内置功能，无需额外安装依赖。
- `Chapter10` 的人物统计示例使用 `jieba`，小游戏示例使用 `pygame`；`Chapter11` 的飞机大战依赖 `pygame`（含 `res/` 下的字体、图片和音效资源）。

## 快速开始

### 运行课堂示例

在项目根目录执行：

```bash
python "cource_source_code/Chapter02/2-3变量和数据类型.py"
```

需要第三方库的示例，先安装依赖再运行：

```bash
pip install pygame jieba
python "cource_source_code/Chapter11/game.py"
```

部分程序需要按提示输入数据，例如计算器、登录检测和小游戏；运行文件操作类示例前，注意确认当前工作目录，避免读写路径出错。

### 运行实验项目

进入对应实验目录，同步依赖后通过入口命令运行：

```bash
cd labs/lab02
uv sync
uv run lab02
```

把 `lab02` 换成对应的实验名即可（`lab03` ~ `lab08`）。也可以使用模块方式运行：

```bash
uv run python -m lab02.main
```

`lab01` 是环境搭建实验，没有程序代码，直接阅读 `labs/lab01/lab01.md` 按步骤配置即可。

## 学习建议

1. 按 `Chapter01` 到 `Chapter11` 的顺序阅读和运行示例，先跑通再改代码。
2. 理解示例后，独立完成 `exercises/` 中的练习，尽量不看现成答案。
3. 修改输入、边界条件和输出格式，观察程序行为的变化，例如把循环条件改成边界值。
4. 把零散知识点组合起来，逐步完善 `labs/` 中的实验，并同步整理实验报告。

## 当前状态

- 课堂示例：`Chapter01` ~ `Chapter11` 已整理完毕。
- 课后练习：基础练习和两套 PTA 综合练习已入库，部分题目仍在补充。
- 课程实验：`lab01` ~ `lab08` 已完成，实验报告一 ~ 八已整理并导出 PDF。

项目会随课程进度继续更新。

## 许可

本项目采用 [MIT 许可](license)。
