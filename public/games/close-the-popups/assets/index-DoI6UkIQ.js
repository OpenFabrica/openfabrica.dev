(function(){let e=document.createElement(`link`).relList;if(e&&e.supports&&e.supports(`modulepreload`))return;for(let e of document.querySelectorAll(`link[rel="modulepreload"]`))t(e);new MutationObserver(e=>{for(let n of e)if(n.type===`childList`)for(let e of n.addedNodes)e.tagName===`LINK`&&e.rel===`modulepreload`&&t(e)}).observe(document,{childList:!0,subtree:!0});function t(e){var t;if(e.ep)return;e.ep=!0;let n=(t={},e.integrity&&(t.integrity=e.integrity),e.referrerPolicy&&(t.referrerPolicy=e.referrerPolicy),t.credentials=e.crossOrigin===`use-credentials`?`include`:e.crossOrigin===`anonymous`?`omit`:`same-origin`,t);fetch(e.href,n).catch(()=>{})}})();var o=`close-the-popups:best`,S=()=>{try{let e=localStorage.getItem(o)??``;return/^\d{1,3}$/.test(e)?Number(e):0}catch{return 0}},T=e=>{let t=Math.max(S(),e);try{localStorage.setItem(o,String(t))}catch{return t}return t},te=/^[0-9a-z]{1,7}$/,i=/^\d{1,3}$/,a=2**32,e=e=>{let t=new URLSearchParams(e),n=t.get(`s`)??``,r=t.get(`n`)??``;if(!te.test(n)||!i.test(r))return null;let o=parseInt(n,36);return o<a?{seed:o,rivalClosedCount:Number(r)}:null},s=(e,t,n)=>{let r=new URL(e);return r.hash=``,r.search=new URLSearchParams({s:t.toString(36),n:String(n)}).toString(),r.toString()},c=(e,t)=>{let n=e.querySelector(t);if(!n)throw Error(`Missing element: ${t}`);return n},l=(e,t,n)=>{let r=setTimeout(n,e);t.addEventListener(`abort`,()=>clearTimeout(r),{once:!0})},u=(e,t)=>{let n=performance.now(),r=i=>{e.aborted||(t(Math.max(0,i-n)),n=i,requestAnimationFrame(r))};requestAnimationFrame(r)},d=6e4,f=2e3,p=(e,t)=>({phase:`playing`,seed:e,closedCount:0,endsAt:t+d}),m=(e,t)=>Math.max(0,e.endsAt-t),h=e=>{let t=e>>>0;return()=>{t=t+0x6d2b79f5>>>0;let e=Math.imul(t^t>>>15,t|1);return(((e^=e+Math.imul(e^e>>>7,e|61))^e>>>14)>>>0)/4294967296}},g=(e,t)=>Math.imul(e^Math.imul(t+1,0x9e3779b1),0x85ebca6b)>>>0,_=(e,t)=>e.map(e=>({item:e,sortKey:t()})).sort((e,t)=>e.sortKey-t.sortKey).map(({item:e})=>e),v=[[`tinyReject`,`upsideDown`,`starRating`,`guiltTrip`],[`doubleNegative`,`runawayClose`,`scrollTerms`,`slowCountdown`,`noCloseButton`,`holdToProve`],[`stuckProgress`,`closeCaptcha`,`partnerToggles`,`multiplyingWindows`,`refusalSentence`,`blinkingClose`]],y=v.flat(),b=(e,t)=>{let n=h(g(e,Math.floor(t/y.length)));return v.flatMap(e=>_(e,n))[t%y.length]},x=6,t={label:`六个 × 五个是假的`,mount:({root:e,random:t,close:n,penalize:r})=>{let i=Math.floor(t()*x);e.innerHTML=`
      <h2>恭喜！您是第 38 位访客</h2>
      <p>只有一个 × 是活的。<b>活的会眨眼。</b></p>
      <div class="close-marks"></div>`;let a=e.querySelector(`.close-marks`);for(let e=0;e<x;e+=1){let t=document.createElement(`button`),o=e===i;t.innerHTML=`<span>×</span>`,t.ariaLabel=o?`活的关闭按钮`:`关闭按钮的照片`,t.classList.toggle(`is-living`,o),t.onclick=o?n:()=>r(`这是一张 × 的照片`),a?.append(t)}}},C=`×`,w=[`+`,`÷`,`※`,`○`,`△`,`#`],n={label:`关闭按钮验证码`,mount:({root:e,random:t,close:n,penalize:r})=>{let i=t()<.5?3:4,a=_([...Array.from({length:i},()=>C),...Array.from({length:9-i},(e,t)=>w[t%w.length])],t);e.innerHTML=`
      <div class="captcha-task">请选出所有<b>关闭按钮</b></div>
      <div class="captcha-grid"></div>
      <button class="verify">验证</button>`;let o=c(e,`.captcha-grid`);for(let e of a){let t=document.createElement(`button`);t.textContent=e,t.ariaPressed=`false`,t.onclick=()=>{t.ariaPressed=t.ariaPressed===`true`?`false`:`true`},o.append(t)}c(e,`.verify`).onclick=()=>{[...o.querySelectorAll(`button`)].every(e=>e.ariaPressed===`true`==(e.textContent===C))?n():r(`验证失败，您可能是一台烤面包机`)}}},ee=[{text:`取消「取消订阅」`,isUnsubscribing:!1},{text:`不取消订阅`,isUnsubscribing:!1},{text:`不要不取消订阅`,isUnsubscribing:!0}],r={label:`双重否定的退订确认`,mount:({root:e,random:t,close:n,penalize:r})=>{e.innerHTML=`
      <div class="titlebar">退订向导</div>
      <p><b class="question-mark">?</b>您确定不想取消订阅吗？<br />想退订，请选对答案。</p>
      <div class="answers"></div>`;let i=e.querySelector(`.answers`);for(let{text:e,isUnsubscribing:a}of _(ee,t)){let t=document.createElement(`button`);t.textContent=e,t.dataset.unsubscribes=String(a),t.onclick=a?n:()=>r(`已为您续订十年`),i?.append(t)}}},E=[{face:`•ᴗ•`,plea:`这就要走了吗？`,stay:`再留一会儿`,leave:`离开`},{face:`•︵•`,plea:`是我们哪里做得不好？`,stay:`没有，我留下`,leave:`我要走`},{face:`T︵T`,plea:`小编今晚会哭的。`,stay:`别哭，我订阅`,leave:`让小编哭`}],D={label:`会哭的小编`,mount:({root:e,random:t,close:n,penalize:r})=>{let i=t()<.5,a=t=>{let o=E[t];if(!o)return n();e.classList.toggle(`is-swapped`,i===(t%2==0)),e.innerHTML=`
        <div class="face">${o.face}</div>
        <h2>${o.plea}</h2>
        <div class="choices">
          <button class="stay">${o.stay}</button>
          <button class="leave">${o.leave}</button>
        </div>`,c(e,`.stay`).onclick=()=>r(`小编很感动，又发了两封邮件`),c(e,`.leave`).onclick=()=>a(t+1)};a(0)}},O=1600,ne={label:`按住证明是人类`,mount:({root:e,signal:t,close:n,say:r})=>{e.innerHTML=`
      <h2>&gt; 检测到疑似人类</h2>
      <p>&gt; 请按住下方按钮，证明您有手指。</p>
      <button class="hold"><span class="hold-fill"></span><span class="hold-label">按住不放</span></button>`;let i=c(e,`.hold`),a=c(e,`.hold-fill`),o=c(e,`.hold-label`),s=0,l=!1,d=()=>{l&&(l=!1,s=0,a.style.scale=`0 1`,o.textContent=`按住不放`,r(`松手了，机器人才会累`))};i.onpointerdown=e=>{i.setPointerCapture(e.pointerId),l=!0,o.textContent=`正在数您的手指……`},i.onpointerup=d,i.onpointercancel=d,i.oncontextmenu=e=>e.preventDefault(),u(t,e=>{l&&(s+=e,a.style.scale=`${Math.min(1,s/O)} 1`,s>=O&&n())})}},k=[`确定要关闭本窗口吗？`,`确定要「确定」吗？`,`关闭成功！请关闭此提示。`,`感谢您关闭提示。请关闭。`],re=[2,0,1,0],ie={label:`越关越多的窗口`,mount:({root:e,random:t,close:n})=>{let r=0,i=0,a=()=>{let o=document.createElement(`div`);o.className=`child-window`,o.style.left=`${Math.round(t()*22)}%`,o.style.top=`${r*62+Math.round(t()*16)}px`,o.innerHTML=`
        <div class="titlebar">提示</div>
        <p>${k[r]??k[0]}</p>
        <button class="confirm">确定</button>`,r+=1,c(o,`.confirm`).onclick=()=>{o.remove();let e=re[i]??0;i+=1;for(let t=0;t<e;t+=1)a();i===r&&n()},e.append(o)};a()}},ae=.4,oe={label:`没有关闭按钮的窗口`,mount:({root:e,close:t,say:n})=>{e.innerHTML=`
      <div class="titlebar"><span>重要通知</span><span class="grip">⠿ 拖我</span></div>
      <h2>关闭按钮将在下个版本推出</h2>
      <p>在此之前，请把本窗口拖出屏幕。</p>`;let r=null,i=e=>r?{x:e.clientX-r.x,y:e.clientY-r.y}:{x:0,y:0},a=a=>{if(!r)return;let{x:o,y:s}=i(a);if(r=null,Math.hypot(o,s)>=e.offsetWidth*ae)return t();e.classList.remove(`is-dragging`),e.style.translate=``,n(`再用力一点，扔远些`)};e.onpointerdown=t=>{t.isPrimary&&(r={x:t.clientX,y:t.clientY},e.setPointerCapture(t.pointerId),e.classList.add(`is-dragging`))},e.onpointermove=t=>{if(!r)return;let{x:n,y:a}=i(t);e.style.translate=`${n}px ${a}px`},e.onpointerup=a,e.onpointercancel=a}},A=[`隔壁老王`,`楼下理发店`,`您的前任`,`老板的表弟`,`一位热心网友`],se=500,ce={label:`自己会打开的开关`,mount:({root:e,random:t,signal:n,close:r,penalize:i,say:a})=>{e.innerHTML=`
      <h2>谁可以看您的浏览记录？</h2>
      <div class="partners"></div>
      <button class="save">全部关掉后保存</button>`;let o=c(e,`.partners`),s=A[Math.floor(t()*A.length)],u=!1;for(let e of A){let t=document.createElement(`button`);t.className=`partner`,t.role=`switch`,t.ariaChecked=`true`,t.innerHTML=`<span>${e}</span><i></i>`,t.onclick=()=>{t.ariaChecked=t.ariaChecked===`true`?`false`:`true`,e!==s||u||(u=!0,l(se,n,()=>{t.ariaChecked=`true`,a(`「${e}」又把自己打开了`)}))},o.append(t)}c(e,`.save`).onclick=()=>{o.querySelector(`[aria-checked="true"]`)?i(`还有人在看`):r()}}},j=[`我`,`真的`,`不要`,`优惠`],M=[`特别想要`,`全都要`],N={label:`造句才能拒绝的优惠券`,mount:({root:e,random:t,close:n,penalize:r})=>{e.innerHTML=`
      <div class="coupon-value"><b>¥0.01</b>满 9999 可用</div>
      <p>放弃领取，请依次点出：<br /><b>我真的不要优惠</b></p>
      <div class="sentence"></div>
      <div class="words"></div>`;let i=c(e,`.sentence`),a=c(e,`.words`),o=0;for(let e of _([...j,...M],t)){let t=document.createElement(`button`);t.textContent=e,t.onclick=()=>{e===j[o]?(o+=1,t.disabled=!0,i.textContent=j.slice(0,o).join(``),o===j.length&&n()):r(`系统理解为：我${e===`全都要`?e:`特别想要`}`)},a.append(t)}}},P=3,F=[{left:`4%`,top:`6%`},{left:`78%`,top:`70%`},{left:`6%`,top:`72%`},{left:`76%`,top:`34%`},{left:`40%`,top:`74%`}],I={label:`会躲的关闭按钮`,mount:({root:e,random:t,close:n,say:r})=>{e.innerHTML=`
      <h2>屠龙宝刀<br />点击就送</h2>
      <p>上线满级 · 装备全靠捡</p>
      <button class="runaway" aria-label="关闭">×</button>`;let i=c(e,`.runaway`),a=Math.floor(t()*F.length),o=0,s=!1,l=()=>{let e=F[(a+o)%F.length];i.style.left=e.left,i.style.top=e.top,(o+=1)===P&&(i.classList.add(`is-tired`),r(`它跑不动了`))};i.onpointerenter=e=>{e.pointerType===`mouse`&&o<P&&l()},i.onpointerdown=()=>{(s=o<P)&&l()},i.onclick=()=>{s||n()}}},L=[`本协议中「您」指您，「我们」指我们，「它」指这个弹窗。`,`您同意在阅读本条之前已经同意本条。`,`弹窗的最终解释权归弹窗所有。`,`您可以随时关闭弹窗，弹窗也可以随时回来。`,`如您不同意第 4 条，请参阅第 4 条。`,`我们不会出售您的数据，我们会送。`,`您家的猫也受本协议约束。`,`本条故意留空。`,`本条为第 8 条留空的原因说明，也留空。`,`每看完一条，您离底部就近了一条。`,`您承认刚才跳过了第 7 条。`,`猫已经同意了。`,`本协议到此结束。`,`开玩笑的，还有一条。`,`现在真的结束了。`],R=6,z={label:`没人读完的条款`,mount:({root:e,close:t})=>{e.innerHTML=`
      <h2>用户协议（简版）</h2>
      <ol class="clauses" tabindex="0">${L.map(e=>`<li>${e}</li>`).join(``)}</ol>
      <button class="agree" disabled>请先滚动到底部</button>`;let n=c(e,`.clauses`),r=c(e,`.agree`);n.onscroll=()=>{n.scrollHeight-n.clientHeight-n.scrollTop>R||(r.disabled=!1,r.textContent=`我认真读完了（并没有）`)},r.onclick=t}},B=[`3 秒后可关闭`,`2 秒后可关闭`,`1 秒后可关闭`,`还是 1 秒`,`真的 1 秒`],V=600,H={label:`数不完的倒计时`,mount:({root:e,signal:t,close:n,say:r})=>{e.innerHTML=`
      <button class="skip"></button>
      <h2>好水，<br />就是水。</h2>
      <p>白开牌白开水</p>`;let i=c(e,`.skip`),a=0,o=()=>{let e=B[a];i.textContent=e??`关闭广告 ×`,i.classList.toggle(`is-ready`,!e),e&&l(V,t,()=>{a+=1,o()})};i.onclick=()=>{if(a>=B.length)return n();r(`急什么，水还没烧开`)},o()}},U=[`一星？您一定是点错了`,`两星不算分，请重新评价`,`三星需附 3000 字理由`,`就差一颗星，再想想`],W={label:`只收五星的好评弹窗`,mount:({root:e,close:t,say:n})=>{e.innerHTML=`
      <h2>喜欢这个弹窗吗？</h2>
      <p>评分后自动关闭。请如实评价。</p>
      <div class="stars"></div>`;let r=c(e,`.stars`);for(let e=1;e<=5;e+=1){let i=document.createElement(`button`);i.textContent=`★`,i.ariaLabel=`${e} 星`,i.onclick=()=>{let r=U[e-1];r?n(r):t()},r.append(i)}}},G=58,K=20,le=7,q={tinyReject:{label:`看不见的「拒绝」`,mount:({root:e,close:t,penalize:n})=>{e.innerHTML=`
      <h2>我们非常重视您的隐私</h2>
      <p>所以想邀请 1847 位合作伙伴，和我们一起重视。</p>
      <button class="accept-all">全部接受</button>
      <button class="accept-all">好的，全部接受</button>
      <button class="reject">拒绝</button>`;for(let t of e.querySelectorAll(`.accept-all`))t.onclick=()=>n(`1847 位伙伴已收到您的隐私`);c(e,`.reject`).onclick=t}},upsideDown:{label:`南半球版弹窗`,mount:({root:e,random:t,close:n,penalize:r})=>{e.classList.toggle(`is-swapped`,t()<.5),e.innerHTML=`
      <h2>您正在浏览南半球版</h2>
      <p>要订阅《倒立日报》吗？</p>
      <div class="choices">
        <button class="subscribe">订阅</button>
        <button class="dismiss">关闭</button>
      </div>`,c(e,`.subscribe`).onclick=()=>r(`订阅成功，明天倒着送达`),c(e,`.dismiss`).onclick=n}},starRating:W,guiltTrip:D,doubleNegative:r,runawayClose:I,scrollTerms:z,slowCountdown:H,noCloseButton:oe,holdToProve:ne,stuckProgress:{label:`卡住的进度条`,mount:({root:e,signal:t,close:n})=>{e.innerHTML=`
      <div class="titlebar">正在关闭本窗口</div>
      <p class="progress-status"></p>
      <div class="progress-track"><div class="progress-fill"><span class="progress-handle">⟩⟩</span></div></div>
      <p class="progress-tip">进度条没力气了，请用手往右推。</p>`;let r=c(e,`.progress-track`),i=c(e,`.progress-fill`),a=c(e,`.progress-status`),o=G,s=null,l=()=>{i.style.width=`${o}%`,a.textContent=`已完成 ${Math.floor(o)}%，剩余时间：约 400 年`};r.onpointerdown=e=>{r.setPointerCapture(e.pointerId),s=e.clientX},r.onpointermove=e=>{s!==null&&(o=Math.min(100,Math.max(K,o+(e.clientX-s)/r.offsetWidth*100)),s=e.clientX,l(),o>=100&&n())},r.onpointerup=r.onpointercancel=()=>{s=null},l(),u(t,e=>{s===null&&(o=Math.max(K,o-le*e/1e3),l())})}},closeCaptcha:n,partnerToggles:ce,multiplyingWindows:ie,refusalSentence:N,blinkingClose:t},ue=[{minimumClosed:20,title:`弹窗见了都躲`},{minimumClosed:15,title:`人形拦截器`},{minimumClosed:10,title:`关窗熟练工`},{minimumClosed:6,title:`见过世面的网民`},{minimumClosed:1,title:`已订阅全部邮件`}],de=8,J=e=>ue.find(({minimumClosed:t})=>e>=t)?.title??`全部接受型用户`,et=1e4,tt=1800,Y=2e3,nt=700,X=c(document,`#game`),Z=e(location.search),Q=()=>Z?.seed??crypto.getRandomValues(new Uint32Array(1))[0],rt=e=>{X.innerHTML=`
    <section class="panel">
      <h1>关掉弹窗</h1>
      <p class="rule">60 秒，关得越多越好。<br />点错扣 2 秒。</p>
      ${Z?`<p class="rival">朋友关了 <b>${Z.rivalClosedCount}</b> 个，轮到你。</p>`:``}
      <button class="primary start">开始</button>
    </section>`,c(X,`.start`).onclick=()=>$(p(e,performance.now()))},it=e=>{X.innerHTML=`
    <header class="hud">
      <div class="hud-time" role="timer"></div>
      <div class="hud-count">已关 <b>0</b></div>
      <div class="hud-bar"></div>
    </header>
    <div class="remark" role="status"></div>
    <div class="popup-area"></div>`;let t=c(X,`.hud-time`),n=c(X,`.hud-count b`),r=c(X,`.hud-bar`),i=c(X,`.remark`),a=c(X,`.popup-area`),o=new AbortController,s=e,p=new AbortController,_=new AbortController,v=b(s.seed,0),y=()=>{_.abort(),i.replaceChildren()},x=(e,t)=>{_.abort(),_=new AbortController,i.innerHTML=`<span class="remark-${t}">${t===`penalty`?`<b>−2 秒</b>`:``}${e}</span>`,l(tt,_.signal,y)},S=()=>{y();let{seed:e,closedCount:t}=s;v=b(e,t),p=new AbortController;let{signal:r}=p,{label:i,mount:o}=q[v],c=document.createElement(`div`);c.className=`popup popup--${v}`,c.dataset.kind=v,c.role=`dialog`,c.ariaLabel=i,a.replaceChildren(c),o({root:c,signal:r,random:h(((e,t)=>g(e^0x5bd1e995,t))(e,t)),close:()=>{r.aborted||(p.abort(),s=(e=>({...e,closedCount:e.closedCount+1}))(s),n.textContent=String(s.closedCount),S())},penalize:e=>{r.aborted||(s=(e=>({...e,endsAt:e.endsAt-f}))(s),x(e,`penalty`))},say:e=>x(e,`neutral`)})};S(),u(o.signal,()=>{let e=performance.now(),n=((e,t)=>m(e,t)>0?e:{phase:`finished`,seed:e.seed,closedCount:e.closedCount})(s,e);if(n.phase===`finished`){o.abort(),p.abort(),_.abort(),at(n,v);return}let i=m(n,e);t.textContent=(i/1e3).toFixed(1),t.classList.toggle(`is-hurry`,i<et),r.style.scale=`${i/d} 1`})},at=({seed:e,closedCount:t},n)=>{let r=[`关掉弹窗`,`60 秒关掉 ${t} 个，称号「${J(t)}」`,(e=>(`${`❎`.repeat(e)}🪟`.match(RegExp(`.{1,${de}}`,`gu`))??[]).join(`
`))(t),`你能关几个？`].join(`
`),i=s(location.href,e,t),a=T(t);X.innerHTML=`
    <section class="panel panel--result">
      <p class="score"><b>${t}</b>个弹窗</p>
      <h1>${J(t)}</h1>
      ${Z?`<p class="rival">${((e,t)=>e>t?`朋友关了 ${t} 个，你赢了`:e<t?`朋友关了 ${t} 个，你输了`:`朋友也关了 ${t} 个，平手`)(t,Z.rivalClosedCount)}</p>`:``}
      <p class="undefeated">最后没关掉：${q[n].label}<br />个人最好：${a} 个</p>
      <a class="primary post-to-x" target="_blank" rel="noopener">发到 X</a>
      <div class="secondary-actions">
        <button class="copy">复制成绩</button>
        <button class="replay">再来一局</button>
      </div>
    </section>`;let o=c(X,`.panel--result`);o.inert=!0,setTimeout(()=>{o.inert=!1},nt),c(X,`.post-to-x`).href=`https://x.com/intent/post?${new URLSearchParams({text:r,url:i})}`,c(X,`.replay`).onclick=()=>$(p(Q(),performance.now()));let l=c(X,`.copy`);l.onclick=async()=>{try{await navigator.clipboard.writeText(`${r}
${i}`),l.textContent=`已复制`}catch{l.textContent=`复制失败`}setTimeout(()=>{l.textContent=`复制成绩`},Y)}},$=e=>{switch(e.phase){case`intro`:return rt(e.seed);case`playing`:return it(e)}};$({phase:`intro`,seed:Q()});