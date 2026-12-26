(function(){let e=document.createElement(`link`).relList;if(e&&e.supports&&e.supports(`modulepreload`))return;for(let e of document.querySelectorAll(`link[rel="modulepreload"]`))t(e);new MutationObserver(e=>{for(let n of e)if(n.type===`childList`)for(let e of n.addedNodes)e.tagName===`LINK`&&e.rel===`modulepreload`&&t(e)}).observe(document,{childList:!0,subtree:!0});function t(e){var t;if(e.ep)return;e.ep=!0;let n=(t={},e.integrity&&(t.integrity=e.integrity),e.referrerPolicy&&(t.referrerPolicy=e.referrerPolicy),t.credentials=e.crossOrigin===`use-credentials`?`include`:e.crossOrigin===`anonymous`?`omit`:`same-origin`,t);fetch(e.href,n).catch(()=>{})}})();var i=`slack-off-master:best-points`,e=`#1b1a2e`,t=`#f2b48c`,n=`#33508f`,r=`
  <path d="M138 52c-4-20 8-30 20-28M158 48c0-18 12-26 24-22M176 54c4-14 14-18 24-12"
    fill="none" stroke="${e}" stroke-width="5" stroke-linecap="round"/>`,a=`
  <svg id="boss" viewBox="0 0 320 330" aria-hidden="true">
  <g class="boss-view boss-view-back">
    <path d="M30 330c0-88 48-118 130-118s130 30 130 118Z" fill="${n}" stroke="${e}" stroke-width="6"/>
    <path d="M160 226v104M112 220c10 22 86 22 96 0" fill="none" stroke="${e}" stroke-width="5"/>
    <path d="M128 178h64v40c-14 14-50 14-64 0Z" fill="${t}" stroke="${e}" stroke-width="6"/>
    <path d="M136 200h48" stroke="${e}" stroke-width="4" stroke-linecap="round"/>
    <g class="boss-ears" fill="${t}" stroke="${e}" stroke-width="6">
      <ellipse cx="90" cy="126" rx="15" ry="21"/><ellipse cx="230" cy="126" rx="15" ry="21"/>
    </g>
    <path d="M92 118c0-48 28-74 68-74s68 26 68 74c0 46-26 76-68 76s-68-30-68-76Z" fill="${t}" stroke="${e}" stroke-width="6"/>
    <path d="M93 118c14 14 120 14 134 0 2 48-24 76-67 76s-69-28-67-76Z" fill="${e}"/>
    <path d="M126 74c8-10 18-14 28-14" fill="none" stroke="#fff" stroke-width="6" stroke-linecap="round"/>
    ${r}
  </g>
  <g class="boss-view boss-view-side">
    <path d="M30 330c0-88 48-118 130-118s130 30 130 118Z" fill="${n}" stroke="${e}" stroke-width="6"/>
    <path d="M184 224c-8 40-8 70-4 106" fill="none" stroke="${e}" stroke-width="5"/>
    <path d="M128 178h64v40c-14 14-50 14-64 0Z" fill="${t}" stroke="${e}" stroke-width="6"/>
    <path d="M92 116c0-46 28-72 68-72 38 0 62 22 66 58l20 26c4 8-2 12-16 12 0 34-22 54-66 54-46 0-72-30-72-78Z" fill="${t}" stroke="${e}" stroke-width="6" stroke-linejoin="round"/>
    <path d="M93 112c22 2 42 8 50 18 0 26 4 46 14 63-42-2-66-30-64-81Z" fill="${e}"/>
    <ellipse cx="142" cy="130" rx="15" ry="20" fill="${t}" stroke="${e}" stroke-width="6"/>
    <ellipse cx="202" cy="106" rx="11" ry="13" fill="#fff" stroke="${e}" stroke-width="5"/>
    <circle cx="200" cy="107" r="5" fill="${e}"/>
    <path d="M184 84l32-2" stroke="${e}" stroke-width="11" stroke-linecap="round"/>
    <path d="M194 148c12-8 26-8 36-2l-2 12c-12 2-24 0-34-10Z" fill="${e}"/>
    ${r}
  </g>
  <g class="boss-view boss-view-front">
    <path d="M30 330c0-88 48-118 130-118s130 30 130 118Z" fill="${n}" stroke="${e}" stroke-width="6"/>
    <path d="M118 214l42 88 42-88Z" fill="#fff" stroke="${e}" stroke-width="6" stroke-linejoin="round"/>
    <path d="M148 226h24l-6 18 12 58-18 20-18-20 12-58Z" fill="#d8352a" stroke="${e}" stroke-width="5" stroke-linejoin="round"/>
    <g class="boss-head">
      <g fill="${t}" stroke="${e}" stroke-width="6">
        <ellipse cx="90" cy="126" rx="15" ry="21"/><ellipse cx="230" cy="126" rx="15" ry="21"/>
        <path class="boss-face" d="M92 118c0-48 28-74 68-74s68 26 68 74c0 60-26 98-68 98s-68-38-68-98Z"/>
      </g>
      <path d="M93 122c-2-14 0-28 6-38 6 10 8 22 4 36ZM227 122c2-14 0-28-6-38-6 10-8 22-4 36Z" fill="${e}"/>
      <g fill="#fff" stroke="${e}" stroke-width="5">
        <ellipse cx="134" cy="118" rx="18" ry="19"/><ellipse cx="186" cy="118" rx="18" ry="19"/>
      </g>
      <g class="boss-pupils" fill="${e}"><circle cx="134" cy="122" r="7"/><circle cx="186" cy="122" r="7"/></g>
      <path class="boss-brows" d="M110 90l40 12M210 90l-40 12" stroke="${e}" stroke-width="13" stroke-linecap="round"/>
      <path d="M160 126c-8 14-14 24 0 26 14-2 8-12 0-26Z" fill="#e2946c" stroke="${e}" stroke-width="4"/>
      <path class="boss-mouth-shut" d="M144 188h32" stroke="${e}" stroke-width="6" stroke-linecap="round"/>
      <path class="boss-mouth-shouting" d="M134 178h52c2 18-8 32-26 32s-28-14-26-32Z" fill="#7a1712" stroke="${e}" stroke-width="5"/>
      <path d="M116 176c8-20 30-24 44-14 14-10 36-6 44 14-16 6-32 4-44-4-12 8-28 10-44 4Z" fill="${e}"/>
      ${r}
    </g>
  </g></svg>`;function o(){return Math.floor(Math.random()*36**5).toString(36).padStart(5,`0`)}var s=45e3,c=[`嗯？`,`对了`,`那个…`],l=[`咳咳`,`哈欠～`,`那个…`],u=[`都在忙？`,`不错不错`,`表做完没`,`辛苦了啊`],d=2600;function f(e){let t=function(e){let t=0x811c9dc5;for(let n of e)t=Math.imul(t^n.charCodeAt(0),16777619);return()=>{t=t+0x6d2b79f5|0;let e=Math.imul(t^t>>>15,1|t);return(((e=e+Math.imul(e^e>>>7,61|e)^e)^e>>>14)>>>0)/4294967296}}(e),n=(e,n)=>Math.round(e+(n-e)*t()),r=e=>e[Math.floor(t()*e.length)]??``,i=[{kind:`away`,followsFeint:!1,startMs:0,endMs:d}],a=d,o=0;for(;a<s;){let e=a/s,d=t()<.3+.25*e&&o<2;o=d?o+1:0;let f=a+n(850-470*e,1150-630*e),p=r(d?l:c);if(i.push({kind:`omen`,mutter:p,startMs:a,endMs:f}),a=f,!d){let e=a+n(800,1700);i.push({kind:`watching`,remark:r(u),startMs:a,endMs:e}),a=e}let m=a+n(2400-1300*e,5200-2600*e);i.push({kind:`away`,followsFeint:d,startMs:a,endMs:m}),a=m}return i}function p(e,t){let n=e.find(({endMs:e})=>t<e)??e.at(-1);if(!n)throw Error(`老板的行为表是空的`);return n}var m=[{minPoints:1700,title:`首席摸鱼官`,appraisal:`建议公司按你的作息改考勤。`},{minPoints:1200,title:`摸鱼总监`,appraisal:`老板以为你是全组最忙的人。`},{minPoints:750,title:`摸鱼主管`,appraisal:`切屏手速已经超过打字速度。`},{minPoints:350,title:`带薪如厕专员`,appraisal:`会摸，但还不敢放开摸。`},{minPoints:1,title:`摸鱼实习生`,appraisal:`鱼刚下锅，老板就到了。`}],h={minPoints:0,title:`反面教材`,appraisal:`一分没落袋，名字已经写进周会 PPT。`};function g(e){return m.find(({minPoints:t})=>e>=t)??h}var ee=/^[0-9a-z]{1,8}$/,_=/^\d{1,5}$/,v=1e3;function y(e,t){let n=t-e;return n>=0&&n<=v?e:t}var te=`
  <div class="screen screen-spreadsheet">
    <p class="window-title">Q4 汇总表（最终版 7）</p>
    <div class="cells">${[[``,`A`,`B`,`C`,`D`],[`1`,`部门`,`预算`,`实际`,`差额`],[`2`,`市场`,`128,400`,`131,250`,`-2,850`],[`3`,`研发`,`342,000`,`339,780`,`2,220`],[`4`,`行政`,`56,300`,`61,905`,`-5,605`],[`5`,`销售`,`210,750`,`198,320`,`12,430`],[`6`,`客服`,`74,100`,`73,866`,`234`],[`7`,`合计`,`811,550`,`805,121`,`6,429`]].flat().map(e=>`<span>${e}</span>`).join(``)}</div>
  </div>`,b=(e,t)=>`
  <svg class="fish ${e}" viewBox="0 0 80 48">
    <path d="M4 24C16 4 40 2 56 18l18-14v40L56 30C40 46 16 44 4 24Z" fill="${t}" stroke="#1b1a2e" stroke-width="3" stroke-linejoin="round"/>
    <circle cx="22" cy="20" r="4" fill="#1b1a2e"/>
  </svg>`,ne=`
  <div class="screen screen-fish-tank">
    ${b(`fish-lead`,`#ff7a3d`)}${b(`fish-middle`,`#ffd84a`)}${b(`fish-tail`,`#ff9ec4`)}
    <i class="bubble"></i><i class="bubble"></i><i class="bubble"></i>
  </div>`,x=[`fish-tank`,`group-chat`,`dance-video`],re=te+ne+`
  <div class="screen screen-group-chat">
    <p class="window-title">今天也不想上班（23）</p>
    <div class="messages">
      <p>中午吃啥</p><p class="mine">不想上班</p><p>楼下新开了麻辣烫</p>
      <p class="mine">走走走</p><p>老板在你后面</p><p class="mine">别吓我</p>
      <p>哈哈哈哈哈</p><p class="mine">真的假的</p>
    </div>
  </div>
  <div class="screen screen-dance-video">
    <svg class="dancing-cat" viewBox="0 0 160 170">
      <g stroke="#1b1a2e" stroke-width="5" stroke-linejoin="round" stroke-linecap="round">
        <path class="cat-tail" d="M112 140c34 4 40-26 26-42" fill="none" stroke-width="12"/>
        <path d="M52 92c-16 30-14 66 2 72h52c16-6 18-42 2-72Z" fill="#fff"/>
        <path class="cat-paw-left" d="M56 104C36 100 26 84 28 66" fill="none" stroke="#fff" stroke-width="14"/>
        <path class="cat-paw-right" d="M104 104c20-4 30-20 28-38" fill="none" stroke="#fff" stroke-width="14"/>
        <g class="cat-head">
          <path d="M40 24l22 12h36l22-12v44c0 24-18 36-40 36S40 92 40 68Z" fill="#fff"/>
          <circle cx="64" cy="62" r="4" fill="#1b1a2e"/><circle cx="96" cy="62" r="4" fill="#1b1a2e"/>
          <path d="M72 76c4 6 8 6 8 0 0 6 4 6 8 0" fill="none"/>
        </g>
      </g>
    </svg>
    <i class="video-progress"></i>
  </div>`,ie=1035;function S(e){let t=ie+Math.floor(e/1e3);return`${Math.floor(t/60)}:${String(t%60).padStart(2,`0`)}`}var C=1200,ae=20;function w(e){return Math.min(5,Math.floor(e/C)+1)}function T(e){let t=0;for(let n=1;n<=5;n+=1){let r=(n-1)*C,i=Math.min(n===5?1/0:C,Math.max(0,e-r));t+=i/1e3*ae*n}return Math.floor(t)}function E(e,t,n){if(e.phase!==`playing`)return e;let r=Math.min(s,Math.max(e.elapsedMs,n)),{posture:i}=e;if(i.kind===`slacking`){let n=function(e,t,n){for(let r of e){if(r.kind!==`watching`||r.endMs<=t)continue;let e=Math.max(r.startMs+150,t);return e<=n?e:null}return null}(t,i.sinceMs,r);if(n!==null)return{phase:`finished`,points:e.bankedPoints,slackSpans:[...e.slackSpans,{startMs:i.sinceMs,endMs:n}],ending:{kind:`caught`,atMs:n,lostPoints:T(n-i.sinceMs)}}}if(r===45e3){let t=D({...e,elapsedMs:r});return{phase:`finished`,points:t.bankedPoints,slackSpans:t.slackSpans,ending:{kind:`offDuty`}}}return{...e,elapsedMs:r}}function D(e){if(e.posture.kind===`working`)return e;let{sinceMs:t}=e.posture;return{...e,bankedPoints:e.bankedPoints+T(e.elapsedMs-t),slackSpans:[...e.slackSpans,{startMs:t,endMs:e.elapsedMs}],posture:{kind:`working`}}}var O=s/9;function k({ending:e}){return e.kind===`offDuty`?`摸到 18:00 准点下班`:`${S(e.atMs)} 被老板抓住`}var A=700,j=1800;function M(e){let t=document.querySelector(e);if(!t)throw Error(`页面缺少元素 ${e}`);return t}var N=M(`#office`);N.innerHTML=`
  <header>
    <h1>摸鱼大师</h1>
    <time id="clock">17:15</time>
    <p id="banked-points">0</p>
    <div id="day-progress"><i></i></div>
  </header>
  <div class="wall">
    <svg class="kpi-board" viewBox="0 0 240 130" aria-hidden="true">
      <rect x="4" y="4" width="232" height="122" rx="6" fill="#fff" stroke="#1b1a2e" stroke-width="6"/>
      <text x="22" y="38" font-size="24" font-weight="800" fill="#1b1a2e">KPI</text>
      <path d="M24 56l44 14 34-10 44 26 34-6 36 28" fill="none" stroke="#d8352a" stroke-width="7" stroke-linejoin="round" stroke-linecap="round"/>
    </svg>
    <p id="speech"></p>
    ${a}
  </div>
  <div class="monitor" aria-hidden="true">${re}</div>
  <div class="desk">
    <p id="desk-message"></p>
    <div id="multiplier-steps">${`<i></i>`.repeat(5)}</div>
  </div>
  <section id="appraisal" aria-live="polite" hidden></section>`;var P=M(`#clock`),F=M(`#banked-points`),I=M(`#day-progress i`),L=M(`#speech`),R=M(`#desk-message`),oe=[...document.querySelectorAll(`#multiplier-steps i`)],z=M(`#appraisal`),B=function(e,t){let n=new URLSearchParams(e),r=n.get(`seed`)??``,i=n.get(`vs`)??``;return ee.test(r)?_.test(i)?{kind:`versus`,seed:r,rivalPoints:Number(i)}:{kind:`solo`,seed:r}:{kind:`solo`,seed:t}}(location.search,o()),V=f(B.seed),H={phase:`ready`},U=0,W=0,G=0;function K(e,t){e.textContent!==t&&(e.textContent=t)}function q(){return x[(G-1)%x.length]??`fish-tank`}function se(e,t){switch(e.kind){case`omen`:return e.mutter;case`watching`:return e.remark;case`away`:return e.followsFeint&&t-e.startMs<A?`没事`:``}}function J(e){oe.forEach((t,n)=>{let r=Math.min(1,Math.max(0,e/C-n));t.style.setProperty(`--filled`,String(r))})}function Y(){switch(N.dataset.phase=H.phase,H.phase){case`ready`:N.dataset.boss=`away`,N.dataset.monitor=`spreadsheet`,K(P,S(0)),K(F,`0`),K(L,``),K(R,B.kind===`versus`?`对方摸了 ${B.rivalPoints} 分，轮到你
