<h1 align="center">
  深圳大学大作业报告 LaTeX 模板
</h1>

<p align="center">
  LaTeX Template for SZU Course Report<br>
  <a href="https://github.com/Hyatzy/szu-materials">github.com/Hyatzy/szu-materials</a>
</p>

## 介绍

用于深圳大学（SZU）课程论文、实验报告、大作业结课汇报的 LaTeX 模板。

本模板由 [NorthSecond 的中山大学模板](https://github.com/NorthSecond/SYSU_Latex_Template) 改写。**除了主题色、封面校名标志、学校名称这些专有元素，版式与中大原模板完全一致**：页边距、字号、页眉三格、页码、题注格式、定理环境、文本框、表格样式都照搬，没有再加别的东西。

校名标志用的是**官方矢量文件**（校徽 + 深大校名 + 英文校名），主题色用的是学校公布的**标准色 PANTONE 208C**。

中大模板源自 [jweihe 的中国科学院大学模板](https://github.com/jweihe/UCAS_Latex_Template)，最初版是 Shawn Wang 的北京大学课程论文模板。

| 封面 | 正文 |
|:---:|:---:|
| ![](figures/preview-cover.png) | ![](figures/preview-body.png) |

## 使用方法

### 文件组成

```
main.tex               主文件，报告正文写在这里
SZUReport.cls          文档格式控制
reference.bib          参考文献
figures/szu-logo.pdf   官方校名标志（封面用，矢量）
.latexmkrc             latexmk 配置；删掉它 latexmk 会默认用 pdflatex
```

日常只改 `main.tex` 和 `reference.bib`，插图丢进 `figures/`。

### 编译

```
xelatex main.tex
bibtex  main
xelatex main.tex
xelatex main.tex
```

或一条命令：`latexmk main.tex`。清理：`latexmk -C`。

必须用 XeLaTeX，不能换 pdfLaTeX（用了 `ctex` 和 `fontspec`）。Overleaf 上把编译器设成 XeLaTeX 即可。

### 改封面信息

`main.tex` 开头集中填：

```latex
\headl{深圳大学课程报告}  % 页眉左
\headc{}                  % 页眉中
\headr{XXX课程报告}       % 页眉右
\lessonTitle{XXX课程报告} % 封面大标题
\reportTitle{XXX研究}     % 报告题目
\stuname{张三}
\stuid{2021000000}
\inst{计算机与软件学院}
\major{软件工程}
\date{\today}
```

字段与中大原模板一致，共四个：姓名、学号、学院、专业。要加「指导教师」这类字段，在 `SZUReport.cls` 的 `\cover` 里照现有四行的写法复制一行即可。

### 换主题色

在 `SZUReport.cls` 里改这一行，默认值就是学校公布的标准色：

```latex
\definecolor{szured}{cmyk}{0.10,0.97,0.37,0.43}
```

它只影响正文里你用 `\color{szured}` 显式指定的地方。封面标志是官方矢量原文件，颜色写在文件里，不受这里影响。

### 换校名标志

替换 `figures/szu-logo.pdf` 即可，文件名不变就会自动生效。宽度在 `SZUReport.cls` 的 `\cover` 里，默认 `0.6\textwidth`，与中大原模板一致。

按 [官方规范](https://www.szu.edu.cn/xxgk/sdbs.htm)，标志宽度大于 2.5 cm 时应当使用「标志组合规范五」，也就是这里这张横款；宽度 1.1–2.4 cm 用规范三、四，0.8–1.0 cm 用规范一、二。

## 与中大原模板的差异

**只有品牌相关**

1. 文档类改名 `SZUReport`，文件名和示例内容换成深圳大学。
2. 主题色从「中大绿」（`myteal`）换成深圳大学标准色 PANTONE 208C（`szured`，CMYK 10/97/37/43）。
3. 封面标志从 `figures/sysu.jpg` 换成 `figures/szu-logo.pdf`，改用官方矢量文件。

**不影响成品外观的两处改动**

4. 封面变量先给了空默认值。原模板用 `\newcommand\headl[1]{\def\headl{#1}}` 这种自改写写法，漏填任何一个字段都会报错，现在漏填只是留空。
5. `reference.bib` 开头原模板混进了一行 `\usepackage{biblatex}`，BibTeX 读到会报错，已删除。

## 关于编译日志里的两条警告

这两条警告是原模板就有的，不是本模板引入，也不影响成品：

- `Font shape TU/STHeiti(0)/b/n undefined`：封面标题用了 `\heiti\Huge\textbf{}`，macOS 的华文黑体没有单独的粗体字重，`\textbf` 退化成常规体。在装了带粗体黑体的机器上不会出现。
- `fancyhdr Warning: \headheight is too small`：页眉高度沿用原模板设置。

想去掉的话，在 `SZUReport.cls` 里加 `\setlength{\headheight}{14.5pt}` 可以消除第二条；第一条要换字体集，会改变字体，不建议动。

## 素材来源与版权

- 校徽、校名矢量文件取自深圳大学官网 [深大标识](https://www.szu.edu.cn/xxgk/sdbs.htm) 页面发布的 `szu_logo.zip`（内含 AI、CDR、EPS、PDF 原文件），从中提取矢量并裁切，未做任何图形改动。
- 标准色 PANTONE 208C / C10 M97 Y37 K43 取自同页《深圳大学标志应用规范及说明》。
- 校徽校名的版权归深圳大学所有，这里只作为校内课程报告排版的素材使用，不用于任何商业用途。

## 已知限制

- 封面版式沿用中大原模板的结构，不是教务处的官方版本。学院发了统一封面时，改 `SZUReport.cls` 里的 `\cover` 定义即可，正文排版不用动。
- 模板不来自深圳大学官方，也不带任何官方背书。

## 参考

- [深大标识（深圳大学官网）](https://www.szu.edu.cn/xxgk/sdbs.htm)
- [中山大学报告模板](https://github.com/NorthSecond/SYSU_Latex_Template)
- [国科大通用课程大作业模板](https://github.com/jweihe/UCAS_Latex_Template)
- [北京大学课程论文模板](https://www.overleaf.com/latex/templates/bei-jing-da-xue-ke-cheng-lun-wen-mo-ban/yntmqcktrzfh)

## License

代码与文档：[CC BY 4.0](LICENSE)。校徽校名的版权归深圳大学所有，见上文。
