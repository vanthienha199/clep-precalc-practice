"""Builds real_exam.html: a full 48-question CLEP Precalculus practice exam that runs like the real test.
Section 1: 25 questions, 50 minutes, graphing calculator allowed. Section 2: 23 questions, 40 minutes, no calculator.
Two modes: Hint mode (helpers open, feedback after each locked answer) and Exam mode (nothing until submit).
Questions and numeric answer checks live in real_qs.py (which loads real_qs_a.py .. real_qs_d.py)."""
import json, re, importlib.util

_sp = importlib.util.spec_from_file_location('real_qs', 'real_qs.py'); R = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(R)
QS = R.QS
assert len(QS) == 48
AREAS = {'REP': 'Representations of functions', 'ALG': 'Algebraic expressions, equations and inequalities',
         'FUN': 'Functions: concept, properties and operations', 'TRIG': 'Trigonometry and its applications',
         'GEO': 'Analytic geometry', 'MOD': 'Functions as models'}

src = open('checkup_src.html').read().replace('/*BASE*/', open('base.css').read())
head = src[:src.index('</style>')]
head = head.replace('<title>Trig Test Practice</title>', '<title>CLEP Precalculus Practice Exam</title>')
head = re.sub(r'<meta name="description" content="[^"]*">', '<meta name="description" content="Full 48-question CLEP Precalculus practice exam in two timed sections, with a Hint mode and an Exam mode.">', head)
assert 'CLEP Precalculus Practice Exam' in head

