% [INPUT]: 学期、课程、学生信息、题目和 ctexart 正文
% [OUTPUT]: A4 考试答题纸，首张含评语栏，续页含正文框
% [POS]: main.tex 和 blank.tex 共用的版式
% [PROTOCOL]: Update this header on change, then check CLAUDE.md
\NeedsTeXFormat{LaTeX2e}[2021-06-01]
\ProvidesClass{SZUAnswerSheet}[2026/12/17 SZU answer sheet for course papers]
\newif\ifszuPortable
\DeclareOption{portable}{\szuPortabletrue}
\ProcessOptions\relax
\LoadClass[UTF8,a4paper,zihao=5,fontset=none]{ctexart}
\RequirePackage[paperwidth=595.3bp,paperheight=841.9bp,left=70bp,right=70bp,top=80bp,bottom=80bp]{geometry}
\RequirePackage{graphicx,amsmath,unicode-math,eso-pic,booktabs,array,needspace}
\RequirePackage[labelfont=bf,textfont=bf,labelsep=quad]{caption}
\RequirePackage[unicode,hidelinks,bookmarksnumbered=true]{hyperref}
\hypersetup{pdfauthor={},pdfcreator={},pdfproducer={},pdftitle={深圳大学考试答题纸}}

% ========== 字体 ==========
\newcommand{\szuWordPath}{/Applications/Microsoft Word.app/Contents/Resources/DFonts/}
\newcommand{\szuTermes}{%
  \setmainfont[BoldFont=texgyretermes-bold.otf,ItalicFont=texgyretermes-italic.otf,
    BoldItalicFont=texgyretermes-bolditalic.otf]{texgyretermes-regular.otf}}
\newcommand{\szuFreeFonts}{%
  \szuTermes
  \setCJKmainfont[BoldFont=FandolSong-Bold.otf,ItalicFont=FandolKai-Regular.otf]{FandolSong-Regular.otf}
  \setCJKsansfont[BoldFont=FandolHei-Bold.otf]{FandolHei-Regular.otf}
  \setCJKmonofont{FandolFang-Regular.otf}
  \newCJKfontfamily\szuForm{FandolKai-Regular.otf}
  \newCJKfontfamily\szuHeading{FandolHei-Regular.otf}}
\newcommand{\szuSystemFonts}{%
  \IfFontExistsTF{Times New Roman}{\setmainfont{Times New Roman}}{\szuTermes}
  \setCJKmainfont[AutoFakeBold=2.5]{SimSun}
  \setCJKsansfont{SimHei}
  \setCJKmonofont{SimSun}
  \newCJKfontfamily\szuForm{KaiTi}
  \newCJKfontfamily\szuHeading{SimHei}}
\newif\ifszuWord
\szuWordtrue
\@for\szuFile:=Simsun.ttc,SimHei.ttf,Kaiti.ttf,times.ttf,timesbd.ttf,timesi.ttf,timesbi.ttf\do{%
  \IfFileExists{\szuWordPath\szuFile}{}{\szuWordfalse}}
\ifszuPortable
  \szuFreeFonts
\else
  \ifszuWord
    \setmainfont[Path=\szuWordPath,BoldFont=timesbd.ttf,ItalicFont=timesi.ttf,BoldItalicFont=timesbi.ttf]{times.ttf}
    \setCJKmainfont[Path=\szuWordPath,FontIndex=0,AutoFakeBold=2.5]{Simsun.ttc}
    \setCJKsansfont[Path=\szuWordPath]{SimHei.ttf}
    \setCJKmonofont[Path=\szuWordPath,FontIndex=0]{Simsun.ttc}
    \newCJKfontfamily\szuForm[Path=\szuWordPath]{Kaiti.ttf}
    \newCJKfontfamily\szuHeading[Path=\szuWordPath]{SimHei.ttf}
  \else
    \IfFontExistsTF{SimSun}{\IfFontExistsTF{SimHei}{\IfFontExistsTF{KaiTi}
    {\szuSystemFonts}{\szuFreeFonts}}{\szuFreeFonts}}{\szuFreeFonts}
  \fi
