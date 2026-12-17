"""Builds final.html: final-day CLEP Precalculus practice.
Part 1 (12 questions) with hints, Part 2 (12 questions) in exam mode.
Questions and numeric answer checks live in final_qs.py."""
import json, re, importlib.util

_sp = importlib.util.spec_from_file_location('final_qs', 'final_qs.py'); F = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(F)
QS = F.QS
assert len(QS) == 36

src = open('checkup_src.html').read().replace('/*BASE*/', open('base.css').read())
head = src[:src.index('</style>')]
head = head.replace('<title>Trig Test Practice</title>', '<title>CLEP Precalculus Final Practice</title>')
head = re.sub(r'<meta name="description" content="[^"]*">', '<meta name="description" content="Final-day CLEP Precalculus practice: 12 questions with hints, then two sets of 12 in exam mode with a timer.">', head)
assert 'CLEP Precalculus Final Practice' in head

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
.calc{display:block;font-size:15px;font-weight:800;letter-spacing:.02em;border-radius:10px;padding:8px 12px;margin:2px 0 10px;border:2px solid}
.calc.yes{color:var(--pos);background:color-mix(in oklab,var(--pos) 10%,var(--card));border-color:var(--pos)}
.calc.no{color:var(--neg);background:color-mix(in oklab,var(--neg) 9%,var(--card));border-color:var(--neg)}
.calcs{display:inline-block;font-size:12px;font-weight:800;border-radius:6px;padding:0 8px;margin-right:8px;vertical-align:2px;border:1.5px solid}
.calcs.yes{color:var(--pos);border-color:var(--pos)}.calcs.no{color:var(--neg);border-color:var(--neg)}
.say{font-size:15.5px;line-height:1.55}.sm{margin-top:4px;font-size:16.5px}
.grid.solo{grid-template-columns:1fr;max-width:760px}
.startgrid{display:grid;grid-template-columns:repeat(3,1fr);gap:16px;margin:14px 0}
@media (max-width:900px){.startgrid{grid-template-columns:1fr}}
.pick{display:block;text-align:left;border:2px solid var(--line);background:var(--paper);border-radius:14px;padding:18px 20px;cursor:pointer;color:var(--ink);font:inherit;transition:border-color .15s ease-out,transform .15s ease-out}
.pick:hover{border-color:var(--force);transform:translateY(-2px)}.pick:active{transform:scale(.98)}
.pick b{display:block;font-size:21px;margin-bottom:6px}.pick span{display:block;color:var(--muted);font-size:15px;line-height:1.55}
.pick.p2 b,.pick.p3 b{color:var(--neg)}.pick.p1 b{color:var(--pos)}
.ptitle{font-size:22px;font-weight:800;margin:0 0 6px}
.timer{display:flex;flex-wrap:wrap;gap:6px 16px;align-items:baseline;background:var(--soft);border-radius:12px;padding:10px 14px;margin:0 0 10px;font-size:15px}
.timer .clk{font-size:24px;font-weight:800;font-variant-numeric:tabular-nums}
.timer .late{color:var(--neg);font-weight:800}.timer .good{color:var(--pos);font-weight:800}
.subrow{display:flex;flex-wrap:wrap;gap:10px;align-items:center;margin-top:14px}
.rq{border:1.5px solid var(--line);border-radius:12px;padding:12px 14px;margin:12px 0;background:var(--paper)}
.rq .rh{font-weight:800;margin-bottom:6px}.rq .ra{margin:6px 0}
.big{font-size:30px;font-weight:800;margin:4px 0 8px}
.hidden{display:none!important}
"""

BODY = r"""</style>
</head>
<body>
<div class="wrap">
  <div class="head">
    <h1>CLEP Precalculus: Final Practice</h1>
    <p>36 new questions in three parts. <b>Part 1</b> keeps every helper open. <b>Parts 2 and 3</b> are like the real test: no hints and a timer.</p>
    <div class="secnav"><button class="btn" id="goStart">Start screen</button><button class="btn" id="go1">Part 1: with hints</button><button class="btn" id="go2">Part 2: exam mode</button><button class="btn" id="go3">Part 3: exam mode, set 2</button></div>
  </div>
  <div class="card" id="start">
    <div class="ptitle">Pick a part</div>
    <div class="startgrid">
      <button class="pick p1" id="s1"><b>Part 1: with hints</b><span>12 questions. The story, the lab and a Watch me example are open before you answer. Lock your answer, then read the steps.</span></button>
      <button class="pick p2" id="s2"><b>Part 2: exam mode, no hints</b><span>12 questions with a timer. The real CLEP gives you about 1.5 to 2 minutes per question. Story, lab, Watch me and How? open after you submit.</span></button>
      <button class="pick p3" id="s3"><b>Part 3: exam mode, set 2</b><span>12 more new questions, same rules as Part 2: timer on, no hints until you submit. Same topics, new numbers.</span></button>
    </div>
    <p class="tip" style="font-size:15px">Tonight you can redo every part on your own: press <b>Clear my answers and start over</b> at the bottom of the page.</p>
    <div id="sumbox"></div>
  </div>
  <div class="card hidden" id="quiz">
    <div class="ptitle" id="ptitle"></div>
    <div class="timer hidden" id="timer"></div>
    <div class="qtop"><div class="dots" id="dots"></div><span class="score" id="score"></span></div>
    <div class="grid" id="grid">
      <div class="col wm" id="wm"></div>
      <div class="col yt">
        <div class="lbl b">Your turn</div>
        <div class="qnum" id="qnum"></div>
        <div class="prob" id="qtext"></div>
        <div id="opts"></div>
        <div class="btns" id="actions"><button class="btn main" id="lock" disabled>Lock in my answer</button><button class="btn" id="hintBtn">Show a hint</button></div>
        <div class="tip" id="locknote"></div>
        <div class="hint" id="hint"></div>
        <div id="exp"></div>
      </div>
    </div>
    <div class="navrow"><button class="btn" id="prev">&larr; Previous</button><button class="btn" id="next">Next &rarr;</button></div>
    <div class="subrow hidden" id="subrow"><button class="btn main" id="submit">Submit Part 2</button><span class="tip" id="subnote"></span></div>
  </div>
  <div class="card hidden" id="report"></div>
  <div class="foot"><button class="btn" id="reset">Clear my answers and start over</button><span>Answers are saved on this device only.</span></div>
