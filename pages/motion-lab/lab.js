(()=>{
'use strict';
const $=s=>document.querySelector(s), $$=s=>Array.from(document.querySelectorAll(s));
const video=$('#original'), stage=$('#stage'), boards=$('#boards'),web=$('#web'),range=$('#scrub'), pop=$('dialog');
const cases=[
 {id:'orb',name:'粒子声环',en:'Particle Orb',slug:'voice-particle-ring-orb',glow:'#211c29',
 tip:'拖动粒子球旋转视角，或按住麦克风模拟语音输入。',hint:'不调用麦克风，音量变化由程序模拟。',
 points:[[.92,'语音起伏'],[2.32,'球面扭转'],[3.22,'粒子成环'],[4.18,'回到球面']],
 intro:'7,600 个点沿球面分布。语音强度从赤道向两极传播，点群依次旋入斜环。按住或拖动时会打断自动编排。',
 props:[['点群规模','7,600'],['模拟步长','1 / 240 s'],['成环响应 / 阻尼比','0.92 s / 0.74']],
 diff:'粒子采用固定随机种子，细小光点的位置、尾迹亮度和系统字体有差异。',action:[210,375,310,441]},
 {id:'menu',name:'极光放射菜单',en:'Radial Menu',slug:'aurora-radial-pie-menu',glow:'#14232a',
 tip:'按住菜单中心，滑向任意图标后松手确认。',hint:'滑回中心松手即可取消。操作只改变演示状态。',
 points:[[.53,'展开选择'],[1.39,'切换图标'],[2.72,'停留选中'],[3.7,'松手确认'],[4.58,'收回']],
 intro:'六个扇区依次弹出。拖动时角度决定选区，松手后保留当前选项，再过渡到确认胶囊。',
 props:[['初始延迟','50 ms'],['相邻扇区错峰','42 ms'],['选区保留','270 ms']],
 diff:'图标用独立矢量重绘，极光细纹、文字和高光略有不同。无 WebGL 时简化背景。',action:[320,180,435,116]},
 {id:'wave',name:'液态水位计',en:'Liquid Counter',slug:'liquid-wave-fill-counter',glow:'#162328',
 tip:'点击加水，左右划动制造波浪，向下拖动排水。',hint:'留意液面经过数字时的折射与颜色变化。',
 points:[[.49,'水滴下落'],[.95,'落水形变'],[2.31,'水下折射'],[3.22,'高水位'],[3.84,'排水']],
 intro:'用离散水面模拟注水和扰动，再绘制气泡、液面高光、折射与变形数字。',
 props:[['水面采样点','112'],['模拟步长','1 / 240 s'],['每次注水','0.25 L']],
 diff:'气泡与飞溅有随机差异，数字轮廓和折射为近似。无 WebGL 时会降低光影细节。',action:[210,821,210,821]},
 {id:'grid',name:'蜂巢按压阵列',en:'Honeycomb Grid',slug:'3d-isometric-press-grid',glow:'#2b2116',
 tip:'按住任意键帽，沿蜂巢拖动，松手观察回弹波。',hint:'试试快速划过几排按键，再反向拖动。',
 points:[[.32,'滑过键帽'],[1.43,'中心按压'],[2.31,'回弹波'],[4.33,'再次按压']],
 intro:'按压的键帽沿垂直方向下陷。邻近单元按距离延迟响应，松手后产生第二道波。',
 props:[['网格','9 × 29'],['每格延迟','98 ms'],['按压下限','90 ms']],
 diff:'接触阴影与热反射使用近似计算。不同浏览器的渲染性能会影响连续操作时的流畅度。',action:[160,416,330,500]}
];
const lang=new URLSearchParams(location.search).get('lang');
const english=lang?lang==='en':!navigator.language.toLowerCase().startsWith('zh');
const msg=(zh,en)=>english?en:zh;
const measured={
 orb:'在 420 × 914 画布上抽取 165 帧，比较中间 95% 亮点的垂直跨度。平均绝对差 2.9 px，最大差 12 px。重新展开经过 220 px 时，Web 晚约 34 ms。',
 menu:'对照 165 帧，两边全画面的绿色通道均值都在 2.80 s 达峰，3.37 s 回落到 29 以下。这项测量反映光效节奏，无法判断图标细节。',
 wave:'在 1.25–1.45 s 的落水段，每 50 ms 取样一次。按 420 × 914 画幅比较水滴底部，5 个点的纵坐标最大差 2 px。飞溅形状另看慢放。',
 grid:'在同一键帽附近取 5 × 5 个点，跟踪 166 个时刻的绿色通道均值。两边都在 4.33 s 最偏橙。其他按键的受光和阴影仍有差别。'
};
if(english)window.localizeEnglish(cases,measured);
const notice=$('#notice'),retry=$('#retry');
retry.textContent=msg('重新加载','Retry');
const originalLabel=$('#originalLabel').innerHTML;
let fallback=false,freeTime=0,loadTimer;
let item,renderer,index=-1,wide=false,mode='pair',playing=false,loop=true,speed=1;
let frame=0,dragging=false,manual=false,autoBefore=false,hand=null,manualBase=0,manualNow=0,lastPerf=0;
let frameHandle=0,timer=0,generation=0,dialogResume=false;
let live=null,returnPlaying=false;
const store=new Map(),reduce=matchMedia('(prefers-reduced-motion: reduce)');
const icon=s=>'<svg aria-hidden="true"><use href="#'+s+'"/></svg>';
const link=(url,label)=>'<a target="_blank" rel="noopener noreferrer" href="'+url+'">'+label+' '+icon('arrow')+'</a>';
$('#mark').innerHTML=Array.from({length:7},(_,i)=>'<ellipse cx="'+(10.5+3.5*i)+'" cy="20" rx="6.9" ry="15.4" transform="rotate(26 '+(10.5+3.5*i)+' 20)" stroke-width="1.65"/>').join('');
function toast(s){const e=$('#toast');clearTimeout(timer);e.textContent=s;e.classList.add('show');timer=setTimeout(()=>e.classList.remove('show'),1800)}
const playButton=()=>{
 const yes=playing&&!manual;
 $('#toggle').innerHTML=icon(yes?'pause':'play');$('#toggle').setAttribute('aria-label',manual?msg('回到同步播放','Resume sync'):yes?msg('暂停','Pause'):msg('播放','Play'))
};
function size(){
 const compact=innerWidth<=800, vert=compact&&wide&&mode==='pair', w=stage.clientWidth, h=stage.clientHeight-(compact?55:0);
 const gap=mode==='pair'?(vert?20:wide?Math.min(32,w*.035):compact?Math.max(18,w*.05):Math.min(115,w*.10)):0;
 const ratio=wide?640/360:420/914;
 let ww=(w-(compact?30:wide?56:66)-gap)/((!vert&&mode==='pair')?2:1),hh=(h-(compact?29:58)-(vert?gap:0))/(vert?2:1)-41;
 ww=Math.max(54,Math.floor(Math.min(ww,hh*ratio)));
 boards.style.setProperty('--gap',gap+'px');boards.style.setProperty('--w',ww+'px');boards.style.setProperty('--h',Math.round(ww/ratio)+'px')
}
function split(x){const pct=Math.max(0,Math.min(100,x));boards.style.setProperty('--split',pct+'%');$('#divider').setAttribute('aria-valuenow',Math.round(pct))}
function closeLive(){
 if(!live)return;
 live.remove();live=null;
 $('#bar').hidden=video.hidden=false;$('#online').hidden=true;notice.hidden=!fallback&&video.readyState>=2;
 $('#originalLabel').innerHTML=originalLabel;
 rejoin(false)
}
function view(v){
 if(fallback&&v==='split')v='pair';
 const resume=live&&returnPlaying;
 if(live){if(v==='live')return;closeLive()}
 if(v==='live'&&item.id!=='orb'){
   returnPlaying=manual?autoBefore:playing;rejoin(false);pause();v='pair';
   notice.hidden=$('#bar').hidden=video.hidden=true;$('#online').hidden=false;
   $('#originalLabel').innerHTML=icon('hand')+'Stringers <span class="interact"><i></i>'+msg('在线','Live')+'</span>';
   live=document.createElement('iframe');live.title=item.name+' · Stringers '+msg('官方网页试玩','live demo');
   live.setAttribute('sandbox','allow-scripts');live.referrerPolicy='no-referrer';
   live.src='https://stringers.io/motion/play/'+item.slug+'.html';$('#native').append(live);
   startManual()
 }
 if(v==='split'&&manual)rejoin(false);
 mode=v;stage.dataset.view=v;$$('[data-mode]').forEach(b=>b.setAttribute('aria-pressed',b.dataset.mode===(live?'live':v)));
 $('[data-mode=live]').hidden=item.id==='orb';
 $('#divider').tabIndex=mode==='split'?0:-1;web.tabIndex=mode==='split'?-1:0;
 $('#tip').textContent=mode==='split'?msg('左右拖动亮色分界线，检查同一位置的细节。','Drag the divider to compare the same area in both versions.'):item.tip;
 $('#hint').textContent=mode==='split'?msg('左侧为原版，右侧为 Web。切回并排或单独体验即可直接操作。','Original on the left, Web on the right. Switch to Side by side or Web only to interact.'):item.hint;
 $('#phoneTip').textContent=mode==='split'?msg('拖动竖线，左侧为原版，右侧为 Web。','Drag the line. Original on the left, Web on the right.'):item.tip;
 if(mode==='split')split(50);size();
 if(resume)play()
}
$('#backToVideo').onclick=()=>view('pair');
function drawFrame(f,force=false){
 f=Math.min(330,Math.max(0,Math.floor(f)));
 if(f===frame&&!force)return;
 frame=f;
 const t=Math.min(329,frame)/60;
 renderer.draw(t);$('#stamp').textContent=(frame/60).toFixed(2);
 range.value=frame;range.style.setProperty('--progress',frame/3.3+'%');
 range.setAttribute('aria-valuetext',(frame/60).toFixed(2)+msg(' 秒',' s'));
}
function stopClock(){
 if(frameHandle&&video.cancelVideoFrameCallback)video.cancelVideoFrameCallback(frameHandle);
 frameHandle=0;cancelAnimationFrame(lastPerf);lastPerf=0;
}
function follow(){
 if(!playing||manual)return;
 if(fallback){
   // Keep the Web timeline and gestures usable when the external stream fails.
   let last=performance.now();
   const tick=now=>{
     if(!playing||manual||!fallback)return;
     freeTime+=(now-last)*speed*.06;last=now;
     if(freeTime>=330&&!loop){drawFrame(330);pause();return}
     freeTime%=330;drawFrame(freeTime);lastPerf=requestAnimationFrame(tick)
   };
   lastPerf=requestAnimationFrame(tick)
 }else if(video.requestVideoFrameCallback){
   frameHandle=video.requestVideoFrameCallback((ts,m)=>{if(!playing||manual)return;drawFrame(Math.round(m.mediaTime*60));follow()})
 }else lastPerf=requestAnimationFrame(()=>{if(!playing||manual)return;drawFrame(video.currentTime*60);follow()})
}
function pause(){playing=false;video.pause();stopClock();playButton()}
function seek(f){
 if(manual)rejoin(false);
 f=Math.max(0,Math.min(330,Math.round(f)));
 drawFrame(f,true);
 if(fallback)freeTime=f;
 else if(video.readyState>0)video.currentTime=(Math.min(329,f)+.1)/60;
}
function play(){
 if(live)return;
 if(manual)return rejoin(true);
 if(frame===330||(!fallback&&video.ended))seek(0);
 playing=true;stopClock();playButton();video.playbackRate=speed;
 if(fallback){follow();return}
 const gen=generation;
 video.play().catch(e=>{if(e.name!=='AbortError'&&!fallback&&!video.error&&gen===generation){pause();toast(msg('请点击播放启动同步回放','Press Play to start the comparison.'))}});follow()
}
function toggle(){if(playing&&!manual)pause();else play()}
function step(delta){pause();seek(frame+delta)}
function rejoin(again){
 if(manual){manual=false;hand=null;stopClock();renderer.reset();$('#manual').hidden=true;drawFrame(frame,true);playButton()}
 if(again)play()
}
function restart(){pause();rejoin(false);seek(0);play()}
function choose(i){
 closeLive();clearTimeout(timer);$('#toast').classList.remove('show');
 if(manual)rejoin(false);pause();generation++;const token=generation;
 index=(i+cases.length)%cases.length;item=cases[index];wide=item.id==='menu';frame=0;
 stage.classList.toggle('land',wide);stage.style.setProperty('--glow',item.glow);$('#source').href='https://stringers.io/'+(english?'en/':'')+'motion/?m='+item.slug;
 $('#external').href=$('#source').href;
 if(location.hash!=='#'+item.id)history.replaceState(null,'','#'+item.id);
 $$('nav button').forEach((b,j)=>b.setAttribute("aria-pressed",index===j));
 let pair=store.get(item.id);
 if(!pair){
   const canvas=document.createElement('canvas');canvas.width=wide?1280:840;canvas.height=wide?720:1828;
   canvas.dataset.id=item.id;pair={canvas,renderer:effects[item.id](canvas)};store.set(item.id,pair)
 }
 renderer=pair.renderer;web.replaceChildren(pair.canvas);web.setAttribute('aria-label',item.name+msg('。','. ')+item.tip+msg(' 按回车模拟一次操作。',' Press Enter to try it.'));
 renderer.reset();view(mode);
 $('#keyshelf').replaceChildren();
 for(const [t,name] of item.points){
  const b=document.createElement('button');const at=Math.round(t*60)/60;b.style.left=at/5.5*100+'%';b.setAttribute('aria-label',at.toFixed(2)+'s · '+name);
  b.onclick=()=>{pause();seek(t*60);toast(name+' · '+(frame/60).toFixed(2)+' s')};$('#keyshelf').append(b)
 }
 clearTimeout(loadTimer);fallback=false;freeTime=0;drawFrame(0,true);
 $('#notice p').textContent=msg('正在载入原版实录…','Loading recording…');
 notice.hidden=false;retry.hidden=true;$('[data-mode=split]').disabled=false;
 const failed=()=>{
   if(token!==generation||fallback)return;
   clearTimeout(loadTimer);
   fallback=true;freeTime=frame;video.pause();
   $('#notice p').textContent=msg('实录暂时无法加载，仍可操作 Web 版。','Recording unavailable. You can still try the Web version.');
   notice.hidden=!!live;retry.hidden=false;$('[data-mode=split]').disabled=true;
   if(mode==='split')view('pair');
   if(playing){stopClock();follow()}
 };
 video.onloadedmetadata=()=>{
   if(token!==generation||fallback)return;
   video.playbackRate=speed;
   if(!playing)video.currentTime=(Math.min(329,frame)+.1)/60
 };
 video.onloadeddata=()=>{if(token===generation&&!fallback){clearTimeout(loadTimer);notice.hidden=true}};
 video.onerror=()=>{if(video.error)failed()};
 loadTimer=setTimeout(failed,15000);
 video.muted=true;video.loop=loop;
 video.src='https://stringers.io/motion/videos/swiftui/'+item.slug+'.mp4?v=5';
 if(!reduce.matches)play()
}
retry.onclick=()=>choose(index);
video.onended=()=>{if(!manual&&!fallback){pause();drawFrame(330,true)}};
video.onpause=()=>{if(playing&&!fallback&&!video.seeking&&video.paused&&!video.ended&&!manual)pause()};
function startManual(){
 if(manual)return;
 autoBefore=playing;pause();manual=true;manualNow=frame/60;manualBase=performance.now();
 $('#manual').hidden=!!live;playButton();
 const tick=ts=>{
   if(!manual)return;
   manualNow+=Math.max(0,Math.min(75,ts-manualBase))/1000;manualBase=ts;
   renderer.draw(manualNow);lastPerf=requestAnimationFrame(tick);
 };lastPerf=requestAnimationFrame(tick)
}
function handle(type,e){
 if(mode==='split'||hand!==e.pointerId)return;
 const rect=web.getBoundingClientRect(),x=(e.clientX-rect.left)/rect.width*(wide?640:420),y=(e.clientY-rect.top)/rect.height*(wide?360:914);
 renderer.input(type,x,y,manualNow);
 if(type==='up'||type==='cancel')hand=null;
}
web.onpointerdown=e=>{
 if(mode==='split'||hand!==null||e.button!==0)return;
 startManual();hand=e.pointerId;web.setPointerCapture(hand);handle('down',e)
};
web.onpointermove=e=>handle('move',e);web.onpointerup=e=>handle('up',e);web.onpointercancel=web.onlostpointercapture=e=>handle('cancel',e);
web.onkeydown=e=>{if(e.key!=='Enter'||e.repeat||hand!==null)return;
 startManual();hand='keyboard';const [x,y,x2,y2]=item.action,gen=generation;
 renderer.input('down',x,y,manualNow);
 function act(time,type,x,y){setTimeout(()=>{if(manual&&gen===generation&&hand==='keyboard'){renderer.input(type,x,y,manualNow);if(type==='up')hand=null}},time)}
 act(240,'move',x2,y2);act(580,'up',x2,y2)
};
function slide(e){const r=boards.getBoundingClientRect();split((e.clientX-r.x)/r.width*100)}
boards.onpointerdown=e=>{if(mode==='split'){boards.setPointerCapture(e.pointerId);slide(e)}};
boards.onpointermove=e=>{if(mode==='split'&&boards.hasPointerCapture(e.pointerId))slide(e)};
$('#divider').onkeydown=e=>{if(['ArrowRight','ArrowLeft'].includes(e.key)){e.preventDefault();e.stopPropagation();split(Number(e.currentTarget.getAttribute('aria-valuenow'))+(e.key==='ArrowRight'?2:-2))}};
$('#native').onclick=e=>{if(!e.target.closest('#notice')&&mode!=='split'&&!live)toggle()};
for(const [i,c] of cases.entries()){
 const row=document.createElement('button');
 row.innerHTML='<img alt="" src="'+(c.id+'.webp')+'"><span><strong>'+c.name+'</strong><small>'+c.en+'</small></span><span class="meter"><i></i><i></i><i></i></span>';
 row.onclick=()=>{if(index!==i||live)choose(i);else restart()};$('nav').append(row)
}
$$('[data-mode]').forEach(b=>b.onclick=()=>view(b.dataset.mode));
$('#sync').onclick=()=>rejoin(autoBefore);$('#toggle').onclick=toggle;$('#restart').onclick=restart;
$('#prevFrame').onclick=()=>step(-1);$('#nextFrame').onclick=()=>step(1);
range.onpointerdown=()=>{dragging=playing;pause()};
range.oninput=()=>{pause();seek(Number(range.value))};
range.onchange=()=>{if(dragging)play();dragging=false};
range.onpointercancel=()=>{dragging=false};
range.onpointerup=()=>setTimeout(()=>{if(dragging&&!manual&&!playing){dragging=false;play()}},0);
$('#repeat').onclick=()=>{loop=video.loop=!loop;$('#repeat').setAttribute('aria-pressed',loop);toast(loop?msg('循环播放已开启','Loop on'):msg('播放至末尾后停止','Loop off'))};
function speeds(show){$('#speeds').hidden=!show;$('#rate').setAttribute('aria-expanded',show)}
for (const rate of [.25,.5,.75,1,1.5,2]){
 const b=document.createElement('button');b.textContent=rate+'×';$('#speeds').append(b);
 if(rate===1)b.classList.add('chosen');
 b.onclick=()=>{if(manual)rejoin(false);speed=video.playbackRate=rate;
  $('#rate').innerHTML=rate+'×'+icon('updown');$$('#speeds button').forEach(v=>v.classList.toggle('chosen',v===b));speeds(false)}
}
$('#rate').onclick=()=>speeds($('#speeds').hidden);
document.addEventListener('click',e=>{if(!e.target.closest('#speedbox'))speeds(false)});
function dialog(title,html){
 dialogResume=playing;pause();$('#popupTitle').textContent=title;$('#content').innerHTML=html;pop.showModal()
}
pop.onclose=()=>{if(dialogResume)play()};
$('#dismiss').onclick=()=>pop.close();pop.onclick=e=>{
 if(e.target!==pop)return;
 const r=pop.getBoundingClientRect();if(e.clientX<r.left||e.clientX>r.right||e.clientY<r.top||e.clientY>r.bottom)pop.close()
};
const rows=items=>items.map(([a,b])=>'<div class="meta"><span>'+a+'</span><b>'+b+'</b></div>').join('');
$('#more').onclick=()=>{
 const usage=msg('同步模式以 Stringers 的 SwiftUI 实录为准，标记可跳转到关键动作。','The markers on the Stringers recording jump to key moments. ');
 const note=item.id==='orb'?msg('按住麦克风只模拟语音，不采集声音。','Holding the mic simulates speech. Audio is never captured.'):
   msg('「双侧试玩」会联网加载官方网页演示，两侧不共用时间轴。','Try both loads the official live demo. Each side runs independently.');
 dialog(item.name+msg(' · 还原细节',' · Details'),rows(item.props)+'<p>'+item.intro+'</p><p><em>'+msg('局部实测','Measurements')+'</em> '+measured[item.id]+'</p><p><em>'+msg('可见差异','Differences')+'</em> '+item.diff+'</p><p>'+usage+note+'</p><div class="linkrow">'+link($('#source').href,'Stringers')+link('https://stringers.io/motion/code/swiftui/'+item.slug+'.swift',msg('参考源码','SwiftUI source'))+'</div>')
};
$('#keyboard').onclick=()=>{
 const labels=english?['Play / pause','Previous / next frame','Switch case','Replay','Loop','Full screen','Back to sync']:['播放 / 暂停','上一帧 / 下一帧','切换案例','从头播放','循环播放','全屏','返回同步对比'];
 const keys=['Space','←　→','1 — 4','R','L','F','Esc'];
 dialog(msg('操作与快捷键','Keyboard shortcuts'),rows(labels.map((k,i)=>[k,'<kbd>'+keys[i]+'</kbd>']))+'<p>'+msg('拖动时间轴同步查看，点击小菱形定位关键动作。右侧画面可直接操作，也可以聚焦后按回车试用。','Scrub to compare or click a diamond to pause at a key moment. Interact with the Web version directly, or focus it and press Enter.')+'</p>')
};
async function full(){
 try{if(document.fullscreenElement)await document.exitFullscreen();else await document.documentElement.requestFullscreen()}catch{toast(msg('当前窗口不支持全屏，可在浏览器中打开','Full screen is unavailable in this window.'))}
}
$('#full').onclick=full;
document.onfullscreenchange=()=>{$('#full').innerHTML=icon(document.fullscreenElement?'collapse':'expand');size()};
document.addEventListener('keydown',e=>{
 if(pop.open||e.altKey||e.ctrlKey||e.metaKey)return;
 if(e.key==='Escape'){speeds(false);if(live)view('pair');else rejoin(autoBefore&&manual);return}
 if(live&&[' ','r','l','ArrowLeft','ArrowRight'].includes(e.key.toLowerCase()))return;
 if(e.key===' '){e.preventDefault();toggle();return}
 if(e.key.startsWith('Arrow')&&['ArrowLeft','ArrowRight'].includes(e.key)){e.preventDefault();step(e.key==='ArrowLeft'?-1:1);return}
 if(e.repeat)return;
 if(/^[1-4]$/.test(e.key))choose(+e.key-1);
 if(e.key.toLowerCase()==='f')full();if(e.key.toLowerCase()==='r')restart();
 if(e.key.toLowerCase()==='l')$('#repeat').click();if(e.key==='?')$('#keyboard').click()
});
new ResizeObserver(size).observe(stage);
reduce.addEventListener('change',()=>{if(reduce.matches){if(live){returnPlaying=false;view('pair')}pause();rejoin(false)}});
const fromUrl=()=>choose(Math.max(0,cases.findIndex(c=>c.id===location.hash.slice(1))));
window.addEventListener('hashchange',fromUrl);
fromUrl()
})();
