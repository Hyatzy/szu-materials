# 深圳大学考试答题纸 LaTeX 模板

适合以论文或报告形式考核的课程。按课程发放的 Word 答题纸重排，首页保留课程信息、教师评语栏和题目，正文从首页下半页开始，续页自动加框。这是个人制作的 XeLaTeX 版本。具体格式以授课教师的要求为准。

**[下载空白答题纸](./blank.pdf)** · [查看两页示例](./main.pdf) · [编辑示例正文](./main.tex) · [下载文档类](./SZUAnswerSheet.cls)

| 首页 | 续页及可选评分表 |
|:---:|:---:|
| [![首页排版](figures/preview-first.png)](./main.pdf) | [![续页排版](figures/preview-body.png)](./main.pdf) |

## 直接打印

[blank.pdf](./blank.pdf) 包含一张首页和一张空白续页。选择 A4 纸，按实际大小打印。需要更多续页时，重复打印第 2 页即可。

## 写自己的报告

把 `main.tex` 和 `SZUAnswerSheet.cls` 放在同一目录。打开 `main.tex`，在开头填入四项信息。学年栏已印好“二〇”，只需填写各年份的后两位。

```latex
\SheetTerm{二六}{二七}{一}
\SheetCourse{课程编号}{课程名称}{主讲教师}
\SheetStudent{学号}{姓名}{专业年级}
\SheetTitle{报告题目}{第二行题目}
```

- 单行题目写作 `\SheetTitle{报告题目}{}`。长题目可拆成两行，过长的字段会自动缩小。
- 用自己的内容替换 `\begin{document}` 和 `\end{document}` 之间的示例。示例用构造的灰度图演示公式、表格和交叉引用。删除示例中的 `\clearpage` 后，正文会自然分页。
- 首页评分和教师评语栏始终留空。末尾的 `\ReviewTable` 是实验报告可选的四栏评分表，栏目与分值可改。课程不要求评分表时，删除这条命令及其四个参数。

## 编译

使用带中文支持的 TeX Live 或 MacTeX。进入本目录运行以下命令。

```sh
latexmk -xelatex main.tex
```

也可以连续运行两次 `xelatex main.tex`。在 Overleaf 中，上传主文件和文档类，选择 XeLaTeX 编译。需要重新生成空白版时，将主文件换成 [blank.tex](./blank.tex)。

模板优先使用 Mac 版 Word 附带的字体或系统里的宋体、楷体和黑体。缺少这些字体时，自动使用 TeX Live 随附的 Fandol 和 TeX Gyre Termes。若要在不同电脑上统一使用随附字体，首行文档类改为 `\documentclass[portable]{SZUAnswerSheet}`。

## 来源与许可

本目录的 LaTeX 实现和示例由 [Hyatzy](https://github.com/Hyatzy) 制作，采用 [CC BY 4.0](./LICENSE) 许可。示例不含个人作业数据，编译无需原始 Word 文档。

如果课程要求独立封面和校名标志，可使用同仓库的[大作业报告模板](../大作业报告LaTeX模板/)。
