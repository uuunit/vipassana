#!/usr/bin/env python3
"""Generate enhanced chapter pages with golden sentences, audio, annotations, glossary sidebar"""
import json, os, html as htmlmod

PROJ = "/Users/camac/www/vipassana"

CHAPTER_NAMES = {2:'起点',3:'苦的直接起因',4:'问题的根源',5:'戒的训练',6:'定的训练',7:'慧的训练',8:'觉知与平等心',9:'目标',10:'生活的艺术'}

# Load chapter data
ch_data = {}
for ch in range(2, 11):
    f = f'{PROJ}/ch{ch}_annotated.json'
    if os.path.exists(f):
        with open(f) as fh:
            ch_data[ch] = json.load(fh)

# Load raw text
raw = {}
for ch in range(2, 11):
    f = f'{PROJ}/ch{ch}.json'
    if os.path.exists(f):
        with open(f) as fh:
            for s in json.load(fh):
                raw[s['id']] = s['text']

def esc(s):
    return htmlmod.escape(s or "")

# Glossary data
GLOSSARY = {
    'Vipassanā': ('内观', '如实观察身心实相的方法', '葛印卡老师教导的内观法，强调通过观察自然的呼吸和身体感受，了知无常、苦、无我的实相。'),
    'Sankhāra': ('习性反应', '心的习性反应模式', '内观的目的就是打破这种无意识的习性反应模式，获得心灵的自由。'),
    'Anicca': ('无常', '一切现象不断生灭变化', '通过亲身体验身心现象的无常，自然放下执着。'),
    'Anattā': ('无我', '没有永恒不变的自我', '通过观察身心的无常变化，直接体验到"无我"的实相，从而破除我执。'),
    'Dhamma': ('法', '自然法则、佛陀的教导', 'Dhamma 是普遍适用的自然法则，无关宗教派别。'),
    'Kamma': ('业', '有意图的行为及其果报', '当下的觉知可以切断旧的习性反应，不再造作新的业。'),
    'Nibbāna': ('涅槃', '贪嗔痴的彻底止息', '涅槃不是死后才能达到的境界，而是在此生就可以亲证的。'),
    'Vedanā': ('受/感受', '身体上的感受', '感受是内观修行的关键。观察感受而不起反应，就能从痛苦中解脱。'),
    'Anapana': ('观呼吸', '观察自然呼吸的方法', '内观课程前三天半练习观呼吸，以培养心的专注力。'),
    'Sīla': ('戒', '道德规范', '戒是修行的基础，包括不杀生、不偷盗、不邪淫、不妄语、不饮酒。'),
    'Samādhi': ('定', '心的专注集中', '通过观呼吸培养心的专注力，使心成为观察自身实相的有力工具。'),
    'Paññā': ('慧', '智慧、洞见', '通过内观修习，亲身体验无常、苦、无我的实相，这就是智慧。'),
    'Rūpa': ('色/物质', '物质现象', '色法由四大元素及其衍生物质组成，不断生灭变化。'),
    'Nāma': ('名/心', '心理现象', '心法包括识、想、受、行四种运作过程。'),
}