CSS = """.kid{background:var(--card);border:1.5px solid color-mix(in oklab,var(--ke) 45%,var(--card));border-left:5px solid var(--ke);border-radius:12px;padding:10px 14px;margin:6px 0 12px;font-size:15.5px;line-height:1.6}
.kid b:first-child{display:block;font-size:12px;letter-spacing:.08em;text-transform:uppercase;color:var(--ke);margin-bottom:3px}
.labbox{background:var(--card);border:1px solid var(--line);border-radius:12px;padding:10px 12px;margin:0 0 12px}
.ltip{font-size:14px;color:var(--muted);margin:2px 0 6px}
.labsvg{width:100%;max-width:420px;display:block;margin:4px auto;background:var(--paper);border-radius:10px}
.labsvg text{font-family:inherit}
.lread{font-size:14.5px;line-height:1.65;margin:6px 2px;min-height:1.6em}
.lrow{display:grid;grid-template-columns:minmax(110px,auto) 1fr 54px;gap:10px;align-items:center;margin:5px 0;font-size:14px}
.lrow input{width:100%;accent-color:var(--force)}.lrow .lv{text-align:right;font-variant-numeric:tabular-nums}
.mach{font-size:15px}.mrow{display:flex;flex-wrap:wrap;align-items:center;gap:6px;margin:8px 0}
.mlab{font-weight:800;min-width:120px;color:var(--force)}.mbox{border:2px solid var(--ink);border-radius:8px;padding:2px 10px;font-weight:800;background:var(--paper);font-variant-numeric:tabular-nums}
.mbox.in{border-color:var(--force);color:var(--force)}.marrow{color:var(--muted);font-size:13.5px}.marrow i{color:var(--ke);font-style:normal;font-weight:700}
.mnote{font-size:14px;color:var(--muted);margin-top:4px}
.exl{display:inline-block;background:var(--pos);color:#fff;border-radius:6px;padding:0 8px;font-size:12px;letter-spacing:.06em;text-transform:uppercase;margin-right:8px;vertical-align:2px}
.calc{display:block;font-size:14.5px;font-weight:800;border-radius:10px;padding:6px 12px;margin:2px 0 10px;border:2px solid}
.calc.yes{color:var(--pos);background:color-mix(in oklab,var(--pos) 10%,var(--card));border-color:var(--pos)}
.calc.no{color:var(--neg);background:color-mix(in oklab,var(--neg) 9%,var(--card));border-color:var(--neg)}
.calcs{display:inline-block;font-size:12px;font-weight:800;border-radius:6px;padding:0 8px;margin-right:8px;vertical-align:2px;border:1.5px solid}
.calcs.yes{color:var(--pos);border-color:var(--pos)}.calcs.no{color:var(--neg);border-color:var(--neg)}
.say{font-size:15.5px;line-height:1.55}.sm{margin-top:4px;font-size:16.5px}
.grid.solo{grid-template-columns:1fr;max-width:820px}
.hidden{display:none!important}
.startgrid{display:grid;grid-template-columns:1fr 1fr;gap:16px;margin:14px 0}
@media (max-width:700px){.startgrid{grid-template-columns:1fr}}
.mode{border:2px solid var(--line);background:var(--paper);border-radius:14px;padding:16px 18px}
.mode h2{margin:0 0 6px;font-size:21px}.mode.h h2{color:var(--pos)}.mode.e h2{color:var(--neg)}
.mode p{color:var(--muted);font-size:15px;line-height:1.55;margin:0 0 10px}
.mstat{font-size:14.5px;font-weight:700;margin:0 0 10px}
.mode .btns{display:flex;flex-wrap:wrap;gap:8px;align-items:center}
.chk{display:flex;gap:8px;align-items:center;font-size:14.5px;margin:0 0 10px;cursor:pointer}
.chk input{width:18px;height:18px;accent-color:var(--force)}
.facts{width:100%;border-collapse:collapse;font-size:15px;margin:6px 0}
.facts td,.facts th{border-bottom:1px solid var(--line);padding:6px 8px;text-align:left;vertical-align:top}
.ptitle{font-size:22px;font-weight:800;margin:0 0 6px}
/* testing software frame */
#exam{padding:0;overflow:hidden}
.tbar{display:flex;flex-wrap:wrap;align-items:center;justify-content:space-between;gap:8px 16px;background:#1d2b4f;color:#fff;padding:10px 16px}
.tbar .tt{font-weight:800;letter-spacing:.01em}.tbar .tm{font-size:12px;font-weight:700;background:rgba(255,255,255,.16);border-radius:6px;padding:1px 8px;margin-left:8px;vertical-align:2px}
.tbar .where{display:flex;gap:14px;font-weight:700;font-variant-numeric:tabular-nums}
.tbar .clockbox{display:flex;align-items:center;gap:8px}
.clock{font-size:18px;font-weight:800;font-variant-numeric:tabular-nums;min-width:4.2em;text-align:right}
.clock.low{color:#ffb4ab}
.tbtn{background:transparent;color:#fff;border:1.5px solid rgba(255,255,255,.55);border-radius:8px;padding:3px 10px;font:inherit;font-size:13px;font-weight:700;cursor:pointer}
.tbtn:hover{background:rgba(255,255,255,.12)}.tbtn:focus-visible,.btn:focus-visible,.opt:focus-visible,.rv:focus-visible{outline:3px solid var(--disp);outline-offset:2px}
.tools{display:flex;flex-wrap:wrap;align-items:center;gap:8px 12px;padding:10px 16px;border-bottom:1px solid var(--line);background:var(--soft)}
.flag{display:inline-flex;align-items:center;gap:6px}
.flag i{display:inline-block;width:10px;height:13px;border-left:2px solid currentColor;position:relative}
.flag i::after{content:"";position:absolute;left:0;top:0;width:9px;height:7px;background:currentColor}
.btn.marked{border-color:var(--disp);color:var(--disp);background:color-mix(in oklab,var(--disp) 12%,var(--card))}
.badge{display:inline-block;font-size:13px;font-weight:800;border-radius:999px;padding:3px 10px;border:1.5px solid var(--pos);color:var(--pos);background:color-mix(in oklab,var(--pos) 10%,var(--card))}
.badge.no{border-color:var(--neg);color:var(--neg);background:color-mix(in oklab,var(--neg) 9%,var(--card))}
.tools a{font-weight:700;font-size:14px;color:var(--force)}
.qbody{padding:16px}
.numin{display:flex;flex-wrap:wrap;gap:10px;align-items:center;margin:10px 0}
.numin input{font:inherit;font-size:20px;font-weight:700;width:11em;max-width:100%;padding:8px 12px;border:2px solid var(--line);border-radius:10px;background:var(--paper);color:var(--ink)}
.numin input:focus{outline:none;border-color:var(--force)}
.numin input.right{border-color:var(--pos)}.numin input.wrong{border-color:var(--neg)}
.navrow{display:flex;justify-content:space-between;gap:10px;padding:12px 16px;border-top:1px solid var(--line);background:var(--soft)}
.rvgrid{display:grid;grid-template-columns:repeat(auto-fill,minmax(150px,1fr));gap:8px;margin:12px 0}
.rv{display:flex;flex-direction:column;align-items:flex-start;gap:2px;text-align:left;border:1.5px solid var(--line);background:var(--paper);color:var(--ink);border-radius:10px;padding:8px 10px;cursor:pointer;font:inherit;font-size:14px}
.rv b{font-size:15px}.rv.un{border-style:dashed}.rv.un span{color:var(--neg);font-weight:700}.rv.ans span{color:var(--pos);font-weight:700}
.rv.mk{border-color:var(--disp)}.rv .mkt{color:var(--disp);font-weight:800}
.legend{display:flex;flex-wrap:wrap;gap:8px 18px;font-size:15px;font-weight:700}
.big{font-size:32px;font-weight:800;margin:4px 0 4px}
.est{background:var(--soft);border-radius:12px;padding:10px 14px;margin:10px 0}
.atab{width:100%;border-collapse:collapse;font-size:15px;margin:8px 0}
.atab td,.atab th{border-bottom:1px solid var(--line);padding:7px 8px;text-align:left}
.atab td.n{white-space:nowrap;font-variant-numeric:tabular-nums;font-weight:700}
.meter{height:8px;border-radius:99px;background:var(--line);min-width:60px;overflow:hidden}.meter i{display:block;height:100%;background:var(--pos)}
.rq{border:1.5px solid var(--line);border-radius:12px;padding:12px 14px;margin:12px 0;background:var(--paper)}
.rq.bad{border-left:5px solid var(--neg)}.rq.good{border-left:5px solid var(--pos)}
.rq .rh{font-weight:800;margin-bottom:6px}.rq .ra{margin:6px 0}
.note{background:color-mix(in oklab,var(--disp) 12%,var(--card));border-radius:10px;padding:8px 12px;font-weight:700;margin:8px 0}
@media (max-width:900px){#grid .yt{order:-1}}
.qtbl{border-collapse:collapse;margin:8px 0;font-size:16px}.qtbl td,.qtbl th{border:1px solid var(--line);padding:4px 12px;text-align:center}
"""

