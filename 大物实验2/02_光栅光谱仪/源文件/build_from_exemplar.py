from pathlib import Path
import json
import re

HERE = Path(__file__).resolve().parent
BASE = HERE
OUT = HERE
paragraphs = json.loads((HERE / 'prelab_paragraphs.json').read_text())['paragraphs']
resource = (BASE / 'resources.tex').read_text()
starts = list(re.finditer(r'\\expandafter\\def\\csname Figure(\d+)\\endcsname', resource))
preamble = resource[:starts[0].start()].replace('paperwidth=595.2bp,paperheight=841.92bp', 'a4paper')
preamble = preamble.replace('实验三：光栅光谱仪预习；正文截至第四部分，另附空白原始记录。',
                            '实验三：按典范全文保留的预习排版，正文截至第四部分。')
assets = []
for k, m in enumerate(starts):
    if int(m[1]) not in [33, 34, 37, 38, 47, 48, 52, 53]:
        continue
    a = resource[m.start():starts[k+1].start() if k+1 < len(starts) else len(resource)]
    a = a.replace(r'\endcsname{', r'\endcsname#1#2{', 1)
    a = re.sub(r'q [\d.]+ 0 0 [\d.]+ 0 0 cm BI', r'q #1 0 0 #2 0 0 cm BI', a, count=1)
    assets.append(a)

preamble += r'''
\usepackage{xeCJK,needspace}
\IfFontExistsTF{Times New Roman}{\setmainfont{Times New Roman}}{\setmainfont{texgyretermes-regular.otf}}
\setCJKmainfont[Path={/Applications/Microsoft Word.app/Contents/Resources/DFonts/},FontIndex=0,AutoFakeBold=2]{Simsun.ttc}
\setlength{\parindent}{0pt}
\setlength{\parskip}{1.2bp}
\setlength{\abovedisplayskip}{3bp}
\setlength{\belowdisplayskip}{3bp}
\setlength{\abovedisplayshortskip}{3bp}
\setlength{\belowdisplayshortskip}{3bp}
\newcommand{\MainHead}[1]{\par\addvspace{5bp}\Needspace{70bp}{\fontsize{11.5bp}{14bp}\selectfont\B{#1}\par}\nobreak\vspace{2bp}}
\newcommand{\SubHead}[1]{\par\addvspace{3bp}\Needspace{32bp}{\B{#1}\par}\nobreak}
\newcommand{\ItemHead}[1]{\par\addvspace{2bp}\Needspace{29bp}{\B{#1}\par}\nobreak}
\newcommand{\BodyPara}[1]{\par\noindent\hspace*{2em}#1\par}
\newcommand{\ListPara}[4]{\par\begingroup\interlinepenalty=10000\leftskip=#1bp\hangindent=#2bp\hangafter=1\noindent\makebox[#2bp][l]{#3}#4\par\endgroup}
\newcommand{\Pic}[3]{\begingroup\setlength{\unitlength}{1bp}\begin{picture}(#2,#3)\put(0,0){\csname Figure#1\endcsname{#2}{#3}}\end{picture}\endgroup}
\newcommand{\Caption}[1]{\par\vspace{1bp}{\fontsize{9.4bp}{11bp}\selectfont\B{#1}\par}}
\newcommand{\FigureRow}[1]{\par\addvspace{1bp}\noindent\begin{minipage}{\linewidth}\centering #1\end{minipage}\par\addvspace{1bp}}
\newcommand{\Eq}[2]{\par\Needspace{31bp}\noindent\hbox to\linewidth{\hfil$\displaystyle #1$\hfil\llap{\textup{(#2)}}}\par\vspace{3bp}}
'''

def esc(s):
    trans = {'\\': r'\textbackslash{}', '{': r'\{', '}': r'\}', '#': r'\#',
             '%': r'\%', '&': r'\&', '_': r'\_', '$': r'\$', '~': r'\textasciitilde{}', '^': r'\textasciicircum{}'}
    return ''.join(trans.get(c, c) for c in s)

emphasis = {
    '将汞灯下端铜柱对准入射狭缝下的铜柱': '将汞灯下端铜柱对准入射狭缝下的铜柱',
    '将出入射狭缝调节至0.1-0.2mm': '将出入射狭缝调节至0.1-0.2mm',
    '确保电控箱的负高压旋钮逆时针旋至最小值': '确保电控箱的负高压旋钮逆时针旋至最小值',
}

def body(s, bold_lead=False):
    t = esc(s).replace('△', r'$\triangle$')
    if bold_lead and '：' in t:
        a, b = t.split('：', 1)
        if len(a) <= 23:
            t = r'\B{' + a + '：}' + b
    for lead in emphasis:
        if s.startswith(lead):
            e = esc(lead)
            t = r'\B{' + e + '}' + t[len(e):]
            break
    return t

counters = {}
def label(p):
    n = p['numPr']
    if not n or n['numId'] in ['0', '28']:
        return '', None
    fmt = n['format']
    if fmt == 'bullet':
        return r'\textbullet', fmt
    value = counters.get(n['numId'], int(n['start']) - 1) + 1
    counters[n['numId']] = value
    item = chr(96 + value) if fmt == 'lowerLetter' else '一二三四五六七八九'[value-1] if fmt == 'chineseCountingThousand' else str(value)
    return n['label_pattern'].replace('%1', item), fmt