# Image mapping
img_map = {
    2: ['ch2-start.jpg','ch2-breath.jpg','ch2.jpg','ch2-inner.jpg','ch2-body.jpg','ch2-elements.jpg','ch2-mind.jpg','ch2-awareness.jpg','ch2-aggregates.jpg','ch2-presence.jpg','ch2-change.jpg','ch2-observation.jpg','ch2-five.jpg','ch2-exploration.jpg','ch2-now.jpg','ch2-flow.jpg','ch2-contemplation.jpg','ch2-unity.jpg','ch2-insight.jpg','ch2-stillness.jpg','ch2-practice.jpg','ch2-awakening.jpg','ch2-clarity.jpg'],
    3: ['ch3-karma.jpg','ch3-cycle.jpg','ch3.jpg','ch3-desire.jpg','ch3-actions.jpg','ch3-seed.jpg','ch3-freedom.jpg','ch3-samsara.jpg','ch3-craving.jpg','ch3-aversion.jpg','ch3-reaction.jpg','ch3-mind-body.jpg','ch3-karma2.jpg','ch3-suffering.jpg','ch3-attachment.jpg','ch3-desire2.jpg','ch3-ignorance.jpg','ch3-cause.jpg','ch3-cycle2.jpg','ch3-escape.jpg','ch3-understanding.jpg','ch3-healing.jpg','ch3-truth.jpg','ch3-path2.jpg','ch3-light.jpg'],
    4: ['ch4-mirror.jpg','ch4-roots.jpg','ch4-mind.jpg','ch4.jpg','ch4-root.jpg','ch4-attachment.jpg','ch4-ego.jpg','ch4-dependent.jpg','ch4-three.jpg','ch4-flow.jpg','ch4-liberation.jpg','ch4-ignorance.jpg','ch4-clinging.jpg','ch4-self.jpg','ch4-release.jpg','ch4-root-cause.jpg','ch4-arising.jpg','ch4-reality.jpg','ch4-illusion.jpg','ch4-freedom.jpg','ch4-insight.jpg','ch4-awakening.jpg','ch4-nature.jpg','ch4-dissolution.jpg','ch4-transcend.jpg','ch4-wisdom.jpg','ch4-observation.jpg','ch4-peace.jpg','ch4-dukkha.jpg','ch4-origin.jpg','ch4-tanha.jpg','ch4-upadana.jpg','ch4-bhava.jpg','ch4-jati.jpg','ch4-jara.jpg','ch4-marana.jpg','ch4-soka.jpg','ch4-parideva.jpg','ch4-dukkha2.jpg','ch4-samudaya.jpg','ch4-nirodha.jpg','ch4-magga.jpg','ch4-ariya.jpg','ch4-sacca.jpg','ch4-paticca.jpg','ch4-samsara2.jpg','ch4-vimutti.jpg','ch4-bodhi.jpg'],
    5: ['ch5-discipline.jpg','ch5-precepts.jpg','ch5.jpg','ch5-sila.jpg','ch5-speech.jpg','ch5-action.jpg','ch5-livelihood.jpg','ch5-mindful.jpg','ch5-speech2.jpg','ch5-action2.jpg','ch5-livelihood2.jpg','ch5-morality.jpg','ch5-purity.jpg','ch5-ethics.jpg','ch5-conduct.jpg','ch5-virtue.jpg','ch5-habits.jpg','ch5-harmony.jpg','ch5-respect.jpg','ch5-honesty.jpg','ch5-foundation.jpg','ch5-sila2.jpg','ch5-panca.jpg','ch5-ahimsa.jpg','ch5-sacca2.jpg','ch5-adinna.jpg','ch5-kamesu.jpg','ch5-musavada.jpg','ch5-sura.jpg','ch5-dana.jpg','ch5-karuna.jpg','ch5-mudita.jpg','ch5-upekkha.jpg','ch5-metta.jpg','ch5-virya.jpg','ch5-sati.jpg','ch5-samadhi2.jpg','ch5-panna.jpg'],
    6: ['ch6-concentration.jpg','ch6-calm.jpg','ch6.jpg','ch6-effort.jpg','ch6-mindfulness.jpg','ch6-stillness.jpg','ch6-breath.jpg','ch6-focus.jpg','ch6-calm2.jpg','ch6-breath2.jpg','ch6-mindfulness2.jpg','ch6-balance.jpg','ch6-meditation.jpg','ch6-presence.jpg','ch6-attention.jpg','ch6-energy.jpg','ch6-harmony.jpg','ch6-depth.jpg','ch6-clarity.jpg','ch6-stability.jpg','ch6-quiet.jpg','ch6-absorption.jpg','ch6-mastery.jpg','ch6-union.jpg','ch6-calm3.jpg','ch6-light.jpg','ch6-space.jpg','ch6-serenity.jpg'],
    7: ['ch7-wisdom.jpg','ch7-insight.jpg','ch7-anicca.jpg','ch7.jpg','ch7-thought.jpg','ch7-view.jpg','ch7-practice.jpg','ch7-anatta.jpg','ch7-equanimity.jpg','ch7-liberation.jpg','ch7-seeing.jpg','ch7-wisdom2.jpg','ch7-truth2.jpg','ch7-non-self.jpg','ch7-insight2.jpg','ch7-realization.jpg','ch7-wisdom3.jpg','ch7-nature.jpg','ch7-truth3.jpg','ch7-penetration.jpg','ch7-knowing.jpg','ch7-liberation2.jpg','ch7-light2.jpg','ch7-purity.jpg','ch7-freedom2.jpg','ch7-perception.jpg','ch7-understanding.jpg','ch7-reflection.jpg','ch7-mirror.jpg','ch7-clarity.jpg','ch7-peace.jpg','ch7-gnosis.jpg','ch7-awakening2.jpg','ch7-view2.jpg'],
    8: ['ch8-equanimity.jpg','ch8-awareness.jpg','ch8.jpg','ch8-two.jpg','ch8-rooting.jpg','ch8-eradicate.jpg','ch8-observe.jpg','ch8-accumulation.jpg','ch8-equanimity2.jpg','ch8-rooting2.jpg','ch8-freedom.jpg','ch8-watching.jpg','ch8-dissolution.jpg','ch8-observation3.jpg','ch8-calm.jpg','ch8-balance.jpg','ch8-clarity2.jpg','ch8-insight.jpg','ch8-scanning.jpg','ch8-detachment.jpg','ch8-release.jpg','ch8-peace.jpg','ch8-light.jpg','ch8-depth.jpg','ch8-continuous2.jpg','ch8-expansion.jpg','ch8-clarity3.jpg','ch8-stillness2.jpg','ch8-presence3.jpg','ch8-openness.jpg'],
    9: ['ch9-summit.jpg','ch9-nibbana.jpg','ch9.jpg','ch9-ultimate.jpg','ch9-happiness.jpg','ch9-goal.jpg','ch9-nibbana2.jpg','ch9-freedom2.jpg','ch9-joy.jpg','ch9-realization.jpg','ch9-ultimate2.jpg','ch9-peace3.jpg','ch9-bliss2.jpg','ch9-truth.jpg','ch9-light2.jpg','ch9-space.jpg','ch9-silence.jpg','ch9-unity.jpg','ch9-presence.jpg','ch9-eternity.jpg','ch9-radiance.jpg','ch9-serenity.jpg','ch9-transcendence.jpg','ch9-fulfillment2.jpg','ch9-liberation4.jpg','ch9-awareness.jpg','ch9-simplicity.jpg'],
    10: ['ch10-mindful.jpg','ch10-compassion.jpg','ch10.jpg','ch10-art.jpg','ch10-dhamma.jpg','ch10-sharing.jpg','ch10-cycle.jpg','ch10-peace.jpg','ch10-daily.jpg','ch10-compassion2.jpg','ch10-sharing2.jpg','ch10-harmony.jpg','ch10-art2.jpg','ch10-living.jpg','ch10-presence.jpg','ch10-action.jpg','ch10-relationship.jpg','ch10-work.jpg','ch10-rest.jpg','ch10-speech.jpg','ch10-thought.jpg','ch10-eating.jpg','ch10-walking.jpg','ch10-breathing.jpg','ch10-gratitude2.jpg','ch10-kindness.jpg','ch10-patience.jpg','ch10-acceptance.jpg','ch10-joy3.jpg','ch10-learning.jpg','ch10-mindful3.jpg','ch10-calm.jpg','ch10-gentle.jpg','ch10-open.jpg','ch10-now.jpg','ch10-simple.jpg','ch10-awake.jpg','ch10-free.jpg','ch10-love.jpg','ch10-peace4.jpg','ch10-light.jpg','ch10-daily2.jpg','ch10-moment2.jpg','ch10-grace.jpg','ch10-joy4.jpg','ch10-still.jpg','ch10-soul.jpg','ch10-dance.jpg','ch10-smile.jpg','ch10-care.jpg','ch10-nature2.jpg','ch10-insight.jpg','ch10-clear.jpg'],
}

