/* Voice particle study. Independent Canvas projection and fixed-step motion.
   Reference: Stringers SwiftUI, voice-particle-ring-orb, v5 recording. */
(()=>{
const {sin,cos,exp,max,min,sqrt,PI}=Math, clamp=a=>min(1,max(0,a)), tau=2*PI, rate=240, n=7600;
const pulses=[[.30,.85],[.55,.55],[.70,.4],[.86,.95],[1.02,.55],[1.24,.9],[1.66,.55],[1.8,.45],[1.98,1],[2.18,.6],[2.46,.6],[2.64,1.15]];
const times=[.3,.55,.7,.86,1.24,1.66,1.8,1.98,2.46];
const words=['Find','me','a','quiet','place','by','the','ocean','tonight'];
const shades=[[77,56,242],[179,66,179],[247,82,128],[255,128,82],[255,194,117],[255,242,219]];
function color(q){const a=clamp(q)*4.9999,i=Math.floor(a);return 'rgb('+shades[i].map((v,j)=>Math.round(v+(shades[i+1][j]-v)*(a-i))).join(',')+')'}
const inks=Array.from({length:9},(_,i)=>color(i/8));
function spring(T,Z,value=0){
 const d=tau/(T*rate);
 return {x:value,v:0,goal:value,step(g){this.goal=g;this.v+=(g-this.x)*d*d-2*Z*d*this.v;this.x+=this.v}};
}
function state(){
 const voice=spring(.16,.70),ring=spring(.92,.74),mic=spring(.34,.45,1),pressure=spring(.3,.7),status=spring(.45,.9),reply=spring(.5,.8);
 const labels=times.map(t=>spring(.42,.78)), levels=new Float32Array(512),morphs=new Float32Array(512);
 let count=0,phase=0,rest=-1,touch=false,record=false,px=0,py=0,yaw=0,tilt=0,vx=0,vy=0;
 const step=()=>{
    count++;const now=count/rate;
    const auto=!touch&&now>rest;
    if(auto)phase=(phase+1)%1320;
    const q=phase/rate;
    let force=0;
    if (auto){for(const p of pulses){const a=q-p[0];if(a>0&&a<.6)force+=p[1]*min(1,a/.035)*exp(-a/.105)}}
    else {const a=now*9;force=record?.45+.45*sin(a)*sin(a*.63+1)+.2*sin(a*2.3):.35*pressure.x}
    voice.step(min(force,1.25));ring.step(+(auto&&q>3.12&&q<4.52));
    status.step(+(auto&&q>3&&q<5.36));reply.step(+(auto&&q>4.42&&q<5.38));
    mic.step(record?1.18:1);pressure.step(+(touch&&!record));
    labels.forEach((w,i)=>w.step(+(auto&&q>times[i]&&q<3.3+.05*i)));
    yaw+=vx/rate;tilt+=vy/rate;vx*=.993355506;vy*=.9875778;
    if(!touch)tilt*=.9908752;
    levels[count&511]=max(0,voice.x);morphs[count&511]=ring.x;
 };
 return {get tick(){return count},step,levels,morphs,labels,status,reply,mic,
   pose(back){const m=morphs[(count-back)&511],v=levels[(count-back)&511],ph=(count-back)*tau/1320;
    return {m,v,ph,tilt:tilt-back*vy/rate,spin:yaw-back*vx/rate,press:pressure.x,px,py,k:count-back}},
   input(type,x,y){x=(x-210)/1.045;y=(y-370.17)/1.045;
    if(type==='down'){touch=true;record=Math.hypot(x,y-420)<48}
    if(type==='move'&&touch&&!record){vx=.6*vx+(x-px)*.24;vy=.6*vy+(y-py)*.16}
    if(type==='up'||type==='cancel'){touch=record=false;rest=count/rate+2.2;phase=0}
    px=x;py=y
   }
 };
}
window.effects.orb=canvas=>{
 const ctx=canvas.getContext('2d',{alpha:false});let sim=state(),seed=39642;
 function random(){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed/4294967296}
 const dust=Array.from({length:n},(_,i)=>{
    const h=1-(i*2+1)/n,lon=i*2.39996323%tau,a=random(),b=random(),tube=random()*tau,v=random()**.8;
    return {h,lon,a,v,tube,r:sqrt(1-h*h),ft:max(0,b-.86)*3.4,wait:Math.floor((.05+.24*a)*240),echo:Math.floor((.02+.34*Math.abs(h))*240),tr:.05+.17*v}
 });
 const P=new Float32Array(n*2),Q=new Float32Array(n*2),B=new Uint8Array(n);
 function project(s,out,paint){
   const {m,v,ph,press,k}=s, ax=-.30-.26*m-s.tilt-.05*sin(ph),az=-.1-.26*m;
   const ca=cos(ax),sa=sin(ax),cb=cos(az),sb=sin(az),pulse=1+.018*sin(2*ph)+.05*v;
   const L=sim.levels,M=sim.morphs, turn=ph+s.spin;
   for(let i=0;i<n;i++){
      const {h,lon,a,v,tube,r,ft,wait,echo,tr}=dust[i],blend=M[(k-wait)&511],gain=L[(k-echo)&511];
      const noise=.333*(sin(3*lon+5*h+2*ph)+sin(5*lon-7*h-3*ph)+sin(11*h+2*lon+ph)),peak=max(0,noise);
      let amp=.035*noise+gain*(.05+.46*peak*peak+.16*noise+ft*(.3+peak))*(1-.7*clamp(blend));
      if(amp>.2)amp=.2+(amp-.2)/(1+3.2*(amp-.2));
      const sphere=(1-.1*a*a+amp)*pulse*(1-blend),u=tube+2*ph;
      const radius=r*sphere+blend*(1.10+tr*cos(u)+.03*sin(lon*3+ph*3));
      const lat=h*sphere+blend*(tr*.42*sin(u)+.05*sin(2*lon+2*ph));
      const angle=lon+turn+blend*(3.8-1.2*v);
      const x=radius*cos(angle),z=radius*sin(angle),y=lat*ca-z*sa,depth=lat*sa+z*ca;
      const X=x*cb-y*sb,Y=x*sb+y*cb, f=4.2*133.56/(4.2-depth);
      let tx=X*f,ty=Y*f;
      if(press>.01){const dx=tx-s.px*1.045,dy=ty-s.py*1.045,dd=dx*dx+dy*dy,p=press*48*exp(-dd/3932)/(sqrt(dd)+6.3);tx+=p*dx;ty+=p*dy}
      out[2*i]=tx;out[2*i+1]=ty;
      if(paint){
       const heat=.38+.1125*X-.1875*Y+1.35*max(0,amp)+.16*blend*(1-v)+(a>.94?.25:0);
       B[i]=min(4,Math.floor(5*clamp(.4*depth+.5)))*9+min(8,Math.floor(clamp(heat)*9))
      }
   }
 }
 function glow(x,y,start,end,stops){let g=ctx.createRadialGradient(x,y,start,x,y,end);stops.forEach((c,i)=>g.addColorStop(i/(stops.length-1),c));ctx.fillStyle=g;ctx.fillRect(x-end,y-end,2*end,2*end)}
 function cloud(s){
   ctx.save();ctx.translate(210,370.17);
   glow(0,0,0,(300+60*s.v)*1.045,['rgba(107,30,102,'+(.34+.22*s.v)+')','rgba(51,15,82,.18)','rgba(51,15,82,0)']);
   ctx.globalCompositeOperation='lighter';
   glow(0,0,0,(120+50*s.v)*1.045,['rgba(255,133,87,'+((.10+.34*s.v)*(1-.5*clamp(s.m)))+')','rgba(255,133,87,0)']);
   project(s,P,true);project(sim.pose(4),Q,false);
   const lines=Array.from({length:45},()=>new Path2D());
   for(let i=0,j=0;i<n;i++,j+=2){
      const path=lines[B[i]],x=P[j],y=P[j+1],dx=(Q[j]-x)*1.1,dy=(Q[j+1]-y)*1.1;
      const f=min(1,11.5/sqrt(dx*dx+dy*dy));
      path.moveTo(x,y);path.lineTo(x+dx*f+.02,y+dy*f)
   }
   ctx.lineCap='round';
   lines.forEach((p,i)=>{const z=Math.floor(i/9)*.25,h=i%9;
    ctx.globalAlpha=.177+.733*z**1.25;ctx.lineWidth=1.045*(.95+1.05*z*z+.075*h*z);ctx.strokeStyle=inks[h];ctx.stroke(p)
   });
   ctx.restore()
 }
 function label(t,x,y,w,size,dy,space,scale,ink){
    const o=clamp(w);if(o<.01)return;
    ctx.save();ctx.translate(x,y+(1-w)*dy);ctx.scale(scale,scale);
    ctx.textAlign='center';ctx.textBaseline='middle';ctx.fillStyle=ink;ctx.font='500 '+size+'px Arial, sans-serif';
    ctx.globalAlpha=o; if(o<.975)ctx.filter='blur('+((1-o)*size*.47)+'px)';
    if(space)ctx.scale(space/ctx.measureText(t).width,1);
    ctx.fillText(t,0,0);ctx.restore()
 }
 function controls(s){
    const y=808.9,live=s.v,A=clamp(sim.status.x);
    label("Listening",210,96.5,1-A,16.8,-8,71,1,'#b4a5a8');
    label("Finding places",210,96.5,A,16.8,8,111,1,'#b4a5a8');
    const rowX=[100,153,187,233,313,86,130,202,300],widths=[58,39,15,68,71,31,43,78,91];
    for(let i=0;i<9;i++){const w=sim.labels[i];label(words[i],rowX[i],i<5?635:676,w.x,29.2,w.goal?14:-23,widths[i],w.goal?.86+.14*w.x:1,'#fff5ef')}
    const g=ctx.createLinearGradient(82,0,337,0);g.addColorStop(0,'#ff9d7b');g.addColorStop(1,'#ffe1b3');
    label('Three spots nearby',210,655,sim.reply.x,29,sim.reply.goal?19:-19,253,sim.reply.goal?.84+.16*sim.reply.x:1,g);
    for (let i=0;i<13;i++){
     const u=i/12,l=sim.levels[(s.k-Math.floor((.02+.40*u)*240))&511],h=(4+46*l*(.62+.38*sin(i*2.4+1))*(1-.55*u))*1.045;
     ctx.fillStyle=color(.35+.5*clamp(l));ctx.globalAlpha=(.30+.7*clamp(l*1.6))*(1-.75*u);
     for (const sign of [-1,1]){ctx.beginPath();ctx.roundRect(208+sign*(54+9*i)*1.045,y-h/2,4.1,h,2);ctx.fill()}
    }
    ctx.globalAlpha=1;
    glow(210,y,24,65,['rgba(255,140,92,'+(.55*live)+')','rgba(255,140,92,0)']);
    ctx.save();ctx.translate(210,y);const sc=(sim.mic.x+.07*live)*1.045;ctx.scale(sc,sc);
    let fill=ctx.createLinearGradient(0,-33,0,33);fill.addColorStop(0,'#fff5eb');fill.addColorStop(1,'#ffccb3');
    ctx.fillStyle=fill;ctx.strokeStyle='#fff9';ctx.lineWidth=1;ctx.beginPath();ctx.arc(0,0,33,0,tau);ctx.fill();ctx.stroke();
    ctx.strokeStyle=ctx.fillStyle='#511434';ctx.beginPath();ctx.roundRect(-4.5,-13,9,16,5);ctx.fill();
    ctx.lineCap='round';ctx.lineWidth=2.4;ctx.beginPath();ctx.moveTo(-8.2,-2);ctx.lineTo(-8.2,.2);ctx.arc(0,.2,8.2,Math.PI,0,true);ctx.lineTo(8.2,-2);ctx.moveTo(0,8);ctx.lineTo(0,13);ctx.moveTo(-6,13);ctx.lineTo(6,13);ctx.stroke();ctx.restore();
    ctx.fillStyle='#010002';ctx.beginPath();ctx.roundRect(144.5,15,131,38.5,20);ctx.fill()
 }
 function draw(t){
   const tick=Math.max(0,Math.round((t+1.1125)*rate));if(tick<sim.tick)sim=state();
   while(sim.tick<tick)sim.step();
   ctx.setTransform(canvas.width/420,0,0,canvas.height/914,0,0);ctx.fillStyle='#09060c';ctx.fillRect(0,0,420,914);
   const s=sim.pose(0);cloud(s);controls(s);
 }
 return {draw,input:(kind,x,y,t)=>sim.input(kind,x,y),reset:()=>{sim=state()}}
};
})();
