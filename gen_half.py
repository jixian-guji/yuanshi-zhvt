# -*- coding: utf-8 -*-
"""为册2拆分生成两个半册 tex（因为内存限制，无法一次编译46卷）。"""
import json, re, sys
sys.path.insert(0, '.')
from build_quanben import PREAMBLE, clean, tex_escape
from pua_map_yuanshi import map_pua

vols_half1 = json.load(open('vols_half1.json', encoding='utf-8'))
vols_half2 = json.load(open('vols_half2.json', encoding='utf-8'))

def build_half(vols, lo, hi, book_name, stem_prefix):
    vols_filtered = [v for v in vols if lo <= v['no'] <= hi]
    vols_filtered.sort(key=lambda v: v['no'])
    pre = PREAMBLE.replace('@@CE@@', book_name)
    parts = [pre]
    # \clearpage + \setcounter{page}{1} (newline-separated)
    parts.append('\clearpage\n\setcounter{page}{1}')
    for v in vols_filtered:
        out = []
        out.append('%% ========== 卷%d %s·%s ==========\n' % (v['no'], v['bu'], map_pua(v['title'])))
        out.append('\juanj{%s}{%s~%s}{%d}\n' % (v['bu'], v['juanstr'], v['title'], v['no']))
        for p in v['paras']:
            p = clean(p)
            if not p:
                continue
            m = re.match(r'(论曰|赞曰)', p)
            if m:
                out.append('{\shuzanfont %s}\hspace*{1em}%s\n' % (tex_escape(m.group(1)), tex_escape(p[m.end():].strip())))
            else:
                out.append('\hspace*{2em}%s\\\\\n' % tex_escape(p))
        for i in range(len(out)-1, -1, -1):
            if out[i].startswith('\hspace*{2em}') and out[i].endswith('\\\\\n'):
                out[i] = out[i][:-3] + '\par\n'
                break
        parts.append(''.join(out))
    parts.append('\end{document}\n')
    tex = ''.join(parts)
    open('%s.tex' % stem_prefix, 'w', encoding='utf-8').write(tex)
    print('%s.tex generated (%d 卷)' % (stem_prefix, len(vols_filtered)))

build_half(vols_half1, 21, 33, '志一', 'yuanshi_2_half1')
build_half(vols_half2, 34, 66, '志一', 'yuanshi_2_half2')