# 考试答题纸 LaTeX 模板

[仓库目录](../README.md) · [填写与编译](README.md)

- `SZUAnswerSheet.cls` 定义字体、信息栏、首页和续页边框及可选评分表。
- `main.tex` 使用构造数据演示正文与评分表，生成 `main.pdf`。
- `blank.tex` 复用同一文档类，生成两页空白答题纸 `blank.pdf`。
- `figures/preview-first.png` 和 `figures/preview-body.png` 分别预览示例的两页。
- `.latexmkrc` 选择 XeLaTeX，`.gitignore` 排除编译中间文件。
- `LICENSE` 记录本目录的 CC BY 4.0 许可。

修改版式后，在本目录运行 `latexmk main.tex blank.tex`。检查两份 PDF 的首页和续页，按页更新预览。公开示例的学号、姓名、教师和课程信息留空。

[PROTOCOL]: Update this header on change, then check CLAUDE.md