</div>
<script>
window.addEventListener('DOMContentLoaded',()=>{
const $=id=>document.getElementById(id);
const css=v=>getComputedStyle(document.documentElement).getPropertyValue(v).trim();
const NS='http://www.w3.org/2000/svg';
function S(tag,a,p){const e=document.createElementNS(NS,tag);for(const k in a)e.setAttribute(k,a[k]);if(p)p.appendChild(e);return e;}
function el(tag,cls,html,p){const e=document.createElement(tag);if(cls)e.className=cls;if(html!=null)e.innerHTML=html;if(p)p.appendChild(e);return e;}
function math(node){if(window.renderMathInElement)renderMathInElement(node,{delimiters:[{left:'\\(',right:'\\)',display:false},{left:'\\[',right:'\\]',display:true}],throwOnError:false});}
const CO={};
const Q=/*Q*/;
/*LABS*/
const LT='ABCDE';
const PQ={1:Q.filter(q=>q.part===1),2:Q.filter(q=>q.part===2),3:Q.filter(q=>q.part===3)};
const KEY='clep-final-v1';
const fresh=()=>({view:'start',c:{1:0,2:0,3:0},a:{1:{},2:{},3:{}},sub:false,t0:null,t1:null,p3:{sub:false,t0:null,t1:null}});
let st=fresh();
try{const x=JSON.parse(localStorage.getItem(KEY)||'null');if(x&&x.a&&x.c){st=Object.assign(fresh(),x);st.a=Object.assign({1:{},2:{},3:{}},x.a);st.c=Object.assign({1:0,2:0,3:0},x.c);if(!st.p3||typeof st.p3!=='object')st.p3={sub:false,t0:null,t1:null};if(!['start','p1','p2','p3'].includes(st.view))st.view='start';}}catch(e){}
const save=()=>{try{localStorage.setItem(KEY,JSON.stringify(st));}catch(e){}};
const EX=p=>p===3?st.p3:st;
const PN={1:'Part 1: with hints',2:'Part 2: exam mode',3:'Part 3: exam mode, set 2'};
let pick=null,hintOn=false,last='';
function stepHTML(t,i){return `<div class="step"><span class="sn">${i+1}</span><div>${t.t}${t.why?' <button class="how">How?</button><div class="whybox">'+t.why+'</div>':''}</div></div>`;}
function wireHow(root){root.querySelectorAll('.how').forEach(b=>{b.onclick=e=>{e.stopPropagation();const w=b.nextElementSibling;w.classList.toggle('show');b.textContent=w.classList.contains('show')?'Hide':'How?';};});}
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
const right=p=>PQ[p].filter((q,j)=>st.a[p][j]===q.a).length;
const answered=p=>Object.keys(st.a[p]).length;
const fmt=s=>Math.floor(s/60)+':'+String(Math.floor(s%60)).padStart(2,'0');
const curP=()=>st.view==='p1'?1:st.view==='p2'?2:st.view==='p3'?3:0;
function tick(){const tb=$('timer');const p=curP();if(p<2||!EX(p).t0){tb.classList.add('hidden');return;}tb.classList.remove('hidden');const E=EX(p);
  const end=E.sub?E.t1:Date.now();const s=Math.max(0,(end-E.t0)/1000);const n=answered(p);
  const lo=Math.floor(s/120)+1,hi=Math.floor(s/90)+1;const tgt=Math.min(12,lo)===Math.min(12,hi)?'question '+Math.min(12,lo):'question '+Math.min(12,lo)+' to '+Math.min(12,hi);
  const pace=n?s/n/60:0;
  tb.innerHTML=E.sub?`<span>Time used</span><span class="clk">${fmt(s)}</span><span>for 12 questions. Target was 18:00 to 24:00 (1.5 to 2 min each). ${s<=24*60?'<span class="good">On pace for the real test.</span>':'<span class="late">Slower than the real test: practise speed tonight.</span>'}</span>`
   :`<span>Time</span><span class="clk">${fmt(s)}</span><span>Target: 1.5 to 2 min per question, 18 to 24 min for all 12. By now aim to be on ${tgt}.</span><span>${n} answered${n?', '+pace.toFixed(1)+' min each so far':''}${s>24*60?' <span class="late">Past 24 min: guess, then move on.</span>':''}</span>`;}
setInterval(tick,1000);
function setView(v){st.view=v;const p=curP();if(p>=2&&!EX(p).t0){EX(p).t0=Date.now();}save();last='';render();window.scrollTo({top:0});}
function exSum(p){const E=EX(p);return E.sub?right(p)+' right out of 12 (submitted).':E.t0?answered(p)+' of 12 answered, not submitted yet.':'not started.';}
function summary(){const b=$('sumbox');const p1=answered(1),r1=right(1);
  b.innerHTML=`<p><b>Part 1:</b> ${p1?r1+' right out of '+p1+' answered.':'not started.'} <b>Part 2:</b> ${exSum(2)} <b>Part 3:</b> ${exSum(3)}</p>`;}
function render(){
  const p=curP();
  $('start').classList.toggle('hidden',p!==0);$('quiz').classList.toggle('hidden',p===0);
  const showRep=p>=2&&EX(p).sub;$('report').classList.toggle('hidden',!showRep);if(!showRep)$('report').innerHTML='';
  if(p===0){summary();tick();return;}
  const L=PQ[p],i=st.c[p],q=L[i],v=st.a[p][i];
  const E=p>=2?EX(p):null;
  const exam=p>=2&&!E.sub;
  const done=p===1?v!=null:E.sub;
  $('ptitle').textContent=p===1?'Part 1: with hints':(E.sub?PN[p]+', review':PN[p]+', no hints');
  tick();
  const d=$('dots');d.innerHTML='';L.forEach((qq,j)=>{const a=st.a[p][j];let c='dot'+(j===i?' cur':'');if(a!=null){if(!exam)c+=a===qq.a?' ok':' bad';else c+=' ok';}const b=el('button',c,String(j+1),d);b.setAttribute('aria-label','Question '+(j+1));b.onclick=()=>{st.c[p]=j;save();render();};});
  $('score').textContent=p===1?`${right(1)} right out of ${answered(1)} answered (12 questions)`:E.sub?`Score: ${right(p)} out of 12`:`${answered(p)} of 12 answered`;
  $('grid').classList.toggle('solo',exam);$('wm').classList.toggle('hidden',exam);
  const key=p+':'+i+':'+exam;if(key!==last){last=key;pick=null;hintOn=false;if(exam)$('wm').innerHTML='';else watch(q);}
  $('qnum').innerHTML=`Question ${i+1} of 12`+(exam?'':`<span class="qtag">${q.topic}</span>`);
  const qt=$('qtext');qt.innerHTML=q.q;math(qt);
  const O=$('opts');O.innerHTML='';
  q.o.forEach((t,j)=>{let cls;if(done)cls=(j===q.a?' right':j===v?' wrong':'')+' locked';else if(p===1)cls=pick===j?' sel':'';else cls=v===j?' sel':'';
    const b=el('button','opt'+cls,`<span class="lt">${LT[j]}</span><span>${t}</span>`,O);b.setAttribute('aria-pressed',(p===1?pick===j:v===j)?'true':'false');
    b.onclick=()=>{if(done)return;if(p===1){pick=j;render();}else{st.a[p][i]=j;save();render();}};});
  math(O);
  const ac=$('actions'),ln=$('locknote');
  if(p===1){ac.classList.toggle('hidden',done);ln.classList.toggle('hidden',done);$('hintBtn').classList.remove('hidden');$('lock').classList.remove('hidden');$('lock').disabled=pick==null;
    ln.textContent=pick==null?'Pick one answer first. After you lock it, it cannot be changed.':'You picked '+LT[pick]+'. Press Lock in my answer when you are sure.';}
  else{ac.classList.add('hidden');ln.classList.toggle('hidden',E.sub);ln.textContent=v==null?`Tap an answer. You can change it until you submit Part ${p}.`:'Saved: you picked '+LT[v]+'. You can change it until you submit.';}
  const h=$('hint');h.innerHTML='<b>Hint.</b> '+q.h;math(h);h.style.display=p===1&&hintOn&&!done?'block':'none';$('hintBtn').textContent=hintOn?'Hide the hint':'Show a hint';
  const ex=$('exp');ex.innerHTML='';
  if(done){const ok=v===q.a;const box=el('div','exp'+(ok?'':' bad'),'',ex);
    el('div','res',v==null?'Not answered. The answer is '+LT[q.a]+'.':ok?'Correct! You picked '+LT[v]+'.':'Not quite. You picked '+LT[v]+', the answer is '+LT[q.a]+'.',box);
    el('div','tip','Here is how to solve YOUR question. Press How? on any step.',box);el('div','',q.steps.map(stepHTML).join(''),box);math(box);wireHow(box);}
  $('subrow').classList.toggle('hidden',!exam);$('submit').textContent='Submit Part '+p;
  if(exam){const n=answered(p);$('subnote').textContent=n<12?`${12-n} not answered yet.`:'All 12 answered. Check your work, then submit.';}
  if(p===1&&answered(1)===12&&done){el('div','tip','<b>Part 1 done: '+right(1)+' out of 12.</b> When you are ready, go to Part 2 (exam mode).',ex).style.marginTop='12px';}
  if(p>=2&&E.sub)report(p);
}
function report(p){const R=$('report');R.innerHTML='';const sc=right(p);const E=EX(p);
  el('div','ptitle',`Part ${p} results`,R);el('div','big',`${sc} out of 12 right`,R);
  const s=(E.t1-E.t0)/1000;el('p','',`Time used: <b>${fmt(s)}</b> (target 18:00 to 24:00). Watch me, the story and the lab are now open on every question above: tap a number to review it.`+(p===2&&!st.p3.sub?' <b>Ready for more? Try Part 3: exam mode, set 2.</b>':''),R);
  const wrong=PQ[p].map((q,j)=>[q,j]).filter(([q,j])=>st.a[p][j]!==q.a);
  if(!wrong.length){el('p','','<b>Every answer is right. Great work.</b>',R);return;}
  el('div','lbl b','Questions to review ('+wrong.length+')',R);
  wrong.forEach(([q,j])=>{const v=st.a[p][j];const b=el('div','rq','',R);
    el('div','rh',`Question ${j+1} <span class="qtag">${q.topic}</span>`,b);el('div','prob',q.q,b);
    el('div','ra',`Your answer: <b style="color:var(--neg)">${v==null?'none':LT[v]+'. '+q.o[v]}</b>`,b);
    el('div','ra',`Correct answer: <b style="color:var(--pos)">${LT[q.a]}. ${q.o[q.a]}</b>`,b);
    el('div','',q.steps.map(stepHTML).join(''),b);
    const go=el('button','btn','Open this question with Watch me',el('div','btns','',b));go.onclick=()=>{st.c[p]=j;save();render();window.scrollTo({top:$('quiz').offsetTop-10});};
    math(b);wireHow(b);});}
$('lock').onclick=()=>{if(pick==null||st.a[1][st.c[1]]!=null)return;st.a[1][st.c[1]]=pick;pick=null;save();render();};
$('hintBtn').onclick=()=>{hintOn=!hintOn;render();};
const go=k=>{const p=curP();st.c[p]=(st.c[p]+k+12)%12;save();render();window.scrollTo({top:$('quiz').offsetTop-10});};
$('prev').onclick=()=>go(-1);$('next').onclick=()=>go(1);
$('submit').onclick=()=>{const p=curP();const n=answered(p);if(n<12&&!confirm(`You left ${12-n} question${12-n>1?'s':''} blank. Submit Part ${p} anyway?`))return;const E=EX(p);E.sub=true;E.t1=Date.now();st.c[p]=0;save();last='';render();$('report').scrollIntoView({behavior:'smooth'});};
$('s1').onclick=$('go1').onclick=()=>setView('p1');$('s2').onclick=$('go2').onclick=()=>setView('p2');$('s3').onclick=$('go3').onclick=()=>setView('p3');$('goStart').onclick=()=>setView('start');
$('reset').onclick=()=>{if(!confirm('Clear every answer in Part 1, Part 2 and Part 3 on this device and start over?'))return;st=fresh();save();last='';pick=null;render();window.scrollTo({top:0});};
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
    yes = q['calc']
    q['q'] = ('<div class="calc yes">CALCULATOR: YES. You may use the calculator on this question.</div>' if yes else '<div class="calc no">CALCULATOR: NO. Solve this one by hand, no calculator.</div>') + q['q']
    q['watch'] = dict(q['watch'])
    q['watch']['prob'] = ('<span class="calcs yes">calculator OK</span>' if yes else '<span class="calcs no">no calculator</span>') + q['watch']['prob']
    q = fix(q)
    q['q'] = big(q['q']); q['o'] = [big(t) for t in q['o']]; q['watch']['prob'] = big(q['watch']['prob'])
    for s_ in q['watch']['steps']: s_['m'] = big(s_['m'])
    Q.append(q)

s = head + CSS + BODY
s = s.replace('/*Q*/', json.dumps(Q, ensure_ascii=False).replace('</', '<\\/'))
s = s.replace('/*LABS*/', open('labs_clep.js').read())
assert '\u2014' not in s, 'em-dash found at ' + s[s.index('\u2014') - 80:s.index('\u2014') + 20]
assert 'trig-test-practice' not in s
open('final.html', 'w').write(s)
print('wrote final.html', len(s))
print('answer letters P1', ''.join('ABCDE'[q['a']] for q in QS[:12]), 'P2', ''.join('ABCDE'[q['a']] for q in QS[12:24]), 'P3', ''.join('ABCDE'[q['a']] for q in QS[24:]))
for q in QS:
    print(q['n'], 'ABCDE'[q['a']], 'calc' if q['calc'] else 'no-calc', q['topic'])