# Build pages
PAGES = []
for ch in range(2, 11):
    sections = ch_data.get(ch, [])
    name = CHAPTER_NAMES[ch]
    mid = len(sections) // 2
    if mid == 0: mid = 1
    p1 = [(s, raw.get(s['id'], [])) for s in sections[:mid]]
    p2 = [(s, raw.get(s['id'], [])) for s in sections[mid:]]
    PAGES.append((f'ch{ch}-1', f'第{ch}章 {name}（上）', p1, ch))
    PAGES.append((f'ch{ch}-2', f'第{ch}章 {name}（下）', p2, ch))

# CSS template
CSS = '''
* { margin:0; padding:0; box-sizing:border-box; -webkit-text-size-adjust:100%; }
body { font-family:'Cormorant Garamond','Noto Serif SC','STSong','Georgia',serif; background:#131B18; color:#E6E1DA; line-height:1.9; font-size:clamp(17px,3.5vw,18px); -webkit-font-smoothing:antialiased; letter-spacing:.03em; }
.progress { position:fixed; top:0; left:0; width:100%; height:2px; z-index:100; }
.progress-fill { height:100%; background:linear-gradient(90deg,#C49B5B,#9B4B38); width:0%; transition:width .1s; }
.header { position:sticky; top:0; z-index:50; background:rgba(19,27,24,.92); backdrop-filter:blur(12px); padding:10px 16px; display:flex; align-items:center; justify-content:space-between; border-bottom:1px solid rgba(196,155,91,.12); }
.header a { color:rgba(234,227,210,.5); text-decoration:none; font-size:12px; font-family:system-ui,sans-serif; }
.header a:hover { color:#C49B5B; }
.header-title { color:rgba(234,227,210,.3); font-size:11px; font-family:system-ui,sans-serif; }
.reading-layout { max-width:1280px; margin:0 auto; display:grid; grid-template-columns:220px 1fr 260px; gap:0; min-height:100vh; }
@media (max-width:960px) { .reading-layout { grid-template-columns:1fr; } .sidebar-l,.sidebar-r { display:none; } }
.sidebar-l { position:sticky; top:53px; height:calc(100vh - 53px); overflow-y:auto; padding:24px 16px; border-right:1px solid rgba(196,155,91,.12); }
.sidebar-l.show { display:block; position:fixed; top:53px; left:0; right:0; bottom:0; z-index:100; background:rgba(19,27,24,.97); backdrop-filter:blur(12px); }
.sidebar-l.show .sidebar-close { display:block; }
.sidebar-l-label { font-size:9px; color:rgba(196,155,91,.4); letter-spacing:3px; margin-bottom:16px; font-family:system-ui,sans-serif; }
.toc-item { display:block; padding:6px 10px; font-size:12px; color:rgba(234,227,210,.4); text-decoration:none; border-radius:4px; transition:all .2s; margin-bottom:2px; }
.toc-item:hover { color:#C49B5B; background:rgba(196,155,91,.06); }
.sidebar-r { position:sticky; top:53px; height:calc(100vh - 53px); overflow-y:auto; padding:24px 16px; border-left:1px solid rgba(196,155,91,.12); }
.sidebar-r.show { display:block; position:fixed; top:53px; left:0; right:0; bottom:0; z-index:100; background:rgba(19,27,24,.97); backdrop-filter:blur(12px); }
.sidebar-r.show .sidebar-close { display:block; }
.sidebar-close { display:none; position:fixed; bottom:80px; left:50%; transform:translateX(-50%); z-index:101; background:rgba(196,155,91,.15); border:1px solid rgba(196,155,91,.3); border-radius:20px; padding:8px 24px; color:#C49B5B; font-size:12px; font-family:system-ui,sans-serif; cursor:pointer; }
.sidebar-r-label { font-size:9px; color:rgba(196,155,91,.4); letter-spacing:3px; margin-bottom:16px; font-family:system-ui,sans-serif; }
.gloss-item { background:rgba(255,255,255,.02); border-radius:6px; padding:12px; margin-bottom:8px; border:1px solid rgba(196,155,91,.12); }
.gloss-item.highlight { background:rgba(196,155,91,.06); border-color:#C49B5B; }
.gloss-seal { display:inline-block; background:#9B4B38; color:#fff; font-size:9px; padding:2px 8px; border-radius:3px; margin-bottom:4px; font-family:system-ui,sans-serif; }
.gloss-pali { font-size:13px; color:#C49B5B; margin-bottom:4px; font-style:italic; }
.gloss-desc { font-size:11px; color:rgba(234,227,210,.6); line-height:1.5; margin-bottom:4px; }
.gloss-goenka { font-size:10px; color:rgba(196,155,91,.5); line-height:1.4; padding-top:4px; border-top:1px solid rgba(196,155,91,.12); }
.main { padding:32px 24px 60px; max-width:700px; margin:0 auto; width:100%; }
@media (max-width:960px) { .main { padding:20px 14px 80px; } }
.reading-section { margin-bottom:40px; scroll-margin-top:60px; transition:background .3s; padding:12px; border-radius:6px; margin-left:-12px; margin-right:-12px; }
.reading-section.current { background:rgba(196,155,91,.04); border:1px solid rgba(196,155,91,.08); }
.para-num { font-size:11px; color:#C49B5B; font-family:system-ui,sans-serif; margin-bottom:4px; display:block; opacity:.6; }
.section-img { margin-bottom:14px; }
.section-img img { width:100%; border-radius:6px; display:block; border:1px solid rgba(196,155,91,.12); cursor:pointer; transition:opacity .3s; }
.section-img img:hover { opacity:.85; }
.drop-cap p:first-child:first-letter { font-size:3.2em; float:left; line-height:.8; margin-right:8px; color:#C49B5B; font-family:'Cormorant Garamond','Georgia',serif; font-weight:400; }
.quote-text-body { font-size:inherit; color:rgba(234,227,210,.85); line-height:1.9; }
.quote-text-body p { margin-bottom:10px; text-indent:2em; }
.quote-text-body p:first-child { text-indent:0; }
.gloss-term { border-bottom:1px dashed #C49B5B; cursor:help; position:relative; color:rgba(196,155,91,.8); }
.gloss-tip { display:none; position:absolute; bottom:100%; left:50%; transform:translateX(-50%); background:#1A2421; border:1px solid #C49B5B; border-radius:4px; padding:4px 8px; font-size:10px; color:#C49B5B; white-space:nowrap; z-index:10; font-family:system-ui,sans-serif; }
.gloss-term:hover .gloss-tip { display:block; }
.quote-block { background:#0D1412; border-left:2px solid #C49B5B; padding:16px 18px; margin:16px 0; border-radius:0 6px 6px 0; position:relative; }
.quote-line { width:30px; height:1px; background:linear-gradient(90deg,#C49B5B,transparent); margin-bottom:10px; }
.quote-text { font-size:inherit; color:#E6E1DA; font-style:italic; line-height:1.7; margin-bottom:10px; }
.quote-audio { display:flex; align-items:center; gap:8px; }
.audio-btn { display:flex; align-items:center; gap:6px; background:rgba(196,155,91,.08); border:1px solid rgba(196,155,91,.2); border-radius:20px; padding:6px 14px; color:#C49B5B; font-size:11px; font-family:system-ui,sans-serif; cursor:pointer; transition:all .3s; }
.audio-btn:hover { background:rgba(196,155,91,.15); }
.bookmark-btn { position:absolute; top:12px; right:12px; cursor:pointer; font-size:16px; opacity:.3; transition:all .3s; }
.bookmark-btn:hover { opacity:1; }
.bookmark-btn.active { opacity:1; color:#C49B5B; text-shadow:0 0 8px rgba(196,155,91,.4); }
.annot-section { margin-top:12px; }
.annot-content { padding:12px 14px; background:rgba(255,255,255,.02); border-radius:6px; border:1px solid rgba(196,155,91,.12); font-size:inherit; color:rgba(234,227,210,.6); line-height:1.7; }
.note-section { margin-top:8px; }
.note-toggle { font-size:10px; color:rgba(196,155,91,.4); cursor:pointer; font-family:system-ui,sans-serif; }
.note-toggle:hover { color:#C49B5B; }
.note-textarea { display:none; width:100%; margin-top:6px; padding:8px; background:rgba(255,255,255,.03); border:1px solid rgba(196,155,91,.12); border-radius:4px; color:#E6E1DA; font-size:12px; font-family:system-ui,sans-serif; resize:vertical; min-height:40px; outline:none; }
.note-textarea:focus { border-color:#C49B5B; }
.lotus-divider { display:flex; align-items:center; justify-content:center; gap:12px; margin:24px 0; opacity:.15; }
.lotus-divider svg { width:20px; height:20px; }
.lotus-divider-line { flex:1; height:1px; background:linear-gradient(90deg,transparent,#C49B5B,transparent); }
.nav { display:flex; gap:8px; margin-top:32px; }
.nb { display:flex; align-items:center; justify-content:center; flex:1; padding:14px 18px; background:rgba(255,255,255,.03); border-radius:8px; text-decoration:none; color:rgba(234,227,210,.6); font-size:clamp(13px,2.4vw,15px); border:1px solid rgba(196,155,91,.12); transition:all .3s; min-height:48px; font-family:system-ui,sans-serif; }
.nb:hover { border-color:#C49B5B; color:#C49B5B; background:rgba(196,155,91,.06); }
.nb-d { visibility:hidden; }
.header-mode { cursor:pointer; opacity:.4; }
.header-mode:hover { opacity:.8; }
.mobile-bar { display:none; position:fixed; bottom:0; left:0; right:0; z-index:50; background:rgba(19,27,24,.9); backdrop-filter:blur(12px); padding:8px 16px; border-top:1px solid rgba(196,155,91,.12); justify-content:space-around; }
@media (max-width:960px) { .mobile-bar { display:flex; } }
.mb-item { display:flex; flex-direction:column; align-items:center; gap:2px; color:rgba(234,227,210,.4); font-size:9px; font-family:system-ui,sans-serif; cursor:pointer; }
.mb-item:hover { color:#C49B5B; }
.footer { text-align:center; padding:24px 16px 40px; color:rgba(234,227,210,.15); font-size:clamp(10px,1.6vw,11px); }
.footer a { color:rgba(196,155,91,.3); text-decoration:none; }
.key-hint { position:fixed; bottom:80px; left:50%; transform:translateX(-50%); z-index:30; background:rgba(19,27,24,.8); backdrop-filter:blur(8px); border:1px solid rgba(196,155,91,.1); border-radius:20px; padding:6px 16px; font-size:10px; color:rgba(234,227,210,.3); font-family:system-ui,sans-serif; opacity:0; transition:opacity .5s; pointer-events:none; }
.key-hint.show { opacity:1; }
.back-top { position:fixed; bottom:80px; right:16px; z-index:40; width:40px; height:40px; border-radius:50%; background:rgba(196,155,91,.12); border:1px solid rgba(196,155,91,.2); color:#C49B5B; display:flex; align-items:center; justify-content:center; cursor:pointer; opacity:0; transition:all .3s; font-size:18px; }
.back-top.show { opacity:1; }
.back-top:hover { background:rgba(196,155,91,.2); }
.lightbox { display:none; position:fixed; inset:0; z-index:200; background:rgba(0,0,0,.92); cursor:zoom-out; }
.lightbox.show { display:flex; align-items:center; justify-content:center; }
.lightbox img { max-width:90vw; max-height:90vh; border-radius:6px; }
.lightbox-close { position:absolute; top:16px; right:20px; color:rgba(255,255,255,.5); font-size:28px; cursor:pointer; }
.reading-mode .sidebar-l, .reading-mode .sidebar-r { display:none; }
.reading-mode .main { max-width:780px; margin:0 auto; }
'''