\fi
\setmathfont{texgyretermes-math.otf}

% ========== 信息栏 ==========
\newcommand{\SheetTerm}[3]{\def\szuStart{#1}\def\szuEnd{#2}\def\szuTerm{#3}}
\newcommand{\SheetCourse}[3]{\def\szuCode{#1}\def\szuCourse{#2}\def\szuTeacher{#3}}
\newcommand{\SheetStudent}[3]{\def\szuID{#1}\def\szuName{#2}\def\szuMajor{#3}}
\newcommand{\SheetTitle}[2]{\def\szuTitle{#1}\def\szuSubtitle{#2}}
\SheetTerm{}{}{}
\SheetCourse{}{}{}
\SheetStudent{}{}{}
\SheetTitle{}{}
\newsavebox{\szuField}
\newcommand{\szuFit}[2]{%
  \sbox{\szuField}{#2}%
  \ifdim\wd\szuField>#1\relax
    \resizebox{#1}{!}{\usebox{\szuField}}%
  \else
    \usebox{\szuField}%
  \fi}
\newcommand{\szu@sizebp}[1]{\fontsize{#1bp}{15.6bp}\selectfont}
% ========== 以 A4 左上角为原点，横纵坐标均为 PDF 点 ==========
\newcommand{\szu@loc}[3]{\put(#1,-#2){\makebox[0pt][l]{#3}}}
\newcommand{\szu@midloc}[3]{\put(#1,-#2){\makebox[0pt][c]{#3}}}
\newcommand{\szu@ruleat}[3]{\put(#1,-#2){\line(1,0){#3}}}
\newcommand{\szu@blankbox}[3]{%
  \szu@ruleat{63.6}{#1}{468.1}\szu@ruleat{63.6}{#2}{468.1}%
  \put(63.6,-#2){\line(0,1){#3}}\put(531.7,-#2){\line(0,1){#3}}}
\newcommand{\szu@sheethead}{%
  \szu@midloc{297.65}{93.95}{{\szu@sizebp{22}深圳大学考试答题纸}}
  \szu@midloc{297.65}{114.65}{{\szu@sizebp{12}(以论文、报告等形式考核专用)}}
  \begingroup\szu@sizebp{12}
  \szu@loc{186.75}{130.05}{二〇}\szu@midloc{228.65}{130.05}{\szuStart}
  \szu@loc{246.65}{130.05}{～二〇}\szu@midloc{300.65}{130.05}{\szuEnd}
  \szu@loc{318.65}{130.05}{学年\hspace{6bp}第}\szu@midloc{372.75}{130.05}{\szuTerm}\szu@loc{384.75}{130.05}{学期}
  \szu@ruleat{210.65}{131.45}{36}\szu@ruleat{282.65}{131.45}{36}\szu@ruleat{360.75}{131.45}{24}
  \endgroup
  \begingroup\szuForm\szu@sizebp{10.5}
  \szu@loc{69.1}{147.35}{课程编号}\szu@midloc{150.55}{147.35}{\szuFit{64bp}{\szuCode}}
  \szu@loc{189.2}{147.35}{课程名称}\szu@midloc{296.3}{147.35}{\szuFit{108bp}{\szuCourse}}
  \szu@loc{359}{147.35}{主讲教师}\szu@midloc{442.45}{147.35}{\szuFit{58bp}{\szuTeacher}}\szu@loc{479.05}{147.35}{评分}
  \szu@ruleat{117.4}{154.55}{66.3}\szu@ruleat{239.1}{154.55}{114.4}\szu@ruleat{411.3}{154.55}{62.3}\szu@ruleat{508.7}{154.55}{22.5}
  \szu@loc{69.1}{169.85}{学\hspace{21bp}号}\szu@midloc{150.55}{169.85}{\szuFit{64bp}{\szuID}}
  \szu@loc{212.85}{169.85}{姓名}\szu@midloc{296.3}{169.85}{\szuFit{108bp}{\szuName}}
  \szu@loc{359}{169.85}{专业年级}\szu@midloc{471.25}{169.85}{\szuFit{113bp}{\szuMajor}}
  \szu@ruleat{117.4}{174.85}{66.3}\szu@ruleat{239.1}{174.85}{114.4}\szu@ruleat{411.3}{174.85}{119.9}
  \szu@blankbox{180.55}{383.85}{203.3}\szu@loc{69.1}{191.6}{教师评语：}
  \szu@sizebp{12}\szu@loc{74.6}{406.6}{题目：}
  \ifx\szuSubtitle\@empty
    \szu@midloc{297.45}{407}{{\szu@sizebp{14}\szuFit{354bp}{\szuTitle}}}
  \else
    \szu@midloc{297.45}{398.4}{{\szu@sizebp{14}\szuFit{354bp}{\szuTitle}}}
    \szu@midloc{297.45}{415.6}{{\szu@sizebp{14}\szuFit{354bp}{\szuSubtitle}}}
  \fi
  \szu@midloc{297.65}{434.05}{正文}
  \endgroup
  \szu@blankbox{422.55}{769.9}{347.35}}
\AddToShipoutPictureBG{\AtPageUpperLeft{\begingroup
  \setlength{\unitlength}{1bp}\linethickness{.5bp}
  \ifnum\ReadonlyShipoutCounter=1  \szu@sheethead\else\szu@blankbox{72}{769.9}{697.9}\fi
  \endgroup}}
\ctexset{section={format={\szuHeading\szu@sizebp{14}},name={,、},number=\chinese{section},aftername={},beforeskip=8bp,afterskip=6bp},
subsection={format={\szuHeading\szu@sizebp{12}},name={（,）},number=\arabic{subsection},aftername={},beforeskip=8bp,afterskip=4bp}}
\setcounter{tocdepth}{2}
\relpenalty=10000\binoppenalty=10000

% ========== 正文 ==========
\pagestyle{empty}
\raggedbottom
\setlength{\emergencystretch}{2em}
\AtBeginDocument{%
  \linespread{1.12}\szu@sizebp{10.5}%
  \setlength{\parindent}{2em}%
  \suppressfloats[t]\vspace*{342bp}}

% ========== 可选的实验评分表 ==========
\newcommand{\ReviewTable}[4]{%
  \par\Needspace{330bp}\addvspace{14bp}
  \noindent\begin{tabular}{|p{\dimexpr\linewidth-2\tabcolsep-2\arrayrulewidth\relax}|}\hline
  \rule{0pt}{20bp}\textbf{教师批阅意见：}（在相应栏目中打√）\\[6bp]
  \multicolumn{1}{|c|}{\fontsize{10.5bp}{14bp}\selectfont\setlength{\tabcolsep}{0pt}\renewcommand{\arraystretch}{1.3}%
  \begin{tabular}{|>{\centering\arraybackslash}m{48bp}|*{4}{>{\centering\arraybackslash}m{94bp}|}}\hline
  \shortstack{评价\\等级} & \textbf{#1} & \textbf{#2} & \textbf{#3} & \textbf{#4}\\\hline
  好 & & & & \\\hline
  中 & & & & \\\hline
  差 & & & & \\\hline
  \end{tabular}}\\[16bp]
  \textbf{成绩评定：}\\[22bp]
  \hspace*{250bp}\textbf{教师签字：}\\[16bp]
  \hspace*{290bp}\textbf{年\qquad 月\qquad 日}\\[18bp]\hline
  \rule{0pt}{20bp}\textbf{备注：}\\[24bp]\hline
  \end{tabular}\par}
\endinput
