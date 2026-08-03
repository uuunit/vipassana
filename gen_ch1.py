#!/usr/bin/env python3
"""Build chapter 1 HTML pages"""
import json, os, html as htmlmod, re

PROJ = "/Users/camac/www/vipassana"

# Load chapter 1 data
with open(f"{PROJ}/ch1_annotated.json") as f:
    ch1 = json.load(f)

# Load original text for quote extraction
with open(f"{PROJ}/ch1.json") as f:
    ch1_raw = json.load(f)
raw_map = {s['id']: s['text'] for s in ch1_raw}

# Chapter 1 page config - split 45 segments into pages
PAGES = [
    ("ch1-1", "探索 · 苦的真相", [s for s in ch1 if s['id'] in ['1-1','1-2','1-3','1-4','1-5','1-6','1-7','1-8']]),
    ("ch1-2", "探索 · 向内观察", [s for s in ch1 if s['id'] in ['1-9','1-10','1-11','1-12','1-13','1-14','1-15','1-16']]),
    ("ch1-3", "探索 · 解脱之道", [s for s in ch1 if s['id'] in ['1-17','1-18','1-19','1-20','1-21','1-22','1-23','1-24']]),
    ("ch1-4", "探索 · 问答与故事", [s for s in ch1 if s['id'] in ['1-25','1-26','1-27','1-28','1-29','1-30','1-31','1-32','1-33','1-34','1-35','1-36','1-37','1-38','1-39','1-40','1-41','1-42','1-43','1-44','1-45']]),
]

def esc(s):
    return htmlmod.escape(s or "")

def sec_img(sid):
    i = int(sid.split('-')[1])
    if i <= 8: return 'ch1-suffering.jpg'
    elif i <= 16: return 'ch1-journey.jpg'
    elif i <= 24: return 'ch1-teaching.jpg'
    else: return 'ch1-awakening.jpg'

CONTENT_CSS = '''
* { margin:0; padding:0; box-sizing:border-box; -webkit-text-size-adjust:100%; }
body { font-family:'Cormorant Garamond','Noto Serif SC','STSong','Georgia',serif; background:#131B18; color:#E6E1DA; line-height:1.9; font-size:clamp(17px,3.5vw,18px); -webkit-font-smoothing:antialiased; letter-spacing:.03em; }
.header { position:sticky; top:0; z-index:50; background:rgba(19,27,24,.92); backdrop-filter:blur(12px); padding:10px 16px; display:flex; align-items:center; justify-content:space-between; border-bottom:1px solid rgba(196,155,91,.12); }
.header a { color:rgba(234,227,210,.5); text-decoration:none; font-size:12px; font-family:system-ui,sans-serif; }
.header a:hover { color:#C49B5B; }
.header-title { color:rgba(234,227,210,.3); font-size:11px; font-family:system-ui,sans-serif; }
.container { max-width:680px; margin:0 auto; padding:16px 14px 40px; }
.section { margin-bottom:32px; padding:12px; border-radius:6px; transition:background .3s; }
.section:hover { background:rgba(196,155,91,.02); }
.para-num { font-size:10px; color:#C49B5B; font-family:system-ui,sans-serif; margin-bottom:4px; opacity:.6; }
.section-img { margin-bottom:12px; }
.section-img img { width:100%; border-radius:6px; display:block; border:1px solid rgba(196,155,91,.12); }
.section-head { font-size:clamp(15px,2.6vw,18px); font-weight:500; color:#E6E1DA; margin-bottom:10px; }
.quote { border-left:2px solid rgba(196,155,91,.3); padding:8px 12px; margin-bottom:10px; font-size:clamp(14px,2.6vw,16px); color:rgba(234,227,210,.8); line-height:1.85; }
.quote p { margin-bottom:6px; }
.quote p:last-child { margin-bottom:0; }
.annot { font-size:clamp(13px,2.5vw,15px); color:rgba(234,227,210,.6); line-height:1.8; }
.annot-label { font-size:9px; color:rgba(196,155,91,.4); letter-spacing:2px; margin-bottom:4px; font-family:system-ui,sans-serif; }
.golden { background:rgba(13,20,18,.6); border-left:2px solid #C49B5B; padding:10px 14px; margin-bottom:10px; border-radius:0 4px 4px 0; }
.golden-label { font-size:9px; color:rgba(196,155,91,.4); letter-spacing:2px; margin-bottom:3px; font-family:system-ui,sans-serif; }
.golden-text { font-size:clamp(14px,2.6vw,16px); color:#E6E1DA; font-style:italic; line-height:1.7; }
.nav { display:flex; gap:8px; margin-top:24px; }
.nb { display:flex; align-items:center; justify-content:center; flex:1; padding:14px; background:rgba(255,255,255,.03); border-radius:8px; text-decoration:none; color:rgba(234,227,210,.6); font-size:14px; border:1px solid rgba(196,155,91,.12); min-height:48px; font-family:system-ui,sans-serif; }
.nb:hover { border-color:#C49B5B; color:#C49B5B; }
.nb-d { visibility:hidden; }
.footer { text-align:center; padding:20px; color:rgba(234,227,210,.15); font-size:11px; }
'''

def gen_page(fn, title, sections):
    total = len(PAGES)
    idx = next(i for i, (f,_,_) in enumerate(PAGES) if f == fn)
    prev_link = f'<a class="nb" href="{PAGES[idx-1][0]}.html">← 上一页</a>' if idx > 0 else '<span class="nb nb-d"></span>'
    next_link = f'<a class="nb" href="{PAGES[idx+1][0]}.html">下一页 →</a>' if idx < total - 1 else '<span class="nb nb-d"></span>'
    
    cards = []
    for s in sections:
        sid = s['id']
        text = raw_map.get(sid, [])
        im = sec_img(sid)
        g = s.get('golden','').strip()
        g_html = f'''<div class="golden"><div class="golden-label">金句</div><div class="golden-text">「{esc(g)}」</div></div>''' if g else ''
        q = ''.join(f'<p>{esc(l)}</p>' for l in text)
        cards.append(f'''<div class="section">
  <div class="para-num">¶ {esc(sid)}</div>
  <div class="section-img"><img src="img/{im}" alt="" loading="lazy"></div>
  {g_html}
  <div class="quote">{q}</div>
  <div class="annot"><div class="annot-label">注释</div>{esc(s["annotation"])}</div>
</div>''')
    
    return f'''<!DOCTYPE html>
<html lang="zh-CN">
<head><meta charset="UTF-8"><meta name="viewport" content="width=device-width,initial-scale=1.0"><title>{esc(title)} — 内观</title><style>{CONTENT_CSS}</style></head>
<body>
<div class="header">
  <a href="index.html">← 目录</a>
  <span class="header-title">{esc(title)}</span>
</div>
<div class="container">
  {''.join(cards)}
  <div class="nav">{prev_link}{next_link}</div>
</div>
<div class="footer"><a href="index.html" style="color:rgba(196,155,91,.3);text-decoration:none;">返回目录</a></div>
</body>
</html>'''

# Generate all chapter 1 pages
for fn, title, sections in PAGES:
    html = gen_page(fn, title, sections)
    with open(f"{PROJ}/{fn}.html", "w") as f:
        f.write(html)
    print(f'✓ {fn}.html ({len(html)} bytes)')

print("Done!")