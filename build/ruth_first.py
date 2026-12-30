"""The 2015 website of Dr. Ruth, rebuilt as a working showcase. Writes work/terrance-ruth/first/index.html
Words: his own, from the original (posted December 20, 2015), shortened. Left out on purpose: private details, two chapters, and the stock pictures of other photographers."""
import os
exec(open('/home/claude/build/ruth_logo15.py').read())
O='/home/claude/site/work/terrance-ruth/first/'
CSS='''
@font-face{font-family:"Lato";src:url(../fonts/first-lato.woff2) format("woff2");font-weight:400;font-display:swap}
@font-face{font-family:"Lato";src:url(../fonts/first-lato-bold.woff2) format("woff2");font-weight:700;font-display:swap}
@font-face{font-family:"Oswald";src:url(../fonts/first-oswald.woff2) format("woff2");font-weight:400;font-display:swap}
@font-face{font-family:"Oswald";src:url(../fonts/first-oswald-bold.woff2) format("woff2");font-weight:700;font-display:swap}
@font-face{font-family:"Crimson Text";src:url(../fonts/first-crimson.woff2) format("woff2");font-weight:400;font-display:swap}
@font-face{font-family:"Crimson Text";src:url(../fonts/first-crimson-italic.woff2) format("woff2");font-weight:400;font-style:italic;font-display:swap}
:root{--l:"Lato",Arial,sans-serif;--o:"Oswald","Arial Narrow",Arial,sans-serif;--c:"Crimson Text",Georgia,serif;--g:#575757}
[hidden]{display:none!important}
*{box-sizing:border-box;min-width:0}html{scroll-behavior:smooth;-webkit-text-size-adjust:100%}
body{margin:0;background:#fff;color:#4c4c4c;font:400 1.0625rem/1.75 var(--l);letter-spacing:.03em;overflow-x:clip}
img,svg{display:block;max-width:100%}img{height:auto}p,h1,h2,h3{margin:0}a{color:inherit}
:focus-visible{outline:3px solid #000;outline-offset:3px;box-shadow:0 0 0 3px #fff}
.skip{position:absolute;left:12px;top:-90px;background:#000;color:#fff;padding:10px 16px;z-index:60}.skip:focus{top:8px}
.note{position:sticky;top:0;z-index:40;display:flex;flex-wrap:wrap;align-items:center;justify-content:center;gap:2px 18px;padding:8px 16px;background:#000;color:#fff;font:400 15px/1.35 var(--l);letter-spacing:0;text-align:center}
.note a{font-weight:700;display:inline-flex;align-items:center;min-height:24px}
html.embed .note{display:none}
.w{width:min(1140px,100% - 44px);margin-inline:auto}
.vh{position:absolute;width:1px;height:1px;overflow:hidden;clip-path:inset(50%);white-space:nowrap}
.zig{width:34px;height:7px;display:block}
/* top */
.hd{display:flex;align-items:center;justify-content:space-between;gap:18px 40px;padding:26px 0 22px}
.hd .lg{display:block;width:134px;flex:none}
.hd ul,.ft ul{list-style:none;display:flex;flex-wrap:wrap;gap:4px clamp(16px,2.4vw,30px);margin:0;padding:0}
.hd li a{display:inline-flex;align-items:center;min-height:34px;color:#000;text-decoration:none;text-transform:uppercase;letter-spacing:.14em;font-size:.9375rem}
.hd li a:hover,.ft li a:hover{text-decoration:underline;text-underline-offset:.4em}
.hero img{width:100%;aspect-ratio:1500/998;object-fit:cover}
/* the bar */
.tick{display:grid;grid-template-columns:minmax(0,1fr) 285px;margin:30px auto 0;border-block:3px solid #000}
.tick .t{display:flex;align-items:center;gap:14px;min-height:46px}
.tick .t>i{border:7px solid transparent;border-left:11px solid #000;border-right:0;flex:none}
.tick .t button.h{flex:1;text-align:left;border:0;background:none;padding:6px 0;font:italic 400 1.1875rem/1.2 var(--c);letter-spacing:.03em;color:#000;cursor:pointer;min-height:44px;text-transform:uppercase}
.tick .t button.h:hover{text-decoration:underline;text-underline-offset:.25em}
.ar{border:0;background:none;width:44px;height:44px;cursor:pointer;display:grid;place-items:center;color:#000}.ar svg{width:15px}.ar:hover{background:#eee}
.find{display:flex;background:#000;color:#fff;align-items:center}
.find input{flex:1;width:100%;border:0;background:none;color:#fff;font:400 .9375rem/1.2 var(--l);letter-spacing:.12em;padding:10px 0 10px 24px;min-height:44px}
.find input::placeholder{color:#c9c9c9;text-transform:uppercase}
.find button{border:0;background:none;color:#fff;width:52px;height:44px;cursor:pointer;display:grid;place-items:center}.find svg{width:17px}
.find :focus-visible{outline-color:#fff;outline-offset:-5px;box-shadow:none}
.res{padding:20px 0 0;font:400 1.0625rem/1.5 var(--l);color:#222}
.res ul{margin:8px 0 0;padding:0;list-style:none;display:grid;gap:4px}
.res button{border:0;background:none;padding:6px 0;min-height:32px;font:italic 400 1.25rem/1.2 var(--c);color:#000;text-decoration:underline;text-underline-offset:.25em;cursor:pointer;text-align:left}
/* the big card */
.feat{display:grid;grid-template-columns:minmax(0,1.4fr) minmax(0,1fr);background:#f8f8f8;margin-top:54px;min-height:450px}
.feat .im{position:relative;overflow:hidden;background:#111}
.feat .im img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;opacity:0;transition:opacity .8s}
.feat .im img.on{opacity:1}
.feat .im::after{content:"";position:absolute;right:0;top:78px;border:28px solid transparent;border-right-color:#f8f8f8;border-left:0}
.feat .tx{padding:50px clamp(24px,3.6vw,50px) 40px;display:grid;gap:20px;align-content:start;justify-items:start}
.meta{font:400 .9375rem/1.3 var(--o);letter-spacing:.06em;text-transform:uppercase;color:var(--g)}
.feat h2{overflow-wrap:anywhere;font:400 min(1.75rem,7.2vw)/1.2 var(--c);letter-spacing:.02em;color:#000;text-transform:uppercase;text-wrap:balance}
.out{border:2px solid #767676;background:none;color:#222;font:400 .9375rem/1 var(--o);letter-spacing:.14em;text-transform:uppercase;padding:0 26px;min-height:44px;cursor:pointer}.out:hover{background:#000;color:#fff;border-color:#000}
@media(max-width:820px){.feat{grid-template-columns:1fr}.feat .im{aspect-ratio:1.44}.feat .im::after{right:auto;left:36px;top:auto;bottom:0;border:24px solid transparent;border-bottom-color:#f8f8f8;border-top:0}.tick{grid-template-columns:1fr;border-bottom:0}.find{margin-top:0}.hd{flex-direction:column;align-items:flex-start}}
/* research */
.rs{padding-top:86px;scroll-margin-top:40px}
.st{display:flex;align-items:center;gap:20px}.st::after{content:"";flex:1;height:2px;background:#efefef}
.st h2{font:700 1.95rem/1.1 var(--o);letter-spacing:.06em;color:#111;text-transform:uppercase}
.cards{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:30px;margin-top:36px}
@media(max-width:700px){.cards{grid-template-columns:1fr}}
.cards .im{position:relative;margin-bottom:46px}.cards img{width:100%;aspect-ratio:1.44;object-fit:cover}
.cards .lb{position:absolute;left:50%;bottom:-26px;transform:translateX(-50%);background:#fff;border:1px solid #e4e4e4;width:max-content;max-width:88%;min-width:180px;text-align:center;padding:15px 20px;font:400 .9375rem/1.3 var(--o);letter-spacing:.12em;text-transform:uppercase;color:#111}
.cards h3{font:400 1.25rem/1.32 var(--c);letter-spacing:.01em;color:#000;text-transform:uppercase}
.cards p{margin-top:10px;font-size:.9375rem;color:var(--g)}
/* the reading column */
.col{display:grid;grid-template-columns:minmax(0,780px) minmax(0,300px);justify-content:space-between;gap:60px;padding-top:92px}
@media(max-width:960px){.col{grid-template-columns:minmax(0,1fr)}}
.post{margin-bottom:84px}
.post h2{font:400 clamp(1.7rem,3vw,1.95rem)/1.2 var(--c);color:#000;text-align:center;text-transform:uppercase;text-wrap:balance}
.post .zig{margin:26px auto 28px}
.post>img{width:100%;aspect-ratio:1.75;object-fit:cover}
.post p{margin-top:22px}
.post .row{display:flex;flex-wrap:wrap;justify-content:space-between;align-items:center;gap:8px 20px;margin-top:22px;padding-bottom:18px;border-bottom:6px solid #000}
.keep{border:0;background:none;padding:0;min-height:44px;font:400 1.0625rem/1 var(--o);letter-spacing:.04em;text-transform:uppercase;color:#000;cursor:pointer}.keep:hover{text-decoration:underline;text-underline-offset:.35em}
aside{display:grid;gap:56px;align-content:start}
aside h2{position:relative;background:#000;color:#fff;text-align:center;font:400 1.0625rem/1.2 var(--o);letter-spacing:.13em;text-transform:uppercase;padding:11px}
aside h2::after{content:"";position:absolute;left:50%;top:100%;border:13px solid transparent;border-top-color:#000;border-bottom:0;transform:translateX(-50%)}
#about{scroll-margin-top:60px;text-align:center}
#about img{width:184px;height:184px;border-radius:50%;object-fit:cover;margin:30px auto 22px}
#about b{display:block;font:italic 400 1.4rem/1.2 var(--c);color:#000}
#about .meta{margin:10px 0 20px;font-size:.875rem}#about .zig{margin:0 auto 22px}#about p:last-child{text-align:left}
.let{border:1px solid #e4e4e4;padding:40px 24px 28px;text-align:center}
.let button{border:0;background:none;font:italic 400 1.1875rem/1.45 var(--c);color:#000;cursor:pointer;text-decoration:underline;text-underline-offset:.25em;text-decoration-color:#999}
.let p{margin-top:12px}
/* the end */
.ft{background:#000;color:#fff;margin-top:40px;scroll-margin-top:0}
.ft .w{display:flex;flex-wrap:wrap;justify-content:space-between;align-items:center;gap:30px 60px;padding:84px 0 70px}
.ft b{display:block;font:700 1.95rem/1.1 var(--o);letter-spacing:.05em;text-transform:uppercase}
.ft i{display:block;margin-top:14px;font:italic 400 1.0625rem/1.2 var(--c);color:#c4c4c4}
.ft li a{display:inline-flex;align-items:center;min-height:34px;font:400 .9375rem/1 var(--o);letter-spacing:.08em;text-transform:uppercase;text-decoration:none}
.ft :focus-visible{outline-color:#fff;box-shadow:none}
.ft .sm{border-top:1px solid #3a3a3a;padding:22px 0 30px;font-size:.9375rem;line-height:1.6;letter-spacing:.01em;color:#d6d6d6;display:block}
dialog{border:0;padding:0;width:min(760px,94vw);max-height:min(86vh,860px);color:#3f3f3f}
dialog::backdrop{background:#000c}
.read{padding:clamp(28px,5vw,64px);display:grid;gap:1.1em}
.read h2{font:400 clamp(1.7rem,3vw,2.1rem)/1.15 var(--c);color:#000;text-transform:uppercase}.read h2:focus-visible{outline:0;box-shadow:none}
.read .out{justify-self:start}
@media(prefers-reduced-motion:reduce){html{scroll-behavior:auto}*{transition:none!important}}
'''
ZIG='<svg class="zig" viewBox="0 0 34 7" aria-hidden="true"><path fill="none" stroke="#000" stroke-width="1.8" d="M1 6 5 1.5 9 6 13 1.5 17 6 21 1.5 25 6 29 1.5 33 6"/></svg>'
AR=lambda d:f'<svg viewBox="0 0 16 24" aria-hidden="true"><path fill="none" stroke="currentColor" stroke-width="3" d="{d}"/></svg>'
CH=[('two','Chapter Two: Fatherhood','Parenting','first-stone','A wall of rough stone blocks, in black and white',
  ['From the beginning I realized that your life journey is directly connected to my own life decisions.'],
  ['From the beginning I realized that your life journey is directly connected to my own life decisions.','Your race does not predetermine your life journey.']),
 ('three','Chapter Three: Safe Space','Education','first-steps','Empty concrete steps of an outdoor theater, in black and white',
  ['Every day, I watch you investigate the nuances of your environment, already identifying questions and finding answers for yourself. Your observations of your environment are shaping your worldview.'],
  ['Every day, I watch you investigate the nuances of your environment, already identifying questions and finding answers for yourself. Your observations of your environment are shaping your worldview.','I created a safe space at my school. The safe space allows for raw conversations, quality time, and a caring heart where an adult is able to speak against that negative self-image of struggling students.','Studies show that students regardless of race perform better when coached by someone who cares about their progress. Many students are in need of caring adults who can show them the path from a school experience defined by failure to a school experience full of hope.']),
 ('four','Chapter Four: Grace Covered in Hope','Hope','first-curve','The curved shadow of a building on a pale wall, in black and white',
  ['On the surface, we feel the social distrust, anger, and a lack of hope for collective healing.','However, son, I feel an undercurrent of hope covered in grace.'],
  ['Over the course of the summer in 2015, racially-charged crimes stirred emotions and conversation across our country. The timing and consistency of these events generated reminders of the cultural distinctions that separate groups of people in America to this day.','The South Carolina AME church shooting was a sad reflection of the mood around cultural differences. On the surface, we feel the social distrust, anger, and a lack of hope for collective healing.','However, son, I feel an undercurrent of hope covered in grace.','Cultural healing is a long journey, and hope gives us the patience to complete the journey without violence and with grace.','Son, hope must be married to grace. I am speaking of the grace that rewards an undeserving person with love. The grace that allows us not to seek revenge or continued retaliation, and instead creates the space for forgiveness.','I dare you to love, hope, and forgive even in times like these.']),
 ('six','Chapter Six: Christmas Is Christmas','Community','first-socks','Close view of Dr. Ruth’s striped socks and leather shoe, in black and white',
  ['The holidays are branded as a time of happy moments with family, friends, and food. Every holiday song speaks to the wonderful time we enjoy sharing gifts. But for my students, the holidays represent moments and emotions from family connection to family disconnection.'],
  ['The holidays are branded as a time of happy moments with family, friends, and food. Every holiday song speaks to the wonderful time we enjoy sharing gifts. But for my students, the holidays represent moments and emotions from family connection to family disconnection.','Within each school, the conversations of the students are an indicator of the health of their community.','Every student can deliver gifts filled with many lessons that improve the health of the school community no matter how many mistakes they make in their journey.','The small cafeteria at the school is packed during the holiday celebration. Present at each annual celebration are church groups, wealthy and poor community members, local and distant friends and family members.'])]
