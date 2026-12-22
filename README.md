# SZU Materials｜深圳大学课程资料

这个仓库放我自己做的、跟深圳大学课程有关的资料：课程知识库、实验报告、大作业模板，以及配套的数据处理和绘图脚本。内容都做过脱敏，可以直接拿去改。

## 目录规划

- [走进性科学](./走进性科学/) 复习知识库，含 11 章测验、三次作业、[期末 50 题](./走进性科学/期末.md)及易混题辨析。
- [`大物实验2/`](./大物实验2/)：《大学物理实验（二）》全学期 9 项完整实验报告 PDF、XeLaTeX 源码与数据处理/绘图脚本（已收录完整）。
- `电路分析实验/`：预留目录，后续补充《电路分析基础实验》相关资料。
- [`应用光学实验/`](./应用光学实验/)：《应用光学实验》全部 6 项实验报告 PDF，01、04、05、06 附 XeLaTeX 源码。
- [`大作业报告LaTeX模板/`](./大作业报告LaTeX模板/)：深圳大学大作业报告 LaTeX 模板（基于中大模板改写，封面用官方矢量校名标志，主题色为深大标准色），可直接用于课程论文与结课报告。
- [`考试答题纸LaTeX模板/`](./考试答题纸LaTeX模板/) 适用于以论文或报告形式考核的课程，含首页评语栏、带框续页和可选实验评分表。可直接[打印空白答题纸](./考试答题纸LaTeX模板/blank.pdf)或[查看示例](./考试答题纸LaTeX模板/main.pdf)。

## 环境与编译说明

本仓库实验报告主体使用原生 **XeLaTeX** 排版，部分实验附带 Python 数据计算与绘图脚本（`calc.py` / `fig.py`）：

- **TeX 发行版**：TeX Live（需包含 `xeCJK`、`fontspec`、`unicode-math`、`eso-pic`、`needspace`、`multirow`、`tikz`、`pgfplots` 等宏包）。
- **字体**：正文中文字体默认查找 macOS 版 Microsoft Word 自带的 `Simsun.ttc`（若不存在则回退为 `FandolSong-Regular.otf`），英文及公式数字使用 `Times New Roman`（回退为 `TeX Gyre Termes`）与 `TeX Gyre Termes Math`。
- **编译方法**：进入对应实验的 `源文件/` 目录，连续运行两遍 `xelatex` 以更新页码引用（如 `\label{rawpage}` / `\label{gradepage}`）：

```bash
cd 大物实验2/09_弗兰克-赫兹实验/源文件
xelatex -interaction=nonstopmode 弗兰克赫兹实验_完整版.tex
xelatex -interaction=nonstopmode 弗兰克赫兹实验_完整版.tex
```

大作业报告模板单独编译，进入 `大作业报告LaTeX模板/` 目录，一条 `latexmk main.tex` 即可（或手动 `xelatex → bibtex → xelatex ×2`）。它的字体走 `ctex` 自动探测，不依赖上面两条系统字体设置。

## 脱敏说明

- 所有报告封面及正文中的个人姓名、学号、组号、指导教师姓名、课程编号均已脱敏并保留模板填写线，方便直接复用。
- 手写原始数据记录表照片（`01`、`03`）中的组号、姓名及教师签字区域均已做遮盖处理，保留实验测量数据部分。
- 所有导出 PDF 的元数据（`Author` / `Creator` 等）均已清空。