BODY = r"""</style>
</head>
<body>
<div class="wrap">
  <div class="head">
    <h1>CLEP Precalculus: Practice Exam</h1>
    <p>48 new questions set up like the real test: Section 1 has 25 questions in 50 minutes with a graphing calculator, Section 2 has 23 questions in 40 minutes with no calculator.</p>
    <div class="secnav"><button class="btn" id="goStart">Start screen</button></div>
  </div>
  <div class="card" id="start">
    <div class="ptitle">Pick a mode</div>
    <div class="startgrid">
      <div class="mode h"><h2>Hint mode</h2><p>Practice with help. Every question has Show hint and an open Watch me panel: the story, the lab and a worked example. Lock your answer to see right or wrong and the How? steps.</p>
        <label class="chk"><input type="checkbox" id="hintTimer"> Use the timer (off by default)</label>
        <div class="mstat" id="statH"></div>
        <div class="btns"><button class="btn main" id="goH">Start Hint mode</button><button class="btn" id="resetH">Start over</button></div></div>
      <div class="mode e"><h2>Exam mode</h2><p>Exactly like the real test. Timer on, no hints, no right or wrong until you submit the whole exam. Then you see every answer with the How? steps, and Watch me opens.</p>
        <div class="mstat" id="statE"></div>
        <div class="btns"><button class="btn main" id="goE">Start Exam mode</button><button class="btn" id="resetE">Start over</button></div></div>
    </div>
    <div class="lbl b" style="margin-top:6px">How the real CLEP Precalculus works</div>
    <table class="facts"><tr><th>Section 1</th><td>25 questions, about 50 minutes. An online graphing calculator is on screen (here: a Desmos link). Only some questions need it.</td></tr>
    <tr><th>Section 2</th><td>23 questions, about 40 minutes. No calculator.</td></tr>
    <tr><th>Questions</th><td>Mostly multiple choice. A few ask you to type a number.</td></tr>
    <tr><th>Rules</th><td>You can skip, mark for review and come back inside a section. Once a section ends you cannot go back to it. There is no penalty for guessing: never leave a question blank.</td></tr></table>
    <p class="tip">Source: College Board, CLEP Precalculus exam page (clep.collegeboard.org/clep-exams/precalculus). Progress is saved on this device only, separately for each mode.</p>
  </div>

  <div class="card hidden" id="exam">
    <div class="tbar"><div><span class="tt">CLEP Precalculus</span><span class="tm" id="mchip"></span></div>
      <div class="where"><span id="secl"></span><span id="qofn"></span></div>
      <div class="clockbox"><span class="clock" id="clock"></span><button class="tbtn" id="tog">Hide time</button></div></div>
    <div class="tools" id="tools"><button class="btn flag" id="mark"><i></i><span>Mark for review</span></button><button class="btn" id="toReview">Review</button>
      <span id="calcInfo"></span></div>
    <div class="qbody">
      <div class="note hidden" id="upnote"></div>
      <div class="grid" id="grid">
        <div class="col wm" id="wm"></div>
        <div class="col yt">
          <div class="qnum" id="qnum"></div>
          <div class="prob" id="qtext"></div>
          <div id="opts"></div>
          <div class="btns" id="actions"><button class="btn main" id="lock" disabled>Lock in my answer</button><button class="btn" id="hintBtn">Show hint</button></div>
          <div class="tip" id="locknote"></div>
          <div class="hint" id="hint"></div>
          <div id="exp"></div>
        </div>
      </div>
    </div>
    <div class="navrow"><button class="btn" id="prev">&larr; Previous</button><button class="btn main" id="next">Next &rarr;</button></div>
  </div>

  <div class="card hidden" id="review"></div>
  <div class="card hidden" id="between"></div>
  <div class="card hidden" id="result"></div>
  <div class="foot"><span>Answers are saved on this device only.</span></div>
</div>
<script>
window.addEventListener('DOMContentLoaded',()=>{
const $=id=>document.getElementById(id);
const css=v=>getComputedStyle(document.documentElement).getPropertyValue(v).trim();
const NS='http://www.w3.org/2000/svg';
function S(tag,a,p){const e=document.createElementNS(NS,tag);for(const k in a)e.setAttribute(k,a[k]);if(p)p.appendChild(e);return e;}
function el(tag,cls,html,p){const e=document.createElement(tag);if(cls)e.className=cls;if(html!=null)e.innerHTML=html;if(p)p.appendChild(e);return e;}
function math(node){if(window.renderMathInElement)renderMathInElement(node,{delimiters:[{left:'\\(',right:'\\)',display:false},{left:'\\[',right:'\\]',display:true}],throwOnError:false});}
const CO={0:['1','0'],30:['√3/2','1/2'],45:['√2/2','√2/2'],60:['1/2','√3/2'],90:['0','1'],120:['−1/2','√3/2'],135:['−√2/2','√2/2'],150:['−√3/2','1/2'],180:['−1','0'],210:['−√3/2','−1/2'],225:['−√2/2','−√2/2'],240:['−1/2','−√3/2'],270:['0','−1'],300:['1/2','−√3/2'],315:['√2/2','−√2/2'],330:['√3/2','−1/2']};
const RADL={0:'0',30:'π/6',45:'π/4',60:'π/3',90:'π/2',120:'2π/3',135:'3π/4',150:'5π/6',180:'π',210:'7π/6',225:'5π/4',240:'4π/3',270:'3π/2',300:'5π/3',315:'7π/4',330:'11π/6'};
const Q=/*Q*/;
const AREAS=/*AREAS*/;
/*LABS*/
const LT='ABCDE',N=Q.length;
const SEC={1:[],2:[]};Q.forEach((q,i)=>SEC[q.sec].push(i));
const LIM={1:50*60,2:40*60};
const KEYS={hint:'clep-real-hint-v1',exam:'clep-real-exam-v1'};
const fresh=m=>({view:'q',sec:1,cur:0,a:{},mk:{},lk:{},rem:{1:LIM[1],2:LIM[2]},timer:m==='exam',hideT:false,s1done:false,done:false,started:false,auto:''});
function load(m){try{const x=JSON.parse(localStorage.getItem(KEYS[m])||'null');if(x&&x.a&&x.rem)return Object.assign(fresh(m),x);}catch(e){}return fresh(m);}
const DB={hint:load('hint'),exam:load('exam')};
let mode=null,st=null,onStart=true,pick=null,hintOn=false,last='';
function save(m){m=m||mode;if(m)try{localStorage.setItem(KEYS[m],JSON.stringify(DB[m]));}catch(e){}}
const isNum=q=>q.o==null;
function parseNum(s){s=String(s==null?'':s).trim().replace(/\u2212/g,'-').replace(/,/g,'').replace(/\s+/g,'');if(!s)return NaN;const f=s.match(/^(-?\d*\.?\d+)\/(-?\d*\.?\d+)$/);if(f)return +f[1]/+f[2];return /^-?\d*\.?\d+$/.test(s)?+s:NaN;}
function has(D,i){const v=D.a[i];if(v==null)return false;return isNum(Q[i])?String(v).trim()!=='':true;}
function given(D,m,i){return m==='hint'?!!(D.lk[i]&&has(D,i)):has(D,i);}
function isRight(D,m,i){if(!given(D,m,i))return false;const q=Q[i],v=D.a[i];if(isNum(q)){const x=parseNum(v);return isFinite(x)&&Math.abs(x-q.num)<=q.tol+1e-9;}return v===q.a;}
const score=(D,m,list)=>(list||Q.map((q,i)=>i)).filter(i=>isRight(D,m,i)).length;
const fmt=s=>{s=Math.max(0,Math.ceil(s));return Math.floor(s/60)+':'+String(s%60).padStart(2,'0');};
function ansText(i,v){const q=Q[i];if(v==null||(isNum(q)&&String(v).trim()===''))return 'no answer';return isNum(q)?String(v):LT[v]+'. '+q.o[v];}
function rightText(i){const q=Q[i];return isNum(q)?q.show:LT[q.a]+'. '+q.o[q.a];}
function stepHTML(t,i){return `<div class="step"><span class="sn">${i+1}</span><div>${t.t}${t.why?' <button class="how">How?</button><div class="whybox">'+t.why+'</div>':''}</div></div>`;}
function wireHow(root){root.querySelectorAll('.how').forEach(b=>{b.onclick=e=>{e.stopPropagation();const w=b.nextElementSibling;w.classList.toggle('show');b.textContent=w.classList.contains('show')?'Hide':'How?';};});}
const banner=q=>q.calc?'<div class="calc yes">Calculator: YES, use the graphing calculator on this one.</div>':(q.sec===1?'<div class="calc yes">Calculator: allowed, but you can do this one by hand.</div>':'<div class="calc no">Calculator: NO. Solve this one by hand.</div>');
function watch(q){const W=q.watch,box=$('wm');box.innerHTML='';
  el('div','lbl g','Watch me',box);el('div','sub','1. Read the story. 2. Play with the lab. 3. Follow the example one step at a time.',box);
  el('div','kid','<b>Think of it like this</b>'+q.kid,box);
  lab(box,q.lab);
  el('div','wprob','<span class="exl">Example</span>'+W.prob,box);
  const sw=el('div','',W.steps.map((t,i)=>`<div class="step${i>0?' hide':''}"><span class="sn">${i+1}</span><div><div class="say">${t.say}</div>${t.m?'<div class="sm">'+t.m+'</div>':''}</div></div>`).join(''),box);
  const an=el('div','wans','Answer: '+W.ans,box);an.style.display='none';
  const bb=el('div','btns','',box);const nb=el('button','btn main','Next step',bb),ab=el('button','btn','Show all steps',bb);
  let n=1;const rows=[...sw.querySelectorAll('.step')];const up=()=>{rows.forEach((r,i)=>r.classList.toggle('hide',i>=n));an.style.display=n>=rows.length?'':'none';nb.style.display=ab.style.display=n>=rows.length?'none':'';};
  nb.onclick=()=>{n++;up();};ab.onclick=()=>{n=rows.length;up();};up();
  el('div','key','<b class="t">Formula to remember</b>'+q.key,box);el('div','easy','<b>The easy way:</b> '+q.easy,box);
  math(box);}
function show(id,on){$(id).classList.toggle('hidden',!on);}
function top(){window.scrollTo({top:0});}
// ---------- start screen ----------
function status(m){const D=DB[m];const n=Q.filter((q,i)=>given(D,m,i)).length;
  if(D.done)return `Finished. Score: ${score(D,m)} out of ${N}.`;
  if(!D.started)return 'Not started.';
  return `In progress: Section ${D.sec} of 2, ${n} of ${N} answered`+(D.timer?`, ${fmt(D.rem[D.sec])} left in this section.`:'.');}
function renderStart(){$('statH').textContent=status('hint');$('statE').textContent=status('exam');
  $('hintTimer').checked=!!DB.hint.timer;$('hintTimer').disabled=DB.hint.done;
  $('goH').textContent=DB.hint.done?'See Hint mode results':DB.hint.started?'Continue Hint mode':'Start Hint mode';
  $('goE').textContent=DB.exam.done?'See Exam mode results':DB.exam.started?'Continue Exam mode':'Start Exam mode';}
function enter(m){mode=m;st=DB[m];onStart=false;st.started=true;last='';pick=null;hintOn=false;save();render();top();}
// ---------- question screen ----------
function renderQ(){const i=st.cur,q=Q[i],sec=q.sec,list=SEC[sec],k=list.indexOf(i);
  const fb=st.done||(mode==='hint'&&!!st.lk[i]);const help=st.done||mode==='hint';
  $('mchip').textContent=mode==='hint'?'Hint mode':'Exam mode';
  $('secl').textContent=st.done?'Review, Section '+sec:'Section '+sec+' of 2';
  $('qofn').textContent='Question '+(k+1)+' of '+list.length;
  $('calcInfo').innerHTML=sec===1?'<span class="badge">Calculator allowed</span> <a href="https://www.desmos.com/calculator" target="_blank" rel="noopener">Open graphing calculator (Desmos) in a new tab</a>':'<span class="badge no">No calculator in Section 2</span>';
  const mk=$('mark');mk.classList.toggle('hidden',st.done);mk.classList.toggle('marked',!!st.mk[i]);mk.querySelector('span').textContent=st.mk[i]?'Marked for review':'Mark for review';mk.setAttribute('aria-pressed',st.mk[i]?'true':'false');
  $('toReview').textContent=st.done?'Back to results':'Review';
  const un=$('upnote');un.classList.toggle('hidden',!st.auto||st.done);un.textContent=st.auto||'';
  $('grid').classList.toggle('solo',!help);$('wm').classList.toggle('hidden',!help);
  const key=mode+':'+i+':'+help;if(key!==last){last=key;pick=null;hintOn=false;if(help)watch(q);else $('wm').innerHTML='';}
  $('qnum').innerHTML=`Question ${k+1}`+(help?`<span class="qtag">${q.topic}</span>`:'')+(isNum(q)?'<span class="qtag">Type your answer</span>':'');
  const qt=$('qtext');qt.innerHTML=(help?banner(q):'')+q.q;math(qt);
  const O=$('opts');O.innerHTML='';const v=st.a[i];
  if(isNum(q)){const w=el('div','numin','',O);const lb=el('label','','Your answer:',w);const inp=el('input','','',w);inp.id='numIn';lb.htmlFor='numIn';inp.type='text';inp.inputMode='decimal';inp.autocomplete='off';inp.setAttribute('aria-label','Your answer');
    if(fb){inp.value=v==null?'':v;inp.disabled=true;inp.classList.add(isRight(st,mode,i)?'right':'wrong');}
    else{inp.value=mode==='exam'?(v||''):(pick||'');inp.oninput=()=>{if(mode==='exam'){st.a[i]=inp.value;save();noteQ();}else{pick=inp.value;noteQ();}};
      inp.onkeydown=e=>{if(e.key==='Enter'&&mode==='hint'&&isFinite(parseNum(pick)))lockIt();};}
    el('span','tip','Type a number like 2.5, -3 or 10/3.',w);}
  else q.o.forEach((t,j)=>{let cls;if(fb)cls=(j===q.a?' right':j===v?' wrong':'')+' locked';else cls=(mode==='exam'?v===j:pick===j)?' sel':'';
    const b=el('button','opt'+cls,`<span class="lt">${LT[j]}</span><span>${t}</span>`,O);b.setAttribute('aria-pressed',(mode==='exam'?v===j:pick===j)?'true':'false');
    b.onclick=()=>{if(fb)return;if(mode==='exam'){st.a[i]=j;save();renderQ();}else{pick=j;renderQ();}};});
  math(O);
  $('actions').classList.toggle('hidden',!(mode==='hint'&&!fb));
  noteQ();
  const h=$('hint');h.innerHTML='<b>Hint.</b> '+q.h;math(h);h.style.display=mode==='hint'&&hintOn&&!fb?'block':'none';$('hintBtn').textContent=hintOn?'Hide hint':'Show hint';
  const ex=$('exp');ex.innerHTML='';
  if(fb){const ok=isRight(st,mode,i),gv=given(st,mode,i);const box=el('div','exp'+(ok?'':' bad'),'',ex);
    el('div','res',!gv?'Not answered. The answer is '+rightText(i)+'.':ok?'Correct! Your answer: '+ansText(i,v)+'.':'Not quite. Your answer: '+ansText(i,v)+'. The answer is '+rightText(i)+'.',box);
    el('div','tip','Here is how to solve this question. Press How? on any step.',box);el('div','',q.steps.map(stepHTML).join(''),box);math(box);wireHow(box);}
  const idx=st.done?Q.map((x,j)=>j):list,pos=idx.indexOf(i);
  $('prev').disabled=pos===0;
  $('next').innerHTML=pos===idx.length-1?(st.done?'Back to results':'Go to Review &rarr;'):'Next &rarr;';
  drawClock();}
function noteQ(){const i=st.cur,q=Q[i],ln=$('locknote');const fb=st.done||(mode==='hint'&&!!st.lk[i]);
  if(fb){ln.textContent='';return;}
  if(mode==='hint'){const okp=isNum(q)?isFinite(parseNum(pick)):pick!=null;$('lock').disabled=!okp;
    ln.textContent=!okp?(isNum(q)&&pick?'That is not a number yet.':'Answer first. After you lock it, it cannot be changed.'):'Press Lock in my answer when you are sure.';}
  else{const v=st.a[i];ln.textContent=has(st,i)?(isNum(q)&&!isFinite(parseNum(v))?'That is not a number yet. Type a number like 2.5 or 10/3.':'Answer saved. You can change it until this section ends.'):'Not answered yet. There is no penalty for guessing.';}}
function lockIt(){const i=st.cur;if(st.lk[i])return;const q=Q[i];if(isNum(q)?!isFinite(parseNum(pick)):pick==null)return;st.a[i]=isNum(q)?String(pick).trim():pick;st.lk[i]=true;pick=null;save();renderQ();}
// ---------- timer ----------
function drawClock(){const c=$('clock'),t=$('tog');if(!st)return;
  if(st.done){c.textContent='Done';c.classList.remove('low');t.classList.add('hidden');return;}
  if(!st.timer){c.textContent='Timer off';c.classList.remove('low');t.classList.add('hidden');return;}
  t.classList.remove('hidden');const r=st.rem[st.sec];
  if(st.hideT){c.textContent='Time hidden';t.textContent='Show time';c.classList.remove('low');}
  else{c.textContent=r<=0?'Time is up':fmt(r);t.textContent='Hide time';c.classList.toggle('low',r<300);}
  c.setAttribute('aria-label','Time remaining in this section');}
let lastT=Date.now();
setInterval(()=>{const now=Date.now(),dt=(now-lastT)/1000;lastT=now;
  if(onStart||!st||st.done||!st.timer||!(st.view==='q'||st.view==='review'))return;
  st.rem[st.sec]=Math.max(0,st.rem[st.sec]-dt);save();
  if(st.rem[st.sec]<=0&&mode==='exam'){if(st.sec===1)endS1(true);else submit(true);return;}
  drawClock();const rc=$('rclock');if(rc)rc.textContent=st.hideT?'Time hidden':fmt(st.rem[st.sec]);},1000);
// ---------- review screen ----------
function renderReview(){const R=$('review');R.innerHTML='';const sec=st.sec,list=SEC[sec];
  el('div','ptitle',`Review: Section ${sec} of 2`,R);
  const nA=list.filter(i=>given(st,mode,i)).length,nM=list.filter(i=>st.mk[i]).length;
  el('div','legend',`<span>Answered: ${nA}</span><span>Not answered: ${list.length-nA}</span><span>Marked for review: ${nM}</span>`+(st.timer?`<span>Time left: <span id="rclock">${st.hideT?'Time hidden':fmt(st.rem[sec])}</span></span>`:''),R);
  el('p','tip','Tap a question to go to it.'+(mode==='hint'?' In Hint mode a question counts as answered once you lock it.':''),R);
  const g=el('div','rvgrid','',R);
  list.forEach((i,k)=>{const a=given(st,mode,i);const b=el('button','rv '+(a?'ans':'un')+(st.mk[i]?' mk':''),`<b>Question ${k+1}</b><span>${a?'Answered':'Not answered'}</span>${st.mk[i]?'<em class="mkt flag"><i></i> Marked</em>':''}`,g);
    b.onclick=()=>{st.cur=i;st.view='q';save();render();top();};});
  const bb=el('div','btns','',R);const back=el('button','btn','Return to the question',bb);back.onclick=()=>{st.view='q';save();render();top();};
  if(sec===1){const e=el('button','btn main','End Section 1 and go to Section 2',bb);e.id='endS1';e.onclick=()=>endS1(false);
    el('p','tip','When Section 1 ends you cannot come back to it, just like the real test.',R);}
  else{const e=el('button','btn main','Submit the exam',bb);e.id='submitBtn';e.onclick=()=>submit(false);}}
function endS1(auto){const left=SEC[1].filter(i=>!given(st,mode,i)).length;
  if(!auto&&!confirm('End Section 1? You will NOT be able to go back to Section 1.'+(left?` You have ${left} unanswered question${left>1?'s':''}.`:'')))return;
  st.s1done=true;st.sec=2;st.cur=SEC[2][0];st.view='between';st.auto=auto?'Time ran out for Section 1, so it ended on its own.':'';save();render();top();}
function submit(auto){const left=SEC[2].filter(i=>!given(st,mode,i)).length;
  if(!auto&&!confirm('Submit the exam? You cannot change any answer after this.'+(left?` You have ${left} unanswered question${left>1?'s':''} in Section 2.`:'')))return;
  st.done=true;st.view='result';st.auto=auto?'Time ran out for Section 2, so the exam was submitted on its own.':'';save();last='';render();top();}
function renderBetween(){const B=$('between');B.innerHTML='';
  el('div','ptitle','Section 1 is finished',B);if(st.auto)el('div','note',st.auto,B);
  el('p','','Section 1 is now locked. You cannot go back to it.',B);
  el('p','','<b>Section 2:</b> 23 questions, '+(st.timer?fmt(st.rem[2]).replace(/:00$/,'')+' minutes':'no time limit (timer off)')+', <b>no calculator</b>. Close the calculator tab now.',B);
  const b=el('button','btn main','Start Section 2',el('div','btns','',B));b.id='startS2';b.onclick=()=>{st.view='q';st.auto='';save();render();top();};}
// ---------- results ----------
function renderResult(){const R=$('result');R.innerHTML='';const sc=score(st,mode);
  el('div','ptitle',(mode==='hint'?'Hint mode':'Exam mode')+' results',R);if(st.auto)el('div','note',st.auto,R);
  el('div','big',`${sc} out of ${N} right`,R);
  el('p','',`Section 1: <b>${score(st,mode,SEC[1])} of ${SEC[1].length}</b>. Section 2: <b>${score(st,mode,SEC[2])} of ${SEC[2].length}</b>.`,R);
  const est=Math.max(20,Math.min(80,Math.round(20+60*sc/N)));const lo=Math.max(20,est-4),hi=Math.min(80,est+4);
  el('div','est',`<b>Scaled score: about ${lo} to ${hi}. This is a rough estimate, not official.</b> CLEP scores run from 20 to 80 and 50 is the usual passing score. College Board does not publish how raw scores turn into scaled scores, so this is only a guide.`,R);
  el('div','lbl b','By topic',R);
  const t=el('table','atab','<tr><th>Content area</th><th>Right</th><th></th></tr>',R);
  Object.keys(AREAS).forEach(k=>{const L=Q.map((q,i)=>i).filter(i=>Q[i].area===k);if(!L.length)return;const r=score(st,mode,L);
    el('tr','',`<td>${AREAS[k]}</td><td class="n">${r} of ${L.length}</td><td><div class="meter"><i style="width:${Math.round(100*r/L.length)}%"></i></div></td>`,t);});
  const miss=Q.map((q,i)=>i).filter(i=>!isRight(st,mode,i));
  if(miss.length){const tp=[...new Set(miss.map(i=>Q[i].topic))];el('p','','<b>Practise these tonight:</b> '+tp.join('; ')+'.',R);}
  el('p','tip','Every question is below with your answer, the right answer and the How? steps. Open any question to see Watch me, the story and the lab.',R);
  [1,2].forEach(sec=>{el('div','lbl b',`Section ${sec} ${sec===1?'(calculator)':'(no calculator)'}`,R);
    SEC[sec].forEach((i,k)=>{const q=Q[i],ok=isRight(st,mode,i);const b=el('div','rq '+(ok?'good':'bad'),'',R);
      el('div','rh',`Question ${k+1} ${ok?'<span style="color:var(--pos)">right</span>':'<span style="color:var(--neg)">'+(given(st,mode,i)?'wrong':'not answered')+'</span>'} <span class="qtag">${q.topic}</span>`,b);
      el('div','prob',q.q,b);
      el('div','ra',`Your answer: <b style="color:var(--${ok?'pos':'neg'})">${given(st,mode,i)?ansText(i,st.a[i]):'no answer'}</b>`,b);
      el('div','ra',`Correct answer: <b style="color:var(--pos)">${rightText(i)}</b>`,b);
      el('div','',q.steps.map(stepHTML).join(''),b);
      const go=el('button','btn','Open with Watch me',el('div','btns','',b));go.onclick=()=>{st.cur=i;st.view='q';save();last='';render();top();};
      math(b);wireHow(b);});});
  const bb=el('div','btns','',R);const rs=el('button','btn','Start this mode over',bb);rs.onclick=()=>resetMode(mode);}
// ---------- main ----------
function render(){const v=onStart?'start':st.view;
  ['start','exam','review','between','result'].forEach(id=>show(id,(id==='exam'?'q':id)===v));
  if(v==='start')return renderStart();
  if(v==='q')return renderQ();
  if(v==='review')return renderReview();
  if(v==='between')return renderBetween();
  if(v==='result')return renderResult();}
function resetMode(m){if(!confirm('Start '+(m==='hint'?'Hint':'Exam')+' mode over? This clears every answer in this mode on this device.'))return;
  const keepT=m==='hint'?DB.hint.timer:true;DB[m]=fresh(m);DB[m].timer=keepT;save(m);if(mode===m){st=DB[m];onStart=true;mode=null;st=null;}last='';render();top();}
const move=k=>{const idx=st.done?Q.map((x,j)=>j):SEC[Q[st.cur].sec];const p=idx.indexOf(st.cur)+k;
  if(p<0)return;if(p>=idx.length){st.view=st.done?'result':'review';save();render();top();return;}
  st.cur=idx[p];save();render();top();};
$('prev').onclick=()=>move(-1);$('next').onclick=()=>move(1);
$('lock').onclick=lockIt;
$('hintBtn').onclick=()=>{hintOn=!hintOn;renderQ();};
$('mark').onclick=()=>{const i=st.cur;if(st.mk[i])delete st.mk[i];else st.mk[i]=true;save();renderQ();};
$('toReview').onclick=()=>{st.view=st.done?'result':'review';save();render();top();};
$('tog').onclick=()=>{st.hideT=!st.hideT;save();drawClock();};
$('goH').onclick=()=>enter('hint');$('goE').onclick=()=>enter('exam');
$('resetH').onclick=()=>resetMode('hint');$('resetE').onclick=()=>resetMode('exam');
$('hintTimer').onchange=e=>{DB.hint.timer=e.target.checked;save('hint');renderStart();};
$('goStart').onclick=()=>{onStart=true;if(mode)save();mode=null;st=null;render();top();};
render();
});
</script>
</body>
</html>
"""


