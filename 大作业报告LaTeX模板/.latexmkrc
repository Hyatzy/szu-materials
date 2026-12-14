# 用 latexmk 一条命令完成 xelatex -> bibtex -> xelatex*2
$pdf_mode = 5;              # 5 = xelatex
$xelatex = 'xelatex -interaction=nonstopmode -synctex=1 %O %S';
$bibtex_use = 2;
$clean_ext = 'synctex.gz bbl blg run.xml';