special = {
    27: r'\Eq{d\sin\theta=k\lambda}{1}',
    49: r'\FigureRow{\Pic{33}{144}{103.66}\Pic{34}{147}{107.2}\Caption{图1 光谱与波长图}}',
    57: r'\Eq{d\sin\theta=k\lambda,\qquad k=0,\,\pm1,\,\pm2,\,\ldots}{2}',
    58: r'\FigureRow{\Pic{37}{160}{110.63}\Pic{38}{122}{110.94}\Caption{图2 光栅原理光路图}}',
    64: r'\Eq{R=\dfrac{\lambda}{\Delta\lambda}=kN}{3}',
    71: r'\Eq{D=\dfrac{\Delta\theta}{\Delta\lambda}=\dfrac{k}{d\cos\theta}}{4}',
    113: r'''\FigureRow{\begin{minipage}[t]{.49\linewidth}\centering\vspace{0pt}\Pic{47}{207}{117.92}\Caption{图3 光谱仪的实验光路}\end{minipage}\hfill
\begin{minipage}[t]{.49\linewidth}\centering\vspace{0pt}{\raggedright 仪器结构如下图所示：\par}\Pic{48}{195}{116.76}\Caption{图4 仪器结构}\end{minipage}}''',
    136: r'\FigureRow{\Pic{52}{211}{116.35}\Pic{53}{212}{116.86}\Caption{图5 计算机界面}}',
    144: r'''\FigureRow{\setlength{\tabcolsep}{12bp}\renewcommand{\arraystretch}{1.18}
\begin{tabular}{|c|c|c|c|c|c|}\hline 汞谱线 & 404.7 nm & 435.8 nm & 546.1 nm & 577.0 nm & 579.0 nm\\\hline\end{tabular}}''',
}
skip = {50, 59, 114, 115, 116, 117, 137}
main_heads = {22, 33, 82, 118}
sub_heads = {34, 39, 83, 111, 119, 125, 168}
item_heads = {40, 52, 61, 76, 84, 92, 98, 102, 106, 126, 132, 139, 146, 152}
letter_heads = {62, 69, 79, 153, 158, 163}
lines = []
manifest = []
for p in paragraphs:
    i, s = p['index'], p['text'].strip()
    if i in skip:
        continue
    if i in special:
        lines.append(special[i])
        manifest.append({'index': i, 'kind': 'formula_or_original_figure'})
        continue
    if not s:
        continue
    prefix, fmt = label(p)
    text = (prefix + ' ' if prefix else '') + s
    if i == 139:
        lines.append(r'\Needspace{112bp}')
    if i in main_heads:
        lines.append(r'\MainHead{' + esc(text) + '}')
    elif i in sub_heads:
        lines.append(r'\SubHead{' + esc(text) + '}')
    elif i in letter_heads:
        lines.append(r'\par\addvspace{2bp}\Needspace{29bp}\ListPara{10.56}{15.84}{\B{' + esc(prefix) + '}}{\B{' + esc(s) + '}}')
        lines.append(r'\nobreak')
    elif i in item_heads:
        lines.append(r'\ItemHead{' + esc(text) + '}')
    elif i == 143:
        lines.append(r'\par\Needspace{38bp}\begin{center}\Caption{' + esc(s) + r'}\end{center}')
    elif fmt == 'bullet':
        left = '31.68' if i in {80, 81} or 154 <= i <= 166 else '21.12'
        lines.append(r'\ListPara{' + left + r'}{10.56}{\textbullet}{' + body(s, True) + '}')
    elif fmt == 'lowerLetter':
        lines.append(r'\ListPara{10.56}{15.84}{' + esc(prefix) + '}{' + body(s, True) + '}')
    elif fmt == 'decimal':
        left = '10.56' if i in {169, 170} else '0'
        lines.append(r'\ListPara{' + left + '}{18}{' + esc(prefix) + '}{' + body(s, True) + '}')
    else:
        lines.append(r'\BodyPara{' + body(s, i == 130) + '}')
    manifest.append({'index': i, 'text': s, 'label': prefix})

frame = r'''
\newgeometry{left=57.12bp,right=50.95bp,top=80bp,bottom=83bp}
\AddToShipoutPictureBG{\AtPageLowerLeft{\setlength{\unitlength}{1bp}
\put(51.6,76.89){\framebox(498,693){}}
\put(500.88,51.64){\FB\fontsize{9.12bp}{9.12bp}\selectfont\thepage}}}
\fontsize{10.56bp}{14.1bp}\selectfont
\raggedbottom\emergencystretch=12bp\widowpenalty=10000\clubpenalty=10000
'''
full = preamble + '\n'.join(assets) + '\n' + r'\begin{document}' + '\n' + (BASE / 'cover-current.tex').read_text() + frame + '\n'.join(lines) + '\n' + r'\end{document}' + '\n'
(OUT / '光栅光谱仪_预习版.tex').write_text(full)
(OUT / '_manifest_tmp.json').write_text(json.dumps(manifest, ensure_ascii=False, indent=2))
print(OUT / '光栅光谱仪_预习版.tex')