def fix(x):
    if isinstance(x, str):
        return re.sub(r'\\\((.*?)\\\)', lambda mm: '\\(' + mm.group(1).replace('<', ' \\lt ').replace('>', ' \\gt ') + '\\)', x, flags=re.S)
    if isinstance(x, list): return [fix(v) for v in x]
    if isinstance(x, dict): return {k: fix(v) for k, v in x.items()}
    return x
def big(t): return re.sub(r'(?<!d)\\frac', r'\\dfrac', t)


Q = []
for q in QS:
    q = dict(q)
    q['watch'] = dict(q['watch'])
    yes = q['calc']
    q['watch']['prob'] = ('<span class="calcs yes">calculator OK</span>' if yes else '<span class="calcs no">no calculator</span>') + q['watch']['prob']
    q = fix(q)
    q['q'] = big(q['q'])
    if q['o'] is not None: q['o'] = [big(t) for t in q['o']]
    q['watch']['prob'] = big(q['watch']['prob'])
    for s_ in q['watch']['steps']: s_['m'] = big(s_['m'])
    Q.append(q)

s = head + CSS + BODY
s = s.replace('/*Q*/', json.dumps(Q, ensure_ascii=False).replace('</', '<\\/'))
s = s.replace('/*AREAS*/', json.dumps(AREAS))
s = s.replace('/*LABS*/', open('labs_clep.js').read())
assert '\u2014' not in s, 'em-dash found at ' + s[s.index('\u2014') - 80:s.index('\u2014') + 20]
open('real_exam.html', 'w').write(s)
print('wrote real_exam.html', len(s))
cnt = {}
for q in QS: cnt[q['area']] = cnt.get(q['area'], 0) + 1
print('areas', cnt, 'numeric entry', [q['n'] for q in QS if q['o'] is None])
for sec in (1, 2):
    L = [q for q in QS if q['sec'] == sec]
    print('Section', sec, ' '.join(f"{k + 1}:{q['show'] if q['o'] is None else 'ABCDE'[q['a']]}" for k, q in enumerate(L)))
