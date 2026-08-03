#!/usr/bin/env python3
"""v4 — 精读内页：暗黑热带禅意 + 双栏 + 注释抽屉 + 语音"""
import json, os, html, re
from datetime import datetime

PROJ = "/Users/camac/www/vipassana"
DATA = json.load(open(f"{PROJ}/annotated-data.json"))
REVIEWS = json.load(open(f"{PROJ}/weread_reviews.json"))

PAGES = [
    ("index", "首页", []),
    ("p1", "简介 上", ["0-1","0-2","0-3","0-4"]),
    ("p2", "简介 中", ["0-5","0-6","0-7","0-8"]),
    ("p3", "简介 下", ["0-9","0-10","0-11","0-12","0-13"]),
    ("p4", "序言与前言", ["0-14","0-15","0-16"]),
    ("p5", "葛印卡演讲 上", ["0-17","0-18","0-19","0-20","0-21","0-22"]),
    ("p6", "葛印卡演讲 下", ["0-23","0-24","0-25","0-26","0-27","0-28","0-29"]),
]

def esc(s):
    return html.escape(s or "")

def sec_img(sid):
    if sid.startswith('1-'):
        i = int(sid.split('-')[1])
        if i <= 8: return 'ch1-suffering'
        elif i <= 16: return 'ch1-journey'
        elif i <= 24: return 'ch1-teaching'
        else: return 'ch1-awakening'
    ch = sid.split('-')[0]
    if ch in [str(i) for i in range(2, 11)]:
        return f'ch{ch}'
    m = {
        '0-1':'invitation','0-2':'inner-space','0-3':'insight',
        '0-4':'schedule','0-5':'struggle','0-6':'struggle',
        '0-7':'clear-lake','0-8':'surgery','0-9':'lineage',
        '0-10':'story','0-11':'story','0-12':'story','0-13':'story',
        '0-14':'path-light','0-15':'lineage','0-16':'lineage',
        '0-17':'path-light','0-18':'path-light','0-19':'inner-space',
        '0-20':'burning','0-21':'schedule','0-22':'key-door',
        '0-23':'key-door','0-24':'heaven-hell','0-25':'insight',
        '0-26':'radiance','0-27':'radiance','0-28':'radiance','0-29':'radiance',
    }
    base = m.get(sid, 'cover')
    return f'<img src="img/{base}.webp" alt="" loading="lazy" onclick="openLightbox(this.src)">'