JS = '''
var _S=function(){var h=document.documentElement.scrollHeight-window.innerHeight;document.getElementById('progress-fill').style.width=(window.scrollY/h)*100+'%';document.getElementById('back-top').classList.toggle('show',window.scrollY>300);var s=document.querySelectorAll('.reading-section'),t=document.querySelectorAll('.toc-item'),c='';s.forEach(function(x){x.classList.toggle('current',x.getBoundingClientRect().top<200&&x.getBoundingClientRect().bottom>0);if(x.getBoundingClientRect().top<200)c=x.id});t.forEach(function(x){x.style.color=x.getAttribute('href')==='#'+c?'#C49B5B':'rgba(234,227,210,.4)'});localStorage.setItem('vipassana_sp_'+window.location.href.split('/').pop(),window.scrollY);};window.addEventListener('scroll',_S);_S();
(function(){var k='vipassana_sp_'+window.location.href.split('/').pop();var p=localStorage.getItem(k);if(p)setTimeout(function(){window.scrollTo(0,parseInt(p))},100);})();
document.body.classList.add('page-fade');
setTimeout(function(){document.getElementById('key-hint').classList.add('show');setTimeout(function(){document.getElementById('key-hint').classList.remove('show')},4000);},1000);
document.addEventListener('keydown',function(e){var l=document.querySelectorAll('.nb');if(e.key==='ArrowRight'&&l[1]&&l[1].href)window.location.href=l[1].href;if(e.key==='ArrowLeft'&&l[0]&&l[0].href&&!l[0].classList.contains('nb-d'))window.location.href=l[0].href;});
var _z=['14px','16px','18px','20px'],_i=1;function cycleFontSize(){_i=(_i+1)%_z.length;document.body.style.fontSize=_z[_i];localStorage.setItem('vipassana_fs',_z[_i]);}var _s=localStorage.getItem('vipassana_fs');if(_s){_i=_z.indexOf(_s);if(_i<0)_i=1;document.body.style.fontSize=_s;}
var _m=document.querySelector('.header-mode');_m&&_m.addEventListener('click',function(){document.body.classList.toggle('reading-mode');localStorage.setItem('vipassana_rm',document.body.classList.contains('reading-mode'));});if(localStorage.getItem('vipassana_rm')==='true')document.body.classList.add('reading-mode');
localStorage.setItem('vipassana_lp',window.location.href.split('/').pop());
function showGloss(t){var e=document.getElementById('gloss-'+t);if(e){e.classList.add('highlight');e.scrollIntoView({behavior:'smooth',block:'center'});setTimeout(function(){e.classList.remove('highlight')},3000);}}
function openLightbox(s){document.getElementById('lightbox-img').src=s;document.getElementById('lightbox').classList.add('show');}
function toggleBM(id){var e=document.getElementById('bm-'+id);e.classList.toggle('active');var b=JSON.parse(localStorage.getItem('vipassana_bm')||'[]');var i=b.indexOf(id);if(i>=0)b.splice(i,1);else b.push(id);localStorage.setItem('vipassana_bm',JSON.stringify(b));e.innerHTML=e.classList.contains('active')?'\\u2605':'\\u2606';}
(function(){var b=JSON.parse(localStorage.getItem('vipassana_bm')||'[]');b.forEach(function(id){var e=document.getElementById('bm-'+id);if(e){e.classList.add('active');e.innerHTML='\\u2605';}});})();
(function(){var n=document.querySelectorAll('[id^=note-]');n.forEach(function(e){var v=localStorage.getItem('vipassana_note_'+e.id.replace('note-',''));if(v){e.value=v;e.style.display='block';e.previousElementSibling.innerHTML='&#9998; 编辑笔记';}});})();
if('serviceWorker' in navigator)navigator.serviceWorker.register('/vipassana/sw.js');
var nl=document.querySelectorAll('.nb');if(nl[1]&&nl[1].href){var l=document.createElement('link');l.rel='prefetch';l.href=nl[1].href;document.head.appendChild(l);}
'''