按住屏幕摸鱼，老板回头前松手`:`按住屏幕摸鱼，老板回头前松手`),I.style.transform=`scaleX(0)`,J(0);return;case`playing`:{let e=p(V,H.elapsedMs);if(N.dataset.boss=e.kind,K(L,se(e,H.elapsedMs)),K(P,S(H.elapsedMs)),K(F,String(H.bankedPoints)),I.style.transform=`scaleX(${H.elapsedMs/s})`,H.posture.kind===`working`){N.dataset.monitor=`spreadsheet`,K(R,`按住摸鱼`),J(0);return}let t=H.elapsedMs-H.posture.sinceMs;N.dataset.monitor=q(),K(R,`+${T(t)}  ×${w(t)}`),J(t);return}case`finished`:ce(H)}}function ce(e){let{ending:t,points:n}=e,r=t.kind===`caught`;N.dataset.boss=r?`furious`:`away`,N.dataset.monitor=r?q():`spreadsheet`,K(L,r?`你在看什么！`:``),K(P,S(r?t.atMs:s)),K(F,String(n)),I.style.transform=`scaleX(${(r?t.atMs:s)/s})`,K(R,r?t.lostPoints>0?`丢了 ${t.lostPoints} 分`:`当场被抓`:`18:00 下班！`)}function le(){B.kind===`solo`&&(B={kind:`solo`,seed:o()},V=f(B.seed)),G=0,z.hidden=!0,X({phase:`ready`})}function X(e){let t=H.phase===`playing`&&e.phase===`finished`;H=e,Y(),t&&H.phase===`finished`&&function(e){let t=g(e.points),n=[`摸鱼大师 ${e.points} 分`,`职级：${g(e.points).title}`,function(e){let t=e.ending.kind===`caught`?e.ending.atMs:s,n=[];for(let r=0;r<=t&&r<45e3;r+=O){let i=r+O;if(e.ending.kind===`caught`&&t<i){n.push(`🚨`);break}let a=e.slackSpans.reduce((e,t)=>e+Math.max(0,Math.min(i,t.endMs)-Math.max(r,t.startMs)),0);n.push(a>=O/2?`🐟`:`💻`)}return e.ending.kind===`offDuty`&&n.push(`🎉`),n.join(``)}(e),k(e),`同一个老板，你能摸多少？`].join(`
`),r=function(e,t,n){let r=new URL(e);return r.hash=``,r.search=new URLSearchParams({seed:t,vs:String(n)}).toString(),r.toString()}(location.href,B.seed,e.points),a=[function(e){if(B.kind===`solo`)return``;let t=e-B.rivalPoints;return t===0?`和对方打平，都是 ${e} 分`:t>0?`你赢了，比对方多 ${t} 分`:`你输了，比对方少 ${-t} 分`}(e.points),function(e){let t=function(){try{let e=Number(localStorage.getItem(i));return Number.isSafeInteger(e)&&e>0?e:0}catch{return 0}}();return e>t?(function(e){try{localStorage.setItem(i,String(e))}catch{}}(e),t>0?`个人新纪录`:``):t>0?`个人最高 ${t}`:``}(e.points)].filter(Boolean);z.innerHTML=`
    <p class="appraisal-ending">${k(e)}</p>
    <h2>${t.title}</h2>
    <p class="appraisal-points"><strong>${e.points}</strong> 分</p>
    <p class="appraisal-remark">${t.appraisal}</p>
    ${a.map(e=>`<p class="appraisal-comparison">${e}</p>`).join(``)}
    <div class="appraisal-actions">
      <a id="post-to-x" target="_blank" rel="noopener">发到 X</a>
      <button id="copy-result" type="button">复制成绩</button>
      <button id="play-again" type="button">再摸一局</button>
    </div>`,z.hidden=!1,M(`#post-to-x`).href=`https://x.com/intent/post?text=${encodeURIComponent(n)}&url=${encodeURIComponent(r)}`;let o=M(`#copy-result`);o.addEventListener(`click`,async()=>{try{await navigator.clipboard.writeText(`${n}
