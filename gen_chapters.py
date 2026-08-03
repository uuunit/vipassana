#!/usr/bin/env python3
"""Build all chapter HTML pages"""
import json, os, html as htmlmod

PROJ = "/Users/camac/www/vipassana"

CHAPTER_NAMES = {2:'起点',3:'苦的直接起因',4:'问题的根源',5:'戒的训练',6:'定的训练',7:'慧的训练',8:'觉知与平等心',9:'目标',10:'生活的艺术'}

# Load all annotated data
ch_data = {}
for ch in range(2, 11):
    with open(f'{PROJ}/ch{ch}_annotated.json') as f:
        ch_data[ch] = json.load(f)

# Load raw text
raw = {}
for ch in range(2, 11):
    with open(f'{PROJ}/ch{ch}.json') as f:
        for s in json.load(f):
            raw[s['id']] = s['text']

def esc(s):
    return htmlmod.escape(s or "")

# Define pages: split each chapter into 2 pages
PAGES = []
for ch in range(2, 11):
    sections = ch_data[ch]
    name = CHAPTER_NAMES[ch]
    mid = len(sections) // 2
    p1 = [(s, raw.get(s['id'], [])) for s in sections[:mid]]
    p2 = [(s, raw.get(s['id'], [])) for s in sections[mid:]]
    PAGES.append((f'ch{ch}-1', f'第{ch}章 {name}（上）', p1, ch))
    PAGES.append((f'ch{ch}-2', f'第{ch}章 {name}（下）', p2, ch))

CSS = '''
* { margin:0; padding:0; box-sizing:border-box; -webkit-text-size-adjust:100%; }
body { font-family:'Cormorant Garamond','Noto Serif SC','STSong','Georgia',serif; background:#131B18; color:#E6E1DA; line-height:1.9; font-size:clamp(17px,3.5vw,18px); -webkit-font-smoothing:antialiased; letter-spacing:.03em; }
.header { position:sticky; top:0; z-index:50; background:rgba(19,27,24,.92); backdrop-filter:blur(12px); padding:10px 16px; display:flex; align-items:center; justify-content:space-between; border-bottom:1px solid rgba(196,155,91,.12); }
.header a { color:rgba(234,227,210,.5); text-decoration:none; font-size:12px; font-family:system-ui,sans-serif; }
.header a:hover { color:#C49B5B; }
.header-title { color:rgba(234,227,210,.3); font-size:11px; font-family:system-ui,sans-serif; }
.container { max-width:680px; margin:0 auto; padding:16px 14px 40px; }
.section { margin-bottom:32px; padding:12px; border-radius:6px; }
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

def gen(fn, title, sections, ch):
    total = len(PAGES)
    idx = next(i for i, (f,_,_,_) in enumerate(PAGES) if f == fn)
    prev = f'<a class="nb" href="{PAGES[idx-1][0]}.html">← 上一页</a>' if idx > 0 else '<span class="nb nb-d"></span>'
    nextp = f'<a class="nb" href="{PAGES[idx+1][0]}.html">下一页 →</a>' if idx < total - 1 else '<span class="nb nb-d"></span>'
    img = f'ch{ch}.jpg'
    # Use multiple illustrations per chapter based on section index
    img_map = {
        2: ['ch2-start.jpg','ch2-breath.jpg','ch2.jpg','ch2-inner.jpg','ch2-body.jpg','ch2-elements.jpg','ch2-mind.jpg','ch2-awareness.jpg','ch2-aggregates.jpg'],
        3: ['ch3-karma.jpg','ch3-cycle.jpg','ch3.jpg','ch3-desire.jpg','ch3-actions.jpg','ch3-seed.jpg','ch3-freedom.jpg','ch3-samsara.jpg'],
        4: ['ch4-mirror.jpg','ch4-roots.jpg','ch4-mind.jpg','ch4.jpg','ch4-root.jpg','ch4-attachment.jpg','ch4-ego.jpg','ch4-dependent.jpg','ch4-three.jpg','ch4-flow.jpg','ch4-liberation.jpg'],
        5: ['ch5-discipline.jpg','ch5-precepts.jpg','ch5.jpg','ch5-sila.jpg','ch5-speech.jpg','ch5-action.jpg','ch5-livelihood.jpg','ch5-mindful.jpg'],
        6: ['ch6-concentration.jpg','ch6-calm.jpg','ch6.jpg','ch6-effort.jpg','ch6-mindfulness.jpg','ch6-stillness.jpg','ch6-breath.jpg'],
        7: ['ch7-wisdom.jpg','ch7-insight.jpg','ch7-anicca.jpg','ch7.jpg','ch7-thought.jpg','ch7-view.jpg','ch7-practice.jpg','ch7-anatta.jpg','ch7-equanimity.jpg','ch7-liberation.jpg'],
        8: ['ch8-equanimity.jpg','ch8-awareness.jpg','ch8.jpg','ch8-two.jpg','ch8-rooting.jpg','ch8-eradicate.jpg','ch8-observe.jpg','ch8-accumulation.jpg'],
        9: ['ch9-summit.jpg','ch9-nibbana.jpg','ch9.jpg','ch9-ultimate.jpg','ch9-happiness.jpg','ch9-goal.jpg'],
        10: ['ch10-mindful.jpg','ch10-compassion.jpg','ch10.jpg','ch10-art.jpg','ch10-dhamma.jpg','ch10-sharing.jpg','ch10-cycle.jpg','ch10-peace.jpg'],
    }
    imgs = img_map.get(ch, [f'ch{ch}.jpg'])
    
    cards = []
    for idx, (s, text) in enumerate(sections):
        sid = s['id']
        g = s.get('golden','').strip()
        g_html = f'''<div class="golden"><div class="golden-label">金句</div><div class="golden-text">「{esc(g)}」</div></div>''' if g else ''
        q = ''.join(f'<p>{esc(l)}</p>' for l in text)
        img = imgs[idx % len(imgs)]
        cards.append(f'''<div class="section">
  <div class="para-num">¶ {esc(sid)}</div>
  <div class="section-img"><img src="img/{img}" alt="" loading="lazy"></div>
  {g_html}
  <div class="quote">{q}</div>
  <div class="annot"><div class="annot-label">注释</div>{esc(s["annotation"])}</div>
</div>''')
    
    return f'''<!DOCTYPE html>
<html lang="zh-CN">
<head><meta charset="UTF-8"><meta name="viewport" content="width=device-width,initial-scale=1.0"><title>{esc(title)} — 内观</title><style>{CSS}</style></head>
<body>
<div class="header">
  <a href="index.html">← 目录</a>
  <span class="header-title">{esc(title)}</span>
</div>
<div class="container">
  {''.join(cards)}
  <div class="nav">{prev}{nextp}</div>
</div>
<div class="footer"><a href="index.html" style="color:rgba(196,155,91,.3);text-decoration:none;">返回目录</a></div>
</body>
</html>'''

for fn, title, sections, ch in PAGES:
    html = gen(fn, title, sections, ch)
    with open(f'{PROJ}/{fn}.html', 'w') as f:
        f.write(html)
    print(f'{fn}.html ({len(html)} bytes)')

print(f'\n总计 {len(PAGES)} 页')