# Generate pages
for fn, title, sections, ch in PAGES:
    total = len(PAGES)
    idx = next(i for i, (f,_,_,_) in enumerate(PAGES) if f == fn)
    prev = f'<a class="nb" href="{PAGES[idx-1][0]}.html">← 上一页</a>' if idx > 0 else '<span class="nb nb-d"></span>'
    nextp = f'<a class="nb" href="{PAGES[idx+1][0]}.html">下一页 →</a>' if idx < total - 1 else '<span class="nb nb-d"></span>'
    
    imgs = img_map.get(ch, [f'ch{ch}.jpg'])
    if not imgs: imgs = [f'ch{ch}.jpg']
    # Filter to only existing images
    imgs = [i for i in imgs if os.path.exists(f'{PROJ}/img/{i}')]
    if not imgs: imgs = [f'ch{ch}.jpg']
    
    # Build TOC items
    toc_items = ''.join(f'<a class="toc-item" href="#s-{s["id"]}">{esc(s["id"])}</a>' for s, _ in sections)
    
    # Build glossary HTML
    glossary_html = ''
    for term, (cn, desc, goenka) in GLOSSARY.items():
        glossary_html += f'''<div class="gloss-item" id="gloss-{term}">
  <div class="gloss-seal">{cn}</div>
  <div class="gloss-pali">{term}</div>
  <div class="gloss-desc">{desc}</div>
  <div class="gloss-goenka">葛印卡解说：{goenka}</div>
</div>'''
    
    # Build cards
    cards = []
    for s_idx, (s, text) in enumerate(sections):
        sid = s['id']
        g = s.get('golden','').strip()
        a = s.get('annotation','').strip()
        safe_id = sid.replace('-', '_')
        audio_path = f'audio/golden_{safe_id}.mp3'
        has_audio = os.path.exists(f'{PROJ}/{audio_path}')
        
        img = imgs[s_idx % len(imgs)]
        is_first = (s_idx == 0)
        
        # Golden sentence with audio
        g_html = ''
        if g and has_audio:
            g_html = f'''<div class="quote-block">
  <span class="bookmark-btn" id="bm-{safe_id}" onclick="toggleBM('{safe_id}')">&#9734;</span>
  <div class="quote-line"></div>
  <div class="quote-text">「{esc(g)}」</div>
  <div class="quote-audio">
    <button class="audio-btn" onclick="document.getElementById('a-{safe_id}').play()">
      <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="#C49B5B" stroke-width="1.5"><circle cx="12" cy="12" r="10"/><polygon points="10,8 16,12 10,16" fill="#C49B5B" stroke="none"/></svg>
      <span>葛印卡导师开示</span>
    </button>
    <audio id="a-{safe_id}" src="{audio_path}" preload="none"></audio>
  </div>
</div>'''
        elif g:
            g_html = f'''<div class="quote-block">
  <div class="quote-line"></div>
  <div class="quote-text">「{esc(g)}」</div>
</div>'''
        
        # Annotation
        a_html = ''
        if a:
            a_html = f'<div class="annot-section"><div class="annot-content">{esc(a)}</div></div>'
        
        # Text with glossary term highlighting
        q = ''.join(f'<p>{esc(l)}</p>' for l in text)
        for term, (cn, _, _) in GLOSSARY.items():
            q = q.replace(f'{term}', f'<span class="gloss-term" onclick="showGloss(\'{term}\')">{term}<span class="gloss-tip">{cn}</span></span>')
        
        drop = ' drop-cap' if is_first else ''
        
        # Use section-specific image if available, fall back to chapter image
        section_img = f'ch{ch}-{safe_id}.jpg'
        if not os.path.exists(f'{PROJ}/img/{section_img}'):
            section_img = img
        else:
            section_img = f'ch{ch}-{safe_id}.jpg'
        
        cards.append(f'''<div class="reading-section" id="s-{sid}">
  <span class="para-num">&#182; {sid}</span>
  <div class="section-img"><img src="img/{section_img}" alt="" loading="lazy" onclick="openLightbox(this.src)"></div>
  {g_html}
  <div class="quote-text-body{drop}">{q}</div>
  {a_html}
  <div class="note-section">
    <div class="note-toggle" onclick="var n=this.nextElementSibling;n.style.display=n.style.display==='block'?'none':'block';n.focus()">&#9998; 添加笔记</div>
    <textarea class="note-textarea" id="note-{sid}" placeholder="在此写下你的想法…" oninput="localStorage.setItem('vipassana_note_{sid}',this.value)"></textarea>
  </div>
</div>
<div class="lotus-divider">
  <span class="lotus-divider-line"></span>
  <svg viewBox="0 0 24 24" fill="none" stroke="#C49B5B" stroke-width=".8"><path d="M12 2C12 2 8 8 8 12C8 15.3137 9.79086 18 12 18C14.2091 18 16 15.3137 16 12C16 8 12 2 12 2Z"/><path d="M12 22C12 22 10 18 10 16C10 14.3431 10.8954 13 12 13C13.1046 13 14 14.3431 14 16C14 18 12 22 12 22Z" opacity=".5"/></svg>
  <span class="lotus-divider-line"></span>
</div>''')
    
    # Assemble HTML
    html = f'''<!DOCTYPE html>
<html lang="zh-CN">
<head><meta charset="UTF-8"><meta name="viewport" content="width=device-width,initial-scale=1.0"><title>{esc(title)} — 内观——葛印卡的解脱之道</title>
<link rel="icon" type="image/svg+xml" href="img/favicon.svg">
<link rel="manifest" href="manifest.json">
<style>{CSS}
</style>
</head>
<body>
<div class="progress"><div class="progress-fill" id="progress-fill"></div></div>
<div class="header">
  <div class="header-left">
    <a href="index.html">&larr; 目录</a>
    <span class="header-title">{esc(title)}</span>
  </div>
  <svg class="header-mode" onclick="document.body.classList.toggle('reading-mode')" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="rgba(234,227,210,.5)" stroke-width="1.5"><path d="M1 12s4-8 11-8 11 8 11 8-4 8-11 8-11-8-11-8z"/><circle cx="12" cy="12" r="3"/></svg>
</div>
<div class="reading-layout">
  <div class="sidebar-l">
    <div class="sidebar-l-label">本页目录</div>
    {toc_items}
    <div class="sidebar-close" onclick="document.querySelector('.sidebar-l').classList.remove('show')">关闭</div>
  </div>
  <div class="main">
    {''.join(cards)}
    <div class="nav">{prev}{nextp}</div>
  </div>
  <div class="sidebar-r">
    <div class="sidebar-r-label">名词释义</div>
    {glossary_html}
    <div class="sidebar-close" onclick="document.querySelector('.sidebar-r').classList.remove('show')">关闭</div>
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
    <span>术语</span>
  </div>
  <div class="mb-item" onclick="cycleFontSize()">
    <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5"><path d="M11 4H4a2 2 0 00-2 2v14a2 2 0 002 2h14a2 2 0 002-2v-7"/><path d="M18.5 2.5a2.121 2.121 0 013 3L12 15l-4 1 1-4 9.5-9.5z"/></svg>
    <span>字号</span>
  </div>
</div>
<div class="lightbox" id="lightbox" onclick="this.classList.remove('show')"><span class="lightbox-close">&times;</span><img id="lightbox-img" src=""></div>
<div class="key-hint" id="key-hint">&#x2190; &#x2192; 键盘翻页</div>
<div class="footer"><a href="index.html">返回目录</a></div>
<div class="back-top" id="back-top" onclick="window.scrollTo({{top:0,behavior:'smooth'}})">&#8593;</div>
<script>{JS}
</script>
</body>
</html>'''
    
    with open(f'{PROJ}/{fn}.html', 'w') as f:
        f.write(html)
    print(f'  {fn}.html ({len(html)} bytes)')

print(f'\n✅ 总计 {len(PAGES)} 页')