RS=[('Education Reform','Education reform','first-windows','Two dark windows in a pale wall, in black and white'),('Comparative Standards of Evidence in Social Work','Social work','first-stone','Rough stone blocks, in black and white'),('Governance Tools Addressing the Welfare Issue','Governance','first-curve','A curved shadow on a pale wall, in black and white')]
DAY='December 20, 2015'
feat_im=''.join(f'<img src="../img/{f}.webp" alt=""{" class=on" if i==0 else " loading=lazy"} width="900" height="625">' for i,(_,_,_,f,_,_,_) in enumerate(CH))
cards=''.join(f'<article><div class="im"><img src="../img/{f}.webp" alt="{a}" loading="lazy" width="900" height="625"><span class="lb">{l}</span></div><h3>{t}</h3><p>{DAY}</p></article>' for t,l,f,a in RS)
posts=''.join(f'<article class="post"><h2>{t}</h2>{ZIG}<img src="../img/{f}.webp" alt="{a}" loading="lazy" width="900" height="514">{"".join(f"<p>{x}</p>" for x in ex)}<div class="row"><span class="meta">{tag} / {DAY}</span><button class="keep" type="button" data-read="{k}" aria-label="Keep reading {t}">Keep reading</button></div></article>' for k,t,tag,f,a,ex,_ in reversed(CH[1:]))
dl=''.join(f'<dialog id="d-{k}" aria-labelledby="h-{k}"><div class="read"><p class="meta">{tag} / {DAY}</p><h2 id="h-{k}" tabindex="-1" autofocus>{t}</h2>{"".join(f"<p>{x}</p>" for x in full)}<p class="meta">Shortened for this showcase</p><button class="out" type="button" data-close>Close</button></div></dialog>' for k,t,tag,_,_,_,full in CH)
import json
DATA=json.dumps([dict(k=k,t=t,g=tag,x=ex[-1]) for k,t,tag,_,_,ex,_ in CH],ensure_ascii=False)
RT=json.dumps([t for t,*_ in RS])
JS='''
const $=(s,r=document)=>r.querySelector(s),$$=(s,r=document)=>[...r.querySelectorAll(s)];
if(parent!==window&&location.search.includes('embed'))document.documentElement.classList.add('embed');
const C=__DATA__,R=__RT__,calm=matchMedia('(prefers-reduced-motion:reduce)').matches;let i=0,tm=null;
const read=k=>$('#d-'+k).showModal();
const show=k=>{i=(k+C.length)%C.length;const c=C[i];$('.tick .h').textContent=c.t;$('#fm').textContent=c.g+' / December 20, 2015';$('#ft').textContent=c.t;$('#fx').textContent=c.x;$$('.feat .im img').forEach((m,j)=>m.classList.toggle('on',j===i))};
const stop=()=>{clearInterval(tm);tm=null};
$('#pv').onclick=()=>{stop();show(i-1)};$('#nx').onclick=()=>{stop();show(i+1)};
$('.tick .h').onclick=()=>{stop();read(C[i].k)};$('#fr').onclick=()=>{stop();read(C[i].k)};
$('.feat').addEventListener('pointerenter',stop);$('.feat').addEventListener('focusin',stop);$('.tick').addEventListener('focusin',stop);
if(!calm)tm=setInterval(()=>document.hidden||$('dialog[open]')||show(i+1),5200);
$$('[data-read]').forEach(b=>b.onclick=()=>read(b.dataset.read));
$$('dialog').forEach(d=>d.addEventListener('click',e=>{if(e.target===d||e.target.closest('[data-close]'))d.close()}));
$('.find').onsubmit=e=>{e.preventDefault();stop();const q=e.target.q.value.trim().toLowerCase(),o=$('#res');o.replaceChildren();if(!q){o.hidden=true;return}
const p=document.createElement('p'),u=document.createElement('ul');let n=0;
C.forEach(c=>{if((c.t+' '+c.g+' '+$('#d-'+c.k).textContent).toLowerCase().includes(q)){n++;const l=document.createElement('li'),b=document.createElement('button');b.type='button';b.textContent=c.t;b.onclick=()=>read(c.k);l.append(b);u.append(l)}});
R.forEach(t=>{if(('research '+t).toLowerCase().includes(q)){n++;const l=document.createElement('li');l.textContent='Research: '+t;u.append(l)}});
p.textContent=n?n+(n===1?' result for ':' results for ')+'“'+e.target.q.value.trim()+'”':'Nothing found for “'+e.target.q.value.trim()+'”. Try hope, school or research.';o.append(p,u);o.hidden=false};
$('#nl').onclick=e=>{const m=$('#nlm');m.hidden=false;m.focus()};show(0);
'''.replace('__DATA__',DATA).replace('__RT__',RT)
NAV=[('home','Home'),('about','About'),('research','Research'),('connect','Connect')]
nav=lambda: ''.join(f'<li><a href="#{i}">{t}</a></li>' for i,t in NAV)
page=f'''<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Dr. Terrance Ruth, the 2015 website (showcase rebuild by Townsfolk)</title>
<meta name="robots" content="noindex"><meta name="description" content="A showcase rebuild of the website that we designed for Dr. Terrance Ruth in December 2015. Nothing here is sent.">
<meta name="claude:search" content="Working showcase rebuild of the 2015 website for Dr. Terrance Ruth, professor, speaker and educational leader. Black and white, with a wide photo of him on the steps of an outdoor theater, a news bar, research cards, letters set as chapters, a sidebar about the author and a black footer. A bar at the top says that it is a showcase.">
<link rel="icon" href="icon.svg" type="image/svg+xml"><style>{CSS}</style></head><body id="home">
<a class="skip" href="#main">Skip to the letters and research</a>
<div class="note"><span>Showcase of a 2015 website. Nothing is sent.</span><a href="../index.html#first">Back to the case study</a></div>
<header class="w hd"><h1 class="lg">{logo15(alt='Terrance Ruth')}</h1><nav aria-label="Main menu"><ul>{nav()}</ul></nav></header>
<main id="main" tabindex="-1" style="outline:none">
<div class="w hero"><img src="../img/amphitheater.webp" width="1500" height="998" alt="Black and white photo. Dr. Ruth stands in profile on the steps of an empty outdoor theater"></div>
<div class="w tick"><div class="t"><i aria-hidden="true"></i><button class="h" type="button">{CH[0][1]}</button><button class="ar" type="button" id="pv" aria-label="Previous letter">{AR("M13 3 4 12l9 9")}</button><button class="ar" type="button" id="nx" aria-label="Next letter">{AR("M3 3l9 9-9 9")}</button></div><form class="find" role="search"><input name="q" type="text" placeholder="Type to search..." aria-label="Search this site" autocomplete="off" maxlength="40"><button type="submit" aria-label="Search"><svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="10" cy="10" r="7" fill="none" stroke="currentColor" stroke-width="3.4"/><path stroke="currentColor" stroke-width="4" d="M15 15l7 7"/></svg></button></form></div>
<div class="w res" id="res" role="status" hidden></div>
<section class="w feat" aria-labelledby="ft"><div class="im">{feat_im}</div><div class="tx"><p class="meta" id="fm">{CH[0][2]} / {DAY}</p>{ZIG}<h2 id="ft">{CH[0][1]}</h2><p id="fx">{CH[0][5][-1]}</p><button class="out" type="button" id="fr">Read more</button></div></section>
<section class="w rs" id="research" aria-labelledby="rh"><div class="st"><h2 id="rh">Research</h2></div><p>Discover Dr. Ruth’s Latest In Education</p><div class="cards">{cards}</div></section>
<div class="w col"><div id="letters" style="scroll-margin-top:60px">{posts}</div>
<aside><section id="about" aria-labelledby="ab"><h2 id="ab">About author</h2><img src="../img/first-portrait.webp" width="418" height="418" loading="lazy" alt="Black and white portrait of Dr. Ruth in a dark suit, looking to the side"><b>Dr. Terrance Ruth</b><p class="meta">Professor, speaker, educational leader</p>{ZIG}<p>Dr. Terrance Ruth is an education policy communications specialist at the Friday Institute for Educational Innovation, North Carolina State University. His research focus is poverty and globalization. He is also the principal of an alternative school, AMIkids, in Raleigh.</p></section>
<section aria-labelledby="nh"><h2 id="nh">Newsletter</h2><div class="let"><button type="button" id="nl">Click here to receive the latest words of wisdom from Dr. Terrance Ruth</button><p id="nlm" tabindex="-1" hidden>The newsletter is closed. This is a showcase, so there is nothing to sign up for.</p></div></section>
<img src="../img/first-banner.webp" width="640" height="908" loading="lazy" alt="Dr. Ruth sits on a low stone wall with his legs crossed, in a gray jacket, a dark tie and striped socks"></aside></div>
</main>
<footer class="ft" id="connect"><div class="w"><div><b>Dr. Terrance Ruth</b><i>© Terrance Ruth 2016</i></div><nav aria-label="Footer menu"><ul>{nav()}</ul></nav></div><p class="w sm">Designed for Dr. Ruth in December 2015. This copy is a showcase by <a href="../../../index.html">Townsfolk</a>. The words are his, shortened. We left out the names and private details of his family, and pictures that belong to other people. We drew the phone layout new. The descriptions of his work are from 2015.</p></footer>
{dl}<script>{JS}</script></body></html>'''
os.makedirs(O,exist_ok=True); open(O+'index.html','w').write(page)
open(O+'icon.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="60 100 820 820"><path fill="#fff" d="M60 100H880V920H60z"/><path fill="#000" fill-rule="evenodd" d="{A15} {HOLE}"/></svg>')
print('first',len(page))