def gen_index():
    # Group pages by chapter
    groups = [
        ("前言", ["p1","p2","p3","p4","p5","p6"]),
        ("第一章 探索", ["ch1-1","ch1-2","ch1-3","ch1-4"]),
        ("第二章 起点", ["ch2-1","ch2-2"]),
        ("第三章 苦的直接起因", ["ch3-1","ch3-2"]),
        ("第四章 问题的根源", ["ch4-1","ch4-2"]),
        ("第五章 戒的训练", ["ch5-1","ch5-2"]),
        ("第六章 定的训练", ["ch6-1","ch6-2"]),
        ("第七章 慧的训练", ["ch7-1","ch7-2"]),
        ("第八章 觉知与平等心", ["ch8-1","ch8-2"]),
        ("第九章 目标", ["ch9-1","ch9-2"]),
        ("第十章 生活的艺术", ["ch10-1","ch10-2"]),
    ]
    
    chapters_html = ''
    page_titles = {
        "p1":"简介 上","p2":"简介 中","p3":"简介 下","p4":"序言与前言","p5":"葛印卡演讲 上","p6":"葛印卡演讲 下",
        "ch1-1":"第一章 探索（上）","ch1-2":"第一章 探索（中）","ch1-3":"第一章 探索（下）","ch1-4":"第一章 问答与故事",
        "ch2-1":"第二章 起点（上）","ch2-2":"第二章 起点（下）",
        "ch3-1":"第三章 苦的直接起因（上）","ch3-2":"第三章 苦的直接起因（下）",
        "ch4-1":"第四章 问题的根源（上）","ch4-2":"第四章 问题的根源（下）",
        "ch5-1":"第五章 戒的训练（上）","ch5-2":"第五章 戒的训练（下）",
        "ch6-1":"第六章 定的训练（上）","ch6-2":"第六章 定的训练（下）",
        "ch7-1":"第七章 慧的训练（上）","ch7-2":"第七章 慧的训练（下）",
        "ch8-1":"第八章 觉知与平等心（上）","ch8-2":"第八章 觉知与平等心（下）",
        "ch9-1":"第九章 目标（上）","ch9-2":"第九章 目标（下）",
        "ch10-1":"第十章 生活的艺术（上）","ch10-2":"第十章 生活的艺术（下）",
    }
    page_counts = {"p1":4,"p2":4,"p3":5,"p4":3,"p5":6,"p6":7,"ch1-1":8,"ch1-2":8,"ch1-3":8,"ch1-4":21,"ch2-1":16,"ch2-2":17,"ch3-1":15,"ch3-2":16,"ch4-1":25,"ch4-2":26,"ch5-1":23,"ch5-2":23,"ch6-1":26,"ch6-2":26,"ch7-1":35,"ch7-2":36,"ch8-1":28,"ch8-2":28,"ch9-1":22,"ch9-2":22,"ch10-1":27,"ch10-2":28}
    for i, (group_name, page_list) in enumerate(groups):
        pages_html = ''
        for fn in page_list:
            title = page_titles.get(fn, fn)
            count = page_counts.get(fn, 0)
            pages_html += f'<a class="sub-link" href="{fn}.html"><span class="sub-title">{title}</span><span class="sub-count">{count} 段</span></a>'
        chapters_html += f'''<div class="ch-group">
  <div class="ch-group-head" onclick="event.preventDefault();var b=this.nextElementSibling;b.classList.toggle('open');this.querySelector('.ch-toggle').textContent=b.classList.contains('open')?'−':'+'">
    <span class="ch-group-title">{group_name}</span>
    <span class="ch-toggle">+</span>
  </div>
  <div class="ch-group-body">{pages_html}</div>
</div>'''
    reviews_html = ''
    sorted_reviews = sorted(REVIEWS, key=lambda x: int(x.get('likes',0)), reverse=True)
    for i, r in enumerate(sorted_reviews):
        dt = datetime.fromtimestamp(r['time']).strftime('%Y-%m-%d') if r.get('time') else ''
        stars = '★' * int(r['star']/20) if r.get('star') else ''
        cls = 'review-card' if i < 3 else 'review-card review-hidden'
        reviews_html += f'''<div class="{cls}"><div class="review-head">{esc(r['author'])} · {stars} · {dt} · {int(r['likes'])}赞</div><div class="review-text">{esc(r['content'][:300])}</div></div>'''
    more_btn = ''
    if len(REVIEWS) > 3:
        more_btn = '<button class="more-btn" onclick="var h=document.querySelectorAll(\'.review-hidden\');h.forEach(function(e){e.style.display=\'block\'});this.style.display=\'none\'">展开全部 {n} 条书评 →</button>'.replace('{n}', str(len(REVIEWS)))
    
    search_script = '''<script src="search-index.json" id="search-data"></script>
<script>
var searchIndex = [];
fetch('search-index.json').then(function(r){return r.json()}).then(function(d){searchIndex=d});
function doSearch(q) {
  var el=document.getElementById('search-results');
  if(!q||q.length<2){el.innerHTML='';return;}
  var kw=q.toLowerCase();
  var hits=searchIndex.filter(function(s){return s.title.toLowerCase().indexOf(kw)>=0||s.text.toLowerCase().indexOf(kw)>=0||s.golden.toLowerCase().indexOf(kw)>=0});
  if(hits.length===0){el.innerHTML='<div style="padding:10px;font-size:12px;color:rgba(234,227,210,.3)">未找到相关内容</div>';return;}
  el.innerHTML=hits.slice(0,8).map(function(s){return '<a class="search-item" href="'+s.page+'"><div class="search-item-title">'+s.title+'</div><div class="search-item-text">'+s.text.slice(0,100)+'</div></a>'}).join('');
}
function toggleSearch(el) {
  el.classList.toggle('open');
  var w=el.nextElementSibling;
  w.classList.toggle('open');
  if(w.classList.contains('open')){w.querySelector('.search-box').focus()}
  else{w.querySelector('.search-box').value='';document.getElementById('search-results').innerHTML=''}
}
</script>'''
    return f'''<!DOCTYPE html>
<html lang="zh-CN">
<head><meta charset="UTF-8"><meta name="viewport" content="width=device-width,initial-scale=1.0"><title>{DATA["book"]}</title>
<link rel="icon" type="image/svg+xml" href="img/favicon.svg">
<style>
* {{ margin:0; padding:0; box-sizing:border-box; }}
body {{ font-family:'Cormorant Garamond','Noto Serif SC','STSong','Georgia',serif; background:#0D1412; color:#EAE3D2; -webkit-font-smoothing:antialiased; overflow-x:hidden; }}
.particles {{ position:fixed; inset:0; pointer-events:none; z-index:1; overflow:hidden; }}
.particle {{ position:absolute; bottom:-20px; background:radial-gradient(ellipse at center, rgba(196,155,91,.15) 0%, transparent 70%); border-radius:50%; animation:smokeRise linear infinite; }}
.particle-smoke {{ width:120px; height:60px; filter:blur(8px); opacity:.3; }}
.particle-mid {{ width:60px; height:30px; filter:blur(4px); opacity:.2; }}
.particle-spark {{ width:3px; height:3px; background:rgba(196,155,91,.5); border-radius:50%; filter:blur(1px); opacity:.6; }}
@keyframes smokeRise {{
  0% {{ transform:translateY(0) translateX(0) scale(1); opacity:0; }}
  10% {{ opacity:var(--po, .3); }}
  60% {{ opacity:var(--po, .3); }}
  90% {{ opacity:0; }}
  100% {{ transform:translateY(-110vh) translateX(var(--dx, 50px)) scale(1.5); opacity:0; }}
}}
.hero {{ position:relative; height:100vh; min-height:700px; overflow:hidden; display:flex; align-items:center; justify-content:center; }}
.hero-bg {{ position:absolute; inset:0; }}
.hero-bg img {{ width:100%; height:100%; object-fit:cover; animation:heroZoom 6s ease-out forwards; }}
@keyframes heroZoom {{ 0% {{ transform:scale(1.08); opacity:.85; }} 100% {{ transform:scale(1); opacity:1; }} }}
.hero-overlay {{ position:absolute; inset:0; background:linear-gradient(180deg,rgba(13,20,18,.3) 0%,rgba(13,20,18,.6) 40%,rgba(13,20,18,.95) 100%); }}
.hero-content {{ position:relative; z-index:3; text-align:center; padding:0 24px; max-width:600px; animation:fadeUp 2s ease-out .5s both; }}
@keyframes fadeUp {{ 0% {{ opacity:0; transform:translateY(30px); }} 100% {{ opacity:1; transform:translateY(0); }} }}
.hero-sym {{ font-size:36px; opacity:.25; letter-spacing:12px; display:block; margin-bottom:16px; color:#C49B5B; }}
.hero-title {{ color:#EAE3D2; font-size:clamp(28px,5vw,48px); font-weight:400; letter-spacing:.1em; margin-bottom:12px; line-height:1.25; text-shadow:0 0 40px rgba(196,155,91,.08),0 4px 20px rgba(0,0,0,.3); }}
.hero-sub {{ color:rgba(234,227,210,.5); font-size:clamp(13px,2.2vw,15px); margin-bottom:4px; font-family:system-ui,sans-serif; letter-spacing:2px; }}
.hero-author {{ color:rgba(234,227,210,.3); font-size:clamp(11px,1.8vw,13px); font-family:system-ui,sans-serif; margin-bottom:24px; }}
.hero-divider {{ width:60px; height:1px; background:linear-gradient(90deg,transparent,#C49B5B,transparent); margin:0 auto 20px; }}
.hero-tagline {{ font-size:clamp(12px,2vw,14px); color:rgba(196,155,91,.6); letter-spacing:3px; font-family:system-ui,sans-serif; }}
.hero-btn {{ display:inline-block; margin-top:28px; padding:14px 36px; border:1px solid rgba(196,155,91,.4); border-radius:30px; background:rgba(13,20,18,.6); backdrop-filter:blur(8px); color:#EAE3D2; text-decoration:none; font-size:14px; letter-spacing:2px; font-family:system-ui,sans-serif; transition:all .4s; }}
.hero-btn:hover {{ border-color:#C49B5B; background:rgba(155,75,56,.3); box-shadow:0 0 30px rgba(196,155,91,.15); transform:translateY(-2px); }}

/* === Search === */
.search-wrap {{ position:relative; max-width:580px; margin:0 auto 20px; padding:0 16px; z-index:2; }}
.search-row {{ display:flex; align-items:center; gap:0; }}
.search-lotus {{ flex-shrink:0; width:28px; height:28px; display:flex; align-items:center; justify-content:center; cursor:pointer; border-radius:50%; border:1px solid rgba(155,120,80,.15); background:transparent; transition:all .4s cubic-bezier(.4,0,.2,1); }}
.search-lotus:hover {{ border-color:rgba(196,155,91,.3); box-shadow:0 0 16px rgba(196,155,91,.05); }}
.search-lotus svg {{ opacity:.5; transition:opacity .3s; }}
.search-lotus:hover svg {{ opacity:.9; }}
.search-lotus .lp {{ transform-origin:12px 16px; transition:all .5s cubic-bezier(.34,1.56,.64,1); }}
.search-lotus.open .lp1 {{ transform:rotate(-30deg); }}
.search-lotus.open .lp2 {{ transform:rotate(30deg); }}
.search-lotus.open .lp3 {{ transform:rotate(-15deg) scale(1.1); }}
.search-lotus.open .lp4 {{ transform:rotate(15deg) scale(1.1); }}
.search-lotus.open .lp5 {{ transform:scale(1.15); opacity:.7; }}
.search-lotus.open .lp6 {{ opacity:.6; }}
.search-box-wrap {{ overflow:hidden; max-width:0; transition:max-width .4s cubic-bezier(.4,0,.2,1),opacity .3s; opacity:0; flex:1; }}
.search-box-wrap.open {{ max-width:500px; opacity:1; }}
.search-box {{ width:100%; padding:6px 10px 6px 28px; background:rgba(40,28,18,.4); border:1px solid rgba(155,120,80,.15); border-radius:6px; color:#EAE3D2; font-size:12px; font-family:system-ui,sans-serif; outline:none; transition:border-color .3s,box-shadow .3s; }}
.search-box:focus {{ border-color:rgba(196,155,91,.3); box-shadow:0 0 12px rgba(196,155,91,.04); }}
.search-box::placeholder {{ color:rgba(234,227,210,.2); font-size:11px; }}
.search-box-icon {{ position:absolute; left:8px; top:50%; transform:translateY(-50%); color:rgba(196,155,91,.25); font-size:11px; pointer-events:none; }}
.search-results {{ max-width:580px; margin:0 auto 20px; padding:0 16px; position:relative; z-index:2; }}
.search-item {{ display:block; padding:10px 14px; background:rgba(255,255,255,.03); border-radius:6px; margin-bottom:6px; text-decoration:none; border:1px solid rgba(196,155,91,.08); transition:all .2s; }}
.search-item:hover {{ background:rgba(196,155,91,.06); border-color:rgba(196,155,91,.2); }}
.search-item-title {{ font-size:13px; color:var(--gold); margin-bottom:2px; }}
.search-item-text {{ font-size:11px; color:rgba(234,227,210,.4); line-height:1.4; }}
.container {{ max-width:580px; margin:0 auto; padding:48px 16px; position:relative; z-index:2; }}
.section-label {{ font-size:10px; color:rgba(196,155,91,.5); letter-spacing:4px; margin-bottom:20px; font-family:system-ui,sans-serif; text-transform:uppercase; }}
.ch-link {{ display:flex; align-items:center; padding:16px 18px; background:rgba(255,255,255,.04); border-radius:8px; margin-bottom:10px; text-decoration:none; color:rgba(234,227,210,.8); border:1px solid rgba(196,155,91,.12); transition:all .3s; }}
.ch-link:hover {{ border-color:rgba(196,155,91,.3); background:rgba(255,255,255,.06); transform:translateY(-1px); }}
.ch-num {{ display:flex; align-items:center; justify-content:center; width:32px; height:32px; border-radius:50%; background:rgba(196,155,91,.15); color:#C49B5B; font-size:11px; flex-shrink:0; font-family:system-ui,sans-serif; font-weight:500; }}
.ch-info {{ margin-left:14px; flex:1; }}
.ch-title {{ display:block; font-size:clamp(15px,2.6vw,17px); margin-bottom:2px; }}
.ch-count {{ display:block; font-size:11px; color:rgba(234,227,210,.3); font-family:system-ui,sans-serif; }}
.ch-arrow {{ color:rgba(196,155,91,.3); font-size:18px; font-family:system-ui,sans-serif; transition:transform .3s; }}
.ch-link:hover .ch-arrow {{ transform:translateX(4px); color:#C49B5B; }}
.ch-group {{ margin-bottom:6px; }}
.ch-group-head {{ display:flex; align-items:center; justify-content:space-between; padding:12px 16px; background:rgba(255,255,255,.03); border-radius:6px; cursor:pointer; border:1px solid rgba(196,155,91,.08); transition:all .2s; }}
.ch-group-head:hover {{ background:rgba(196,155,91,.06); border-color:rgba(196,155,91,.2); }}
.ch-group-title {{ font-size:clamp(14px,2.5vw,16px); color:rgba(234,227,210,.8); }}
.ch-toggle {{ font-size:18px; color:var(--gold); width:24px; text-align:center; }}
.ch-group-body {{ max-height:0; overflow:hidden; transition:max-height .3s ease; }}
.ch-group-body.open {{ max-height:500px; }}
.sub-link {{ display:flex; align-items:center; padding:10px 16px 10px 28px; text-decoration:none; color:rgba(234,227,210,.5); font-size:clamp(12px,2.2vw,14px); border-left:1px solid rgba(196,155,91,.08); margin-left:16px; transition:all .2s; }}
.sub-link:hover {{ color:var(--gold); border-left-color:var(--gold); }}
.sub-count {{ margin-left:auto; font-size:10px; color:rgba(234,227,210,.2); font-family:system-ui,sans-serif; }}
.reviews {{ margin-top:40px; }}
.review-card {{ background:rgba(255,255,255,.03); border-radius:6px; padding:14px 16px; margin-bottom:10px; border:1px solid rgba(196,155,91,.1); }}
.review-hidden {{ display:none; }}
.review-head {{ font-size:11px; color:rgba(196,155,91,.5); margin-bottom:4px; font-family:system-ui,sans-serif; }}
.review-text {{ font-size:clamp(13px,2.4vw,14px); color:rgba(234,227,210,.6); line-height:1.7; }}
.more-btn {{ display:block; width:100%; padding:14px; margin-top:8px; background:transparent; border:1px solid rgba(196,155,91,.25); border-radius:8px; color:rgba(196,155,91,.7); font-size:13px; font-family:system-ui,sans-serif; cursor:pointer; transition:all .35s; letter-spacing:2px; }}
.more-btn:hover {{ background:rgba(196,155,91,.08); border-color:rgba(196,155,91,.5); color:#C49B5B; letter-spacing:3px; }}
.footer {{ text-align:center; padding:40px 16px; color:rgba(234,227,210,.2); font-size:clamp(10px,1.6vw,12px); line-height:1.6; position:relative; z-index:2; }}
</style>
</head>
<body>
<div class="particles">
  <div class="particle particle-smoke" style="left:15%;animation-duration:18s;animation-delay:0s;--dx:30px;--po:.25"></div>
  <div class="particle particle-smoke" style="left:45%;animation-duration:22s;animation-delay:3s;--dx:-20px;--po:.2"></div>
  <div class="particle particle-smoke" style="left:75%;animation-duration:20s;animation-delay:6s;--dx:40px;--po:.3"></div>
  <div class="particle particle-mid" style="left:25%;animation-duration:15s;animation-delay:2s;--dx:-30px;--po:.15"></div>
  <div class="particle particle-mid" style="left:55%;animation-duration:17s;animation-delay:5s;--dx:25px;--po:.2"></div>
  <div class="particle particle-mid" style="left:85%;animation-duration:19s;animation-delay:8s;--dx:-15px;--po:.15"></div>
  <div class="particle particle-mid" style="left:35%;animation-duration:14s;animation-delay:1s;--dx:20px;--po:.25"></div>
  <div class="particle particle-mid" style="left:65%;animation-duration:16s;animation-delay:4s;--dx:-25px;--po:.2"></div>
  <div class="particle particle-spark" style="left:10%;animation-duration:12s;animation-delay:0.5s;--dx:15px;--po:.5"></div>
  <div class="particle particle-spark" style="left:30%;animation-duration:14s;animation-delay:2.5s;--dx:-10px;--po:.4"></div>
  <div class="particle particle-spark" style="left:50%;animation-duration:11s;animation-delay:4.5s;--dx:20px;--po:.5"></div>
  <div class="particle particle-spark" style="left:70%;animation-duration:13s;animation-delay:6.5s;--dx:-15px;--po:.4"></div>
  <div class="particle particle-spark" style="left:90%;animation-duration:10s;animation-delay:8.5s;--dx:10px;--po:.5"></div>
  <div class="particle particle-spark" style="left:20%;animation-duration:15s;animation-delay:1.5s;--dx:-20px;--po:.3"></div>
  <div class="particle particle-spark" style="left:60%;animation-duration:12s;animation-delay:3.5s;--dx:15px;--po:.4"></div>
  <div class="particle particle-spark" style="left:40%;animation-duration:16s;animation-delay:5.5s;--dx:-10px;--po:.3"></div>
  <div class="particle particle-spark" style="left:80%;animation-duration:13s;animation-delay:7.5s;--dx:25px;--po:.4"></div>
  <div class="particle particle-spark" style="left:5%;animation-duration:9s;animation-delay:9s;--dx:-5px;--po:.5"></div>
  <div class="particle particle-spark" style="left:95%;animation-duration:11s;animation-delay:10s;--dx:8px;--po:.3"></div>
</div>
<div class="hero">
  <div class="hero-bg"><img src="img/hero-buddha.webp" alt=""></div>
  <div class="hero-overlay"></div>
  <div class="hero-content">
    <span class="hero-sym">☸</span>
    <div class="hero-title">{esc(DATA["book"])}</div>
    <div class="hero-sub">{esc(DATA["author"])}</div>
    <div class="hero-author">海南出版社 · 台湾内观禅修基金会翻译小组译</div>
    <div class="hero-divider"></div>
    <div class="hero-tagline">觉知当下 · 离苦得乐 · 向内的心灵朝圣</div>
    <a class="hero-btn" href="#content">开启精读</a>
  </div>
</div>
<div class="search-wrap">
  <div class="search-row">
    <div class="search-lotus" onclick="toggleSearch(this)">
      <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="rgba(196,155,91,.6)" stroke-width="1.1">
        <path class="lp lp1" d="M12 18C12 18 8 14 8 11C8 8.5 9.5 6 12 4" stroke-linecap="round"/>
        <path class="lp lp2" d="M12 18C12 18 16 14 16 11C16 8.5 14.5 6 12 4" stroke-linecap="round"/>
        <path class="lp lp3" d="M12 18C12 18 7 13 7 10C7 7.5 9 5 12 3" stroke-linecap="round" opacity=".4"/>
        <path class="lp lp4" d="M12 18C12 18 17 13 17 10C17 7.5 15 5 12 3" stroke-linecap="round" opacity=".4"/>
        <path class="lp lp5" d="M12 18C12 18 10 13 10 10C10 7.5 11 5 12 3" stroke-linecap="round" opacity=".3"/>
        <path class="lp lp6" d="M12 18C12 18 14 13 14 10C14 7.5 13 5 12 3" stroke-linecap="round" opacity=".3"/>
      </svg>
    </div>
    <div class="search-box-wrap">
      <svg class="search-box-icon" width="11" height="11" viewBox="0 0 24 24" fill="none" stroke="rgba(196,155,91,.25)" stroke-width="1.2"><path d="M12 2C12 2 7 9 7 13C7 16.866 9.23858 19 12 19C14.7614 19 17 16.866 17 13C17 9 12 2 12 2Z"/><path d="M12 22C12 22 9.5 18 9.5 16C9.5 14.3431 10.6193 13 12 13C13.3807 13 14.5 14.3431 14.5 16C14.5 18 12 22 12 22Z" opacity=".4"/></svg>
      <input class="search-box" id="search-box" type="text" placeholder="搜索全书…" oninput="doSearch(this.value)">
    </div>
  </div>
</div>
<div class="search-results" id="search-results"></div>

<div id="content" class="container">
  <div class="section-label">前言试读 · 目录</div>
      {chapters_html}
  <div class="reviews">
    <div class="section-label">微信读书 · 热门书评</div>
    {reviews_html}
    {more_btn}
  </div>
</div>
<div class="footer">配图 SenseNova U1-Fast · 金句音频 Fish Speech S2 梦一 · 书评来自微信读书</div>
{search_script}
</body>
</html>'''