${r}`),o.textContent=`已复制`}catch{o.textContent=`复制失败`}setTimeout(()=>o.textContent=`复制成绩`,j)}),M(`#play-again`).addEventListener(`click`,le)}(H)}function Z(e){H.phase===`playing`&&(X(E(H,V,e-U)),requestAnimationFrame(Z))}function Q(e){H.phase===`finished`||document.hidden||(H.phase!==`playing`||H.posture.kind!==`slacking`)&&(G+=1,H.phase===`ready`?(U=e,X({phase:`playing`,elapsedMs:0,bankedPoints:0,slackSpans:[],posture:{kind:`slacking`,sinceMs:0}}),requestAnimationFrame(Z)):X(function(e,t,n){let r=E(e,t,n);return r.phase!==`playing`||r.posture.kind===`slacking`?r:E({...r,posture:{kind:`slacking`,sinceMs:r.elapsedMs}},t,n)}(H,V,e-U)))}function $(e){H.phase===`playing`&&X(function(e,t,n){let r=E(e,t,n);return r.phase===`playing`?D(r):r}(H,V,e-U))}N.addEventListener(`pointerdown`,e=>{e.isPrimary&&e.button===0&&H.phase!==`finished`&&(N.setPointerCapture(e.pointerId),Q(y(e.timeStamp,performance.now())))});for(let e of[`pointerup`,`pointercancel`,`lostpointercapture`])N.addEventListener(e,e=>{e.isPrimary&&$(y(e.timeStamp,performance.now()))});N.addEventListener(`contextmenu`,e=>e.preventDefault()),window.addEventListener(`keydown`,e=>{e.code===`Space`&&H.phase!==`finished`&&(e.preventDefault(),e.repeat||Q(y(e.timeStamp,performance.now())))}),window.addEventListener(`keyup`,e=>{e.code===`Space`&&$(y(e.timeStamp,performance.now()))}),window.addEventListener(`blur`,()=>$(performance.now())),document.addEventListener(`visibilitychange`,()=>{document.hidden?(W=performance.now(),$(W)):U+=performance.now()-W}),Y();