def gen_content(fn, title, sec_ids):
    total = len(PAGES) - 1
    idx = next(i for i, (f,_,_) in enumerate(PAGES) if f == fn)
    prev = f'<a class="nb" href="{PAGES[idx-1][0]}.html">← 上一页</a>' if idx > 1 else '<span class="nb nb-d"></span>'
    nextp = f'<a class="nb" href="{PAGES[idx+1][0]}.html">下一页 →</a>' if idx < total else '<span class="nb nb-d"></span>'
    d = {s["id"]: s for s in DATA["sections"]}
    
    # Build TOC for left sidebar
    toc_items = ''.join(f'<a class="toc-item" href="#s-{s["id"]}">{esc(s["part"])} · {esc(s["title"])}</a>' for s in [d[sid] for sid in sec_ids if d.get(sid)])
    
    # Glossary data
    glossary = {
        'Vipassanā': ('内观', '巴利语，意为"洞见"、"如实观察"。指透过观察自身身心实相来净化心灵的方法。', '葛印卡老师教导的内观法，强调通过观察自然的呼吸和身体感受，了知无常、苦、无我的实相。'),
        'Sankhāra': ('习性反应', '巴利语，指心理的习性反应模式。当心接触外境时，生起喜欢或厌恶的反应，形成惯性模式。', '葛印卡老师强调，内观的目的就是打破这种无意识的习性反应模式，获得心灵的自由。'),
        'Anicca': ('无常', '巴利语，一切现象都在不断变化、生灭的本质。', '无常是内观修行的核心洞见之一。通过亲身体验身心现象的无常，自然放下执着。'),
        'Anattā': ('无我', '巴利语，没有一个永恒不变、独立存在的自我实体。', '通过观察身心的无常变化，直接体验到"无我"的实相，从而破除我执。'),
        'Dhamma': ('法', '巴利语，指自然法则、佛陀的教导、真理。', '在葛印卡老师的教导中，Dhamma 是普遍适用的自然法则，无关宗教派别。'),
        'Kamma': ('业', '巴利语，指有意图的行为及其果报。不是宿命论，而是因果法则。', '内观教导我们，当下的觉知可以切断旧的习性反应，不再造作新的业。'),
        'Nibbāna': ('涅槃', '巴利语，贪嗔痴的彻底止息，终极解脱。', '葛印卡老师强调，涅槃不是死后才能达到的境界，而是在此生就可以亲证的。'),
        'Vedanā': ('受/感受', '巴利语，指身体上的感受。是心与物质之间的桥梁。', '感受是内观修行的关键。观察感受而不起反应，就能从痛苦中解脱。'),
        'Anapana': ('观呼吸', '巴利语，观察自然呼吸的修行方法。是内观的基础预备阶段。', '内观课程前三天半练习观呼吸，以培养心的专注力，为观察感受做准备。'),
        'Sīla': ('戒', '巴利语，道德规范、戒律。八正道之一。', '戒是修行的基础，包括不杀生、不偷盗、不邪淫、不妄语、不饮酒。'),
        'Samādhi': ('定', '巴利语，心的专注、集中。八正道之一。', '通过观呼吸培养心的专注力，使心成为观察自身实相的有力工具。'),
        'Paññā': ('慧', '巴利语，智慧、洞见。八正道之一。', '通过内观修习，亲身体验无常、苦、无我的实相，这就是智慧。'),
        'Rūpa': ('色/物质', '巴利语，物质现象、身体。', '色法由四大元素（地、水、火、风）及其衍生物质组成，不断生灭变化。'),
        'Nāma': ('名/心', '巴利语，心理现象、心法。', '心法包括识、想、受、行四种运作过程，与色法共同构成身心现象。'),
    }
    
    # Build glossary HTML for right sidebar
    glossary_html = ''
    for term, (cn, desc, goenka) in glossary.items():
        glossary_html += f'''<div class="gloss-item" id="gloss-{term}">
  <div class="gloss-seal">{cn}</div>
  <div class="gloss-pali">{term}</div>
  <div class="gloss-desc">{desc}</div>
  <div class="gloss-goenka">葛印卡解说：{goenka}</div>
</div>'''
    
    cards = []
    for i, sid in enumerate(sec_ids):
        s = d.get(sid)
        if not s: continue
        
        # Paragraph number with gold styling
        para_num = f'<span class="para-num">¶ {sid}</span>'
        
        # Drop cap for first paragraph
        drop = ' drop-cap' if i == 0 else ''
        
        g = s.get("golden","").strip()
        g_html = ''
        if g:
            safe = sid.replace("-","_")
            ap = f'audio/golden_{safe}.mp3'
            ae = os.path.exists(f"{PROJ}/{ap}")
            if ae:
                g_html = f'''<div class="quote-block">
  <span class="bookmark-btn" id="bm-{safe}" onclick="toggleBM('{safe}')">&#9734;</span>
  <div class="quote-line"></div>
  <div class="quote-text">「{esc(g)}」</div>
  <div class="quote-audio">
    <button class="audio-btn" onclick="document.getElementById('a-{safe}').play()">
      <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="#C49B5B" stroke-width="1.5"><circle cx="12" cy="12" r="10"/><polygon points="10,8 16,12 10,16" fill="#C49B5B" stroke="none"/></svg>
      <span>葛印卡导师开示切片</span>
    </button>
    <audio id="a-{safe}" src="{ap}" preload="none"></audio>
  </div>
</div>'''
        
        im = sec_img(sid)
        im_html = f'<div class="section-img">{im}</div>' if im else ''
        q = ''.join(f'<p>{esc(l)}</p>' for l in (s.get("original") or []))
        
        # Highlight glossary terms in quotes
        for term, (cn, _, _) in glossary.items():
            q = q.replace(f'{term}', f'<span class="gloss-term" onclick="showGloss(\'{term}\')">{term}<span class="gloss-tip">{cn}</span></span>')
        
        cards.append(f'''<div class="reading-section" id="s-{sid}">
  {para_num}
  {im_html}
  <div class="section-head">{esc(s["part"])} · {esc(s["title"])}</div>
  {g_html}
  <div class="quote-text-body{drop}">{q}</div>
  <div class="annot-section">
    <div class="annot-content">{esc(s["annotation"])}</div>
  <div class="note-section">
    <div class="note-toggle" onclick="var n=this.nextElementSibling;n.style.display=n.style.display==='block'?'none':'block';n.focus()">&#9998; 添加笔记</div>
    <textarea class="note-textarea" id="note-{sid}" placeholder="在此写下你的想法…" oninput="localStorage.setItem('vipassana_note_{sid}',this.value)"></textarea>
  </div>
</div>
<div class="lotus-divider">
  <span class="lotus-divider-line"></span>
  <svg viewBox="0 0 24 24" fill="none" stroke="#C49B5B" stroke-width=".8"><path d="M12 2C12 2 8 8 8 12C8 15.3137 9.79086 18 12 18C14.2091 18 16 15.3137 16 12C16 8 12 2 12 2Z"/><path d="M12 22C12 22 10 18 10 16C10 14.3431 10.8954 13 12 13C13.1046 13 14 14.3431 14 16C14 18 12 22 12 22Z" opacity=".5"/></svg>
  <span class="lotus-divider-line"></span>
</div>
<div class="related">
  <div class="related-label">相关章节</div>
  <a class="related-item" href="p1.html">课程邀请</a>
  <a class="related-item" href="p2.html">禅修的真面目</a>
  <a class="related-item" href="p3.html">游泳学的故事</a>
</div>''')
    
    return f'''<!DOCTYPE html>
<html lang="zh-CN">
<head><meta charset="UTF-8"><meta name="viewport" content="width=device-width,initial-scale=1.0"><title>{esc(title)} — {DATA["book"]}</title>
<link rel="icon" type="image/svg+xml" href="img/favicon.svg">
<link rel="manifest" href="manifest.json">
<style>
:root {{ --bg: #131B18; --card: #1A2421; --text: #E6E1DA; --gold: #C49B5B; --terra: #9B4B38; --border: rgba(196,155,91,.12); }}
* {{ margin:0; padding:0; box-sizing:border-box; -webkit-text-size-adjust:100%; }}
body {{ font-family:'Cormorant Garamond','Noto Serif SC','STSong','Georgia',serif; background:var(--bg); color:var(--text); line-height:1.9; font-size:clamp(17px,3.5vw,18px); -webkit-font-smoothing:antialiased; letter-spacing:.03em; }}

/* === Progress Bar === */
.progress {{ position:fixed; top:0; left:0; width:100%; height:2px; z-index:100; background:transparent; }}
.progress-fill {{ height:100%; background:linear-gradient(90deg,var(--gold),var(--terra)); width:0%; transition:width .1s; }}

/* === Header === */
.header {{ position:sticky; top:0; z-index:50; background:rgba(19,27,24,.92); backdrop-filter:blur(12px); padding:10px 16px; display:flex; align-items:center; justify-content:space-between; border-bottom:1px solid var(--border); }}
.header-left {{ display:flex; align-items:center; gap:12px; }}
.header a {{ color:rgba(234,227,210,.5); text-decoration:none; font-size:12px; font-family:system-ui,sans-serif; transition:color .2s; }}
.header a:hover {{ color:var(--gold); }}
.header-title {{ color:rgba(234,227,210,.3); font-size:11px; font-family:system-ui,sans-serif; letter-spacing:1px; }}
.header-mode {{ cursor:pointer; opacity:.4; transition:opacity .3s; }}
.header-mode:hover {{ opacity:.8; }}

/* === Layout === */
.reading-layout {{ max-width:1280px; margin:0 auto; display:grid; grid-template-columns:220px 1fr 260px; gap:0; min-height:100vh; }}
@media (max-width:960px) {{ .reading-layout {{ grid-template-columns:1fr; }} .sidebar-l,.sidebar-r {{ display:none; }} }}

/* === Left Sidebar (TOC) === */
.sidebar-l {{ position:sticky; top:53px; height:calc(100vh - 53px); overflow-y:auto; padding:24px 16px; border-right:1px solid var(--border); }}
.sidebar-l-label {{ font-size:9px; color:rgba(196,155,91,.4); letter-spacing:3px; margin-bottom:16px; font-family:system-ui,sans-serif; text-transform:uppercase; }}
.toc-item {{ display:block; padding:6px 10px; font-size:12px; color:rgba(234,227,210,.4); text-decoration:none; border-radius:4px; transition:all .2s; margin-bottom:2px; line-height:1.4; }}
.toc-item:hover {{ color:var(--gold); background:rgba(196,155,91,.06); }}

/* === Right Sidebar (Glossary) === */
.sidebar-r {{ position:sticky; top:53px; height:calc(100vh - 53px); overflow-y:auto; padding:24px 16px; border-left:1px solid var(--border); }}
.sidebar-r-label {{ font-size:9px; color:rgba(196,155,91,.4); letter-spacing:3px; margin-bottom:16px; font-family:system-ui,sans-serif; text-transform:uppercase; }}
.gloss-item {{ background:rgba(255,255,255,.02); border-radius:6px; padding:12px; margin-bottom:8px; border:1px solid var(--border); }}
.gloss-item.highlight {{ background:rgba(196,155,91,.06); border-color:var(--gold); }}
.gloss-seal {{ display:inline-block; background:var(--terra); color:#fff; font-size:9px; padding:2px 8px; border-radius:3px; margin-bottom:4px; font-family:system-ui,sans-serif; }}
.gloss-pali {{ font-size:13px; color:var(--gold); margin-bottom:4px; font-style:italic; }}
.gloss-desc {{ font-size:11px; color:rgba(234,227,210,.6); line-height:1.5; margin-bottom:4px; }}
.gloss-goenka {{ font-size:10px; color:rgba(196,155,91,.5); line-height:1.4; padding-top:4px; border-top:1px solid var(--border); }}

/* === Main Content === */
.main {{ padding:32px 24px 60px; max-width:700px; margin:0 auto; width:100%; }}
@media (max-width:960px) {{ .main {{ padding:20px 14px 80px; }} }}

/* Lotus decorative element */
.lotus-divider {{ display:flex; align-items:center; justify-content:center; gap:12px; margin:24px 0; opacity:.15; }}
.lotus-divider svg {{ width:20px; height:20px; }}
.lotus-divider-line {{ flex:1; height:1px; background:linear-gradient(90deg,transparent,var(--gold),transparent); }}

/* Reading section */
.reading-section {{ margin-bottom:40px; scroll-margin-top:60px; transition:background .3s; padding:12px; border-radius:6px; margin-left:-12px; margin-right:-12px; }}
.reading-section.current {{ background:rgba(196,155,91,.04); border:1px solid rgba(196,155,91,.08); }}
.para-num {{ font-size:11px; color:var(--gold); font-family:system-ui,sans-serif; margin-bottom:4px; display:block; opacity:.6; }}
.section-head {{ font-size:clamp(16px,2.8vw,20px); font-weight:500; color:var(--text); margin-bottom:14px; letter-spacing:.05em; }}
.section-img {{ margin-bottom:14px; }}
.section-img img {{ width:100%; border-radius:6px; display:block; border:1px solid var(--border); cursor:pointer; transition:opacity .3s; }}
.section-img img:hover {{ opacity:.85; }}

/* Drop Cap */
.drop-cap p:first-child:first-letter {{ font-size:3.2em; float:left; line-height:.8; margin-right:8px; color:var(--gold); font-family:'Cormorant Garamond','Georgia',serif; font-weight:400; }}

.quote-text-body {{ font-size:clamp(14px,2.6vw,16px); color:rgba(234,227,210,.85); line-height:1.9; }}
.quote-text-body p {{ margin-bottom:10px; text-indent:2em; }}
.quote-text-body p:first-child {{ text-indent:0; }}

/* Glossary Terms */
.gloss-term {{ border-bottom:1px dashed var(--gold); cursor:help; position:relative; color:rgba(196,155,91,.8); }}
.gloss-tip {{ display:none; position:absolute; bottom:100%; left:50%; transform:translateX(-50%); background:var(--card); border:1px solid var(--gold); border-radius:4px; padding:4px 8px; font-size:10px; color:var(--gold); white-space:nowrap; z-index:10; font-family:system-ui,sans-serif; }}
.gloss-term:hover .gloss-tip {{ display:block; }}

/* Quote Block */
.quote-block {{ background:#0D1412; border-left:2px solid var(--gold); padding:16px 18px; margin:16px 0; border-radius:0 6px 6px 0; position:relative; }}
.quote-line {{ width:30px; height:1px; background:linear-gradient(90deg,var(--gold),transparent); margin-bottom:10px; }}
.quote-text {{ font-size:clamp(14px,2.6vw,16px); color:var(--text); font-style:italic; line-height:1.7; margin-bottom:10px; }}
.quote-audio {{ display:flex; align-items:center; gap:8px; }}
.audio-btn {{ display:flex; align-items:center; gap:6px; background:rgba(196,155,91,.08); border:1px solid rgba(196,155,91,.2); border-radius:20px; padding:6px 14px; color:var(--gold); font-size:11px; font-family:system-ui,sans-serif; cursor:pointer; transition:all .3s; }}
.audio-btn:hover {{ background:rgba(196,155,91,.15); }}
.bookmark-btn {{ position:absolute; top:12px; right:12px; cursor:pointer; font-size:16px; opacity:.3; transition:all .3s; }}
.bookmark-btn:hover {{ opacity:1; }}
.bookmark-btn.active {{ opacity:1; color:var(--gold); text-shadow:0 0 8px rgba(196,155,91,.4); }}
.quote-line {{ width:30px; height:1px; background:linear-gradient(90deg,var(--gold),transparent); margin-bottom:10px; }}
.quote-text {{ font-size:clamp(14px,2.6vw,16px); color:var(--text); font-style:italic; line-height:1.7; margin-bottom:10px; }}
.quote-audio {{ display:flex; align-items:center; gap:8px; }}
.audio-btn {{ display:flex; align-items:center; gap:6px; background:rgba(196,155,91,.08); border:1px solid rgba(196,155,91,.2); border-radius:20px; padding:6px 14px; color:var(--gold); font-size:11px; font-family:system-ui,sans-serif; cursor:pointer; transition:all .3s; }}
.audio-btn:hover {{ background:rgba(196,155,91,.15); }}

/* Annotation */
.annot-section {{ margin-top:12px; }}
.annot-icon {{ display:flex; align-items:center; gap:6px; color:var(--gold); font-size:11px; font-family:system-ui,sans-serif; cursor:pointer; opacity:.6; transition:opacity .3s; }}
.annot-icon:hover {{ opacity:1; }}
.annot-content {{ margin-top:8px; padding:12px 14px; background:rgba(255,255,255,.02); border-radius:6px; border:1px solid var(--border); font-size:clamp(12px,2.4vw,14px); color:rgba(234,227,210,.6); line-height:1.7; }}

/* Skeleton loading */
.skeleton {{ background:linear-gradient(90deg,rgba(255,255,255,.03) 25%,rgba(196,155,91,.06) 50%,rgba(255,255,255,.03) 75%); background-size:200% 100%; animation:shimmer 1.5s infinite; border-radius:4px; }}
@keyframes shimmer {{ 0%{{background-position:200% 0}} 100%{{background-position:-200% 0}} }}

/* Notes */
.note-section {{ margin-top:8px; }}
.note-toggle {{ font-size:10px; color:rgba(196,155,91,.4); cursor:pointer; font-family:system-ui,sans-serif; transition:color .3s; }}
.note-toggle:hover {{ color:var(--gold); }}
.note-textarea {{ display:none; width:100%; margin-top:6px; padding:8px; background:rgba(255,255,255,.03); border:1px solid var(--border); border-radius:4px; color:var(--text); font-size:12px; font-family:system-ui,sans-serif; resize:vertical; min-height:40px; outline:none; }}
.note-textarea:focus {{ border-color:var(--gold); }}

/* Related sections */
.related {{ margin-top:24px; padding:12px 14px; background:rgba(255,255,255,.02); border-radius:6px; }}
.related-label {{ font-size:9px; color:rgba(196,155,91,.4); letter-spacing:2px; margin-bottom:8px; font-family:system-ui,sans-serif; }}
.related-item {{ display:inline-block; font-size:11px; color:rgba(196,155,91,.6); text-decoration:none; margin-right:8px; margin-bottom:4px; padding:3px 8px; border:1px solid rgba(196,155,91,.1); border-radius:4px; transition:all .2s; }}
.related-item:hover {{ border-color:var(--gold); color:var(--gold); }}
.nav {{ display:flex; gap:8px; margin-top:32px; }}
.nb {{ display:flex; align-items:center; justify-content:center; flex:1; padding:14px 18px; background:rgba(255,255,255,.03); border-radius:8px; text-decoration:none; color:rgba(234,227,210,.6); font-size:clamp(13px,2.4vw,15px); border:1px solid var(--border); transition:all .3s; min-height:48px; font-family:system-ui,sans-serif; }}
.nb:hover {{ border-color:var(--gold); color:var(--gold); background:rgba(196,155,91,.06); }}
.nb-d {{ visibility:hidden; }}

/* Mobile Bottom Bar */
.mobile-bar {{ display:none; position:fixed; bottom:0; left:0; right:0; z-index:50; background:rgba(19,27,24,.9); backdrop-filter:blur(12px); padding:8px 16px; border-top:1px solid var(--border); justify-content:space-around; }}
@media (max-width:960px) {{ .mobile-bar {{ display:flex; }} }}
.mb-item {{ display:flex; flex-direction:column; align-items:center; gap:2px; color:rgba(234,227,210,.4); font-size:9px; font-family:system-ui,sans-serif; cursor:pointer; transition:color .3s; }}
.mb-item:hover {{ color:var(--gold); }}
.mb-item svg {{ opacity:.5; }}

.footer {{ text-align:center; padding:24px 16px 40px; color:rgba(234,227,210,.15); font-size:clamp(10px,1.6vw,11px); line-height:1.6; }}
.footer a {{ color:rgba(196,155,91,.3); text-decoration:none; }}
.key-hint {{ position:fixed; bottom:80px; left:50%; transform:translateX(-50%); z-index:30; background:rgba(19,27,24,.8); backdrop-filter:blur(8px); border:1px solid rgba(196,155,91,.1); border-radius:20px; padding:6px 16px; font-size:10px; color:rgba(234,227,210,.3); font-family:system-ui,sans-serif; opacity:0; transition:opacity .5s; pointer-events:none; }}
.key-hint.show {{ opacity:1; }}

/* Back to top */
.back-top {{ position:fixed; bottom:80px; right:16px; z-index:40; width:40px; height:40px; border-radius:50%; background:rgba(196,155,91,.12); border:1px solid rgba(196,155,91,.2); color:#C49B5B; display:flex; align-items:center; justify-content:center; cursor:pointer; opacity:0; transition:all .3s; font-size:18px; }}
.back-top.show {{ opacity:1; }}
.back-top:hover {{ background:rgba(196,155,91,.2); }}

/* Lightbox */
.lightbox {{ display:none; position:fixed; inset:0; z-index:200; background:rgba(0,0,0,.92); cursor:zoom-out; }}
.lightbox.show {{ display:flex; align-items:center; justify-content:center; }}
.lightbox img {{ max-width:90vw; max-height:90vh; border-radius:6px; }}
.lightbox-close {{ position:absolute; top:16px; right:20px; color:rgba(255,255,255,.5); font-size:28px; cursor:pointer; }}

/* Reading mode */
.reading-mode .sidebar-l, .reading-mode .sidebar-r {{ display:none; }}
.reading-mode .main {{ max-width:780px; margin:0 auto; }}
.reading-mode .header {{ opacity:.3; }}
.reading-mode .header:hover {{ opacity:1; }}

/* Page transition */
.page-fade {{ animation:pageIn .4s ease-out; }}
@keyframes pageIn {{ 0%{{opacity:0;transform:translateY(8px)}} 100%{{opacity:1;transform:translateY(0)}} }}

/* Script for progress & annotations */
</style>
</head>
<body>
<div class="progress"><div class="progress-fill" id="progress-fill"></div></div>

<div class="header">
  <div class="header-left">
    <a href="index.html">← 目录</a>
    <span class="header-title">{esc(title)}</span>
  </div>
  <svg class="header-mode" onclick="document.body.classList.toggle('reading-mode')" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="rgba(234,227,210,.5)" stroke-width="1.5"><path d="M1 12s4-8 11-8 11 8 11 8-4 8-11 8-11-8-11-8z"/><circle cx="12" cy="12" r="3"/></svg>
</div>

<div class="reading-layout">
  <div class="sidebar-l">
    <div class="sidebar-l-label">本页目录</div>
    {toc_items}
  </div>

  <div class="main">
    {''.join(cards)}
    <div class="nav">{prev}{nextp}</div>
  </div>

  <div class="sidebar-r">
    <div class="sidebar-r-label">名词释义</div>
    {glossary_html}
    <div style="padding:12px;font-size:10px;color:rgba(234,227,210,.2);line-height:1.5;font-family:system-ui,sans-serif;">点击正文中带下划线的术语，查看详细释义</div>
  </div>
</div>

<div class="mobile-bar">
  <div class="mb-item" onclick="document.querySelector('.sidebar-l').classList.toggle('show')">
    <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5"><line x1="3" y1="6" x2="21" y2="6"/><line x1="3" y1="12" x2="21" y2="12"/><line x1="3" y1="18" x2="21" y2="18"/></svg>
    <span>目录</span>
  </div>
  <div class="mb-item" onclick="document.querySelector('.sidebar-r').classList.toggle('show')">
    <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5"><circle cx="12" cy="12" r="10"/><path d="M12 16v-4"/><path d="M12 8h.01"/></svg>
    <span>注释</span>
  </div>
  <div class="mb-item">
    <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5"><circle cx="12" cy="12" r="10"/><polygon points="10,8 16,12 10,16" fill="currentColor" stroke="none"/></svg>
    <span>语音</span>
  </div>
  <div class="mb-item" onclick="cycleFontSize()">
    <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5"><path d="M11 4H4a2 2 0 00-2 2v14a2 2 0 002 2h14a2 2 0 002-2v-7"/><path d="M18.5 2.5a2.121 2.121 0 013 3L12 15l-4 1 1-4 9.5-9.5z"/></svg>
    <span>字号</span>
  </div>
</div>

<div class="lightbox" id="lightbox" onclick="this.classList.remove('show')">
  <span class="lightbox-close">&times;</span>
  <img id="lightbox-img" src="">
</div>

<div class="key-hint" id="key-hint">&#x2190; &#x2192; 键盘翻页</div>
<div class="footer"><a href="index.html">返回目录</a></div>
<div class="back-top" id="back-top" onclick="window.scrollTo({{top:0,behavior:'smooth'}})">&#8593;</div>

<script>
var _S=function(){{
var h=document.documentElement.scrollHeight-window.innerHeight;
document.getElementById('progress-fill').style.width=(window.scrollY/h)*100+'%';
document.getElementById('back-top').classList.toggle('show',window.scrollY>300);
var s=document.querySelectorAll('.reading-section'),t=document.querySelectorAll('.toc-item'),c='';
s.forEach(function(x){{x.classList.toggle('current',x.getBoundingClientRect().top<200&&x.getBoundingClientRect().bottom>0);if(x.getBoundingClientRect().top<200)c=x.id}});
t.forEach(function(x){{x.style.color=x.getAttribute('href')==='#'+c?'#C49B5B':'rgba(234,227,210,.4)'}});
// Save scroll position
localStorage.setItem('vipassana_sp_'+window.location.href.split('/').pop(),window.scrollY);
}};
window.addEventListener('scroll',_S);_S();
// Restore scroll position
(function(){{var k='vipassana_sp_'+window.location.href.split('/').pop();var p=localStorage.getItem(k);if(p)setTimeout(function(){{window.scrollTo(0,parseInt(p))}},100);}})();
document.body.classList.add('page-fade');
// Keyboard hint
setTimeout(function(){{document.getElementById('key-hint').classList.add('show');setTimeout(function(){{document.getElementById('key-hint').classList.remove('show')}},4000);}},1000);
document.addEventListener('keydown',function(e){{
var l=document.querySelectorAll('.nb');
if(e.key==='ArrowRight'&&l[1]&&l[1].href)window.location.href=l[1].href;
if(e.key==='ArrowLeft'&&l[0]&&l[0].href&&!l[0].classList.contains('nb-d'))window.location.href=l[0].href;
}});
var _z=['14px','16px','18px','20px'],_i=1;
function cycleFontSize(){{_i=(_i+1)%_z.length;document.querySelector('.main').style.fontSize=_z[_i];localStorage.setItem('vipassana_fs',_z[_i]);}}
var _s=localStorage.getItem('vipassana_fs');if(_s){{_i=_z.indexOf(_s);if(_i<0)_i=1;document.querySelector('.main').style.fontSize=_s;}}
var _m=document.querySelector('.header-mode');_m&&_m.addEventListener('click',function(){{document.body.classList.toggle('reading-mode');localStorage.setItem('vipassana_rm',document.body.classList.contains('reading-mode'));}});
if(localStorage.getItem('vipassana_rm')==='true')document.body.classList.add('reading-mode');
localStorage.setItem('vipassana_lp',window.location.href.split('/').pop());
function showGloss(t){{var e=document.getElementById('gloss-'+t);if(e){{e.classList.add('highlight');e.scrollIntoView({{behavior:'smooth',block:'center'}});setTimeout(function(){{e.classList.remove('highlight')}},3000);}}}}
function openLightbox(s){{document.getElementById('lightbox-img').src=s;document.getElementById('lightbox').classList.add('show');}}
// Bookmark toggle
function toggleBM(id){{var e=document.getElementById('bm-'+id);e.classList.toggle('active');var b=JSON.parse(localStorage.getItem('vipassana_bm')||'[]');var i=b.indexOf(id);if(i>=0)b.splice(i,1);else b.push(id);localStorage.setItem('vipassana_bm',JSON.stringify(b));e.innerHTML=e.classList.contains('active')?'&#9733;':'&#9734;';}}
// Restore bookmarks
(function(){{var b=JSON.parse(localStorage.getItem('vipassana_bm')||'[]');b.forEach(function(id){{var e=document.getElementById('bm-'+id);if(e){{e.classList.add('active');e.innerHTML='&#9733;';}}}});}})();
// Restore notes
(function(){{var n=document.querySelectorAll('[id^=note-]');n.forEach(function(e){{var v=localStorage.getItem('vipassana_note_'+e.id.replace('note-',''));if(v)e.value=v;}});}})();
// Service Worker
if('serviceWorker' in navigator)navigator.serviceWorker.register('/vipassana/sw.js');
// Prefetch next page
var nl=document.querySelectorAll('.nb');if(nl[1]&&nl[1].href){{var l=document.createElement('link');l.rel='prefetch';l.href=nl[1].href;document.head.appendChild(l);}}
</script>
</body>
</html>'''

# Parse original text
with open(f"{PROJ}/front-matter.md") as f:
    raw = f.read()
sections_raw = {}
cid, clines = None, []
for line in raw.split("\n"):
    m = re.match(r'### ([\d-]+) .* — (.+)', line)
    if m:
        if cid: sections_raw[cid] = clines
        cid, clines = m.group(1), []
    elif cid and line.strip().startswith("> "):
        clines.append(line.strip()[2:])
    elif cid and line.strip() == ">":
        clines.append("")
if cid: sections_raw[cid] = clines
for s in DATA["sections"]:
    if s["id"] in sections_raw:
        s["original"] = [l for l in sections_raw[s["id"]] if l.strip()]
json.dump(DATA, open(f"{PROJ}/annotated-data.json","w"), ensure_ascii=False, indent=2)

for fn, title, sec_ids in PAGES:
    if fn == "index":
        with open(f"{PROJ}/index.html","w") as f: f.write(gen_index())
    else:
        with open(f"{PROJ}/{fn}.html","w") as f: f.write(gen_content(fn, title, sec_ids))
    print(f"✓ {fn}.html")
print("Done.")