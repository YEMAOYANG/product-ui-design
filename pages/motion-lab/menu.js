/* Six-way press menu. Web rendition from measured SwiftUI motion and Metal lighting.
   Reference: https://stringers.io/motion/?m=aurora-radial-pie-menu */
(() => {
  "use strict";
  const tau = 2*Math.PI, sixth = tau/6, ratio = 640/402, offset = 0.83333;
  const names = ["Reply","Copy","Pin","Share","Archive","Like"];
  const results = ["Replied","Copied","Pinned","Shared","Archived","Liked"];
  const axes = names.map((_, i)=>i*sixth - tau/4);
  const unit = n=>Math.max(0,Math.min(1,n));
  const from = (angle,center)=>center+Math.atan2(Math.sin(angle-center),Math.cos(angle-center));
  const all = f=>axes.map(f);
  const hz = 240;
  const spring = (x=0)=>({x,v:0});
  function tune(s,goal,period,z){
    const k=tau/period;
    s.v += k*((goal-s.x)*k - 2*z*s.v)/hz;
    s.x += s.v/hz;
  }
  const make=()=>({
    down:false,sel:-1,last:-1,picked:5,previous:5,press:-1e4,release:-1e4,
    expansion:all(()=>spring()),push:all(()=>spring()),
    theta:spring(-2.4),flare:spring(.3),orbit:spring(30),spot:spring(),glow:spring(),
    width:spring(23),height:spring(23),a:spring(-2.62),r:spring(),touch:spring(),
    label:spring(),success:spring(),cross:spring(1),change:spring(1),time:0
  });
  // The native recording starts mid-gesture. Use one warm loop; sample the
  // spring state into a random-access timeline that can be scrubbed backwards.
  function step(s,u,manual){
    const t=s.time=u, phase=u%5.5;
    const press=manual?manual.held:(phase>.4&&phase<3.55);
    const cursor=manual?press:(phase>.05&&phase<3.62);
    let a=s.a.x, r=s.r.x;
    if(manual){
      if(press){
        r=Math.min(104,Math.hypot(manual.x,manual.y));
        if(r>8) a=from(Math.atan2(manual.y,manual.x),a);
      }
    }else{
      if(phase<.05){
        s.a=spring(-150*tau/360);
        s.r=spring(0);
      }
      a=(phase<1.72?-150:phase<2.36?-30:phase<2.96?88:30)*tau/360;
      r=phase<1.05?0:phase<1.72?66:phase<2.36?70:phase<2.96?68:72;
    }
    tune(s.a,a,manual?.10:.46,manual?1:.86);
    tune(s.r,r,manual?.09:.414,.95);
    tune(s.touch,cursor?(press?.86:1.12):0,.28,.72);
    if(press!==s.down){
      if(press){s.last=s.sel=-1;s.press=u}
      else {s.release=u;s.last=s.sel}
      s.down=press;
    }
    const dt=t-s.press, elapsed=t-s.release;
    if(press){
      const sel=dt>.12 && s.r.x>28 ? ((Math.round((s.a.x+tau/4)/sixth)%6)+6)%6 : -1;
      if(sel!==s.sel && sel>=0){
        s.change=spring();s.previous=s.picked;s.picked=sel;
      }
      s.sel=sel;
    }
    const active=press?s.sel:s.last, hold=!press&&active>=0;
    let maximum=0, sum=0;
    for(let i=0;i<6;i++){
      const gap=Math.abs(active-i),d=Math.min(gap,6-gap);
      const delay=active<0?i*.03:d?.02+.05*(3-d):.27;
      const open=press?dt>.05+.042*i:(elapsed<delay&&s.release>0);
      const o=s.expansion[i],hit=i===active&&(press||elapsed<.27);
      tune(o,+open,open?.46:.34,open?.60:.86);
      if(o.x<0)o.x=o.v=0;
      const move=hit?(press?1:1.5):(press&&d===1&&active>=0?-.12:0);
      tune(s.push[i],move,hit?.26:.38,.58);
      maximum=Math.max(maximum,o.x);
      sum+=o.x;
    }
    const aim=(press||elapsed<.4)?(active>=0?from(axes[active],s.theta.x):s.theta.x):s.theta.x+.25;
    const burst=hold&&elapsed<.45;
    tune(s.theta,aim,press?.55:1.6,.62);
    tune(s.flare,press?(active<0?.62:1):burst?1.7:hold&&elapsed<1.5?.62:.42,burst?.3:.75,.8);
    tune(s.orbit,27+59*unit(.12*maximum+.88*sum/6),.14,.85);
    tune(s.spot,+(active>=0&&(press||elapsed<1.3)),.7,.9);
    const ok=hold&&elapsed>.36&&elapsed<1.52;
    const idle=press?(dt<.09?18:30):23;
    tune(s.width,ok?58:idle,ok?.42:.4,ok?.62:.68);
    tune(s.height,ok?21:idle,.36,.6);
    tune(s.glow,+(hold&&elapsed>.2&&elapsed<1.4),.45,.8);
    tune(s.label,+(press&&active>=0),.25,.9);
    tune(s.success,+(ok&&elapsed>.44&&elapsed<1.42),ok?.42:.24,.78);
    tune(s.cross,+(!press&&(!hold||elapsed>1.62)),.35,.8);
    tune(s.change,1,.32,.72);
  }
  const copy=o=>JSON.parse(JSON.stringify(o));
  let timeline=null;
  function at(t){
    if(!timeline){
      const phaseStart=Math.round(offset*hz);
      const sim=make();
      timeline=[];
      for(let i=1;i<=1320+phaseStart+1320;i++){
        step(sim,i/hz,null);
        if(i>=1320+phaseStart&&i%2===0)timeline.push(copy(sim));
      }
    }
    return timeline[Math.min(timeline.length-1,Math.max(0,2*Math.floor(t*60+1e-6)))];
  }
  const fragment = `#version 300 es
  precision highp float;
  out vec4 outColor;
  uniform vec2 dims;
  uniform vec4 lightData, centerData;
  uniform float phase, elapsed;
  uniform vec4 petals[6]; // anchor, expansion, lift
  float sat(float x){return clamp(x,0.,1.);}
  float hash(vec3 p){
    vec3 v=fract(p*vec3(.1031,.103,.0973));
    v+=dot(v,v.yxz+33.33);
    return fract(v.z*(v.x+v.y));
  }
  float plane(vec2 i,vec2 f,float z){
    vec3 q=vec3(i,z);
    vec4 a=vec4(hash(q),hash(q+vec3(1,0,0)),hash(q+vec3(0,1,0)),hash(q+vec3(1,1,0)));
    vec2 b=mix(a.xz,a.yw,f.x);
    return mix(b.x,b.y,f.y);
  }
  float field(vec2 p,float period,float shift){
    vec3 v=vec3(p,mod(phase*period+shift,period)), f=fract(v), b=floor(v);
    f=f*f*f*(10.+f*(6.*f-15.));
    return mix(plane(b.xy,f.xy,b.z),plane(b.xy,f.xy,mod(b.z+1.,period)),f.z);
  }
  vec3 spectrum(float a){
    vec3 k=mix(vec3(.2,1,.56),vec3(.05,.70,.82),smoothstep(0.,.33,a));
    k=mix(k, vec3(.36,.24,.95),smoothstep(.33,.68,a));
    return mix(k,vec3(.95,.22,.55),smoothstep(.68,1.,a));
  }
  vec2 lightDir;
  float angularSq(vec2 v){float a=acos(clamp(dot(v,lightDir),-1.,1.));return a*a;}
  vec3 beams(vec2 p){
    float r=max(1.,length(p));vec2 v=p/r;
    float focus=mix(.42,exp(-angularSq(v)/.62),lightData.w);
    vec3 total=vec3(0);
    for(int i=0;i<3;i++){
      float j=float(i), ripple=field(1.5*v+5.3*j,2.,j*3.)-.5;
      float d=r-lightData.z-5.-17.*j-ripple*(16.+26.*j);
      if(d<=-9.)continue;
      vec2 uv=v+vec2(-v.y,v.x)*ripple*.5;
      float b=field(uv*(4.+j),3.,0.),grain=field(uv*(19.+8.*j),4.,0.);
      float fall=max(d,0.)/((16.+66.*focus)*(.45+b)*(.55+.45*lightData.y));
      float strength=(1.-.2*j)*pow(b,1.6)*(.45+1.1*grain)*smoothstep(-9.,3.,d)*exp(-fall);
      total+=spectrum(fall*.55+j*.07)*strength;
    }
    return lightData.y*(.2+1.35*focus)*total;
  }
  float roundIntersection(float a,float b,float edge){
    float f=max(0.,edge-abs(a-b));
    return max(a,b)+.25*f*f/edge;
  }
  float segment(vec2 p,vec4 pet){
    vec2 n=pet.xy;
    float x=dot(p,n)-pet.w*7.;
    float y=abs(dot(p,vec2(-n.y,n.x)));
    float r=length(vec2(x,y));
    float edge=roundIntersection(r-(18.+66.*pet.z), .8660254*y-.5*x+2.2,15.);
    float d=roundIntersection(6.+30.*pet.z-r,edge,10.);
    return x<0.?max(d,6.):d;
  }
  float capsule(vec2 p){
    return length(vec2(max(abs(p.x)-max(centerData.x-centerData.y,0.),0.),p.y))-centerData.y;
  }
  float tilt(vec2 n,vec2 source){return sat(dot(n,source)*.5+.5);}
  vec3 glass(vec2 p,vec2 n,float d,vec4 pet){
    float k=sat(1.+d/9.), rim=pow(k,7.),l=k*k;
    vec3 ink=vec3(.03,.042,.066)+vec3(.02,.03,.042)*sat(.4-p.y/80.);
    ink+=beams(p+34.*l*n)*(.1+.85*l);
    ink+=rim*(spectrum(.12)*pow(tilt(n,lightDir),3.)*.55*lightData.y+
              vec3(.80,.90,1.)*.42*pow(tilt(n,normalize(vec2(-.45,-.9))),2.)+vec3(.03,.036,.048));
    if(pet.w<=0.)return ink;
    float progress=sat((length(p)-pet.w*7.-6.-30.*pet.z)/(12.+36.*pet.z));
    vec2 v=normalize(p);
    float cloud=.6*field(v*11.,5.,0.)+.4*field(v*27.,7.,0.);
    vec3 shine=mix(vec3(.8,1.,.9),spectrum(progress*.62+(cloud-.5)*.25),smoothstep(-.1,.75,progress));
    shine*=1.75+.9*(cloud-.4)+.9*exp(-elapsed*7.);
    shine+=rim*.9*pow(sat(-n.y),1.5);
    shine*=1.-.35*rim*sat(n.y);
    return mix(ink,shine,smoothstep(0.,1.,pet.w));
  }
  vec3 core(vec2 p,float d){
    vec2 n=normalize(vec2(capsule(p+vec2(.6,0)),capsule(p+vec2(0,.6)))-d+.00001);
    float k=sat(1.+d/10.),rim=pow(k,7.),l=k*k;
    vec3 b=vec3(.022,.032,.052)+vec3(.03,.045,.06)*sat(.25-p.y/30.);
    b+=beams(p+n*(12.+l*30.))*(.06+.8*l);
    b+=spectrum(.12)*rim*pow(tilt(n,lightDir),3.)*(.35+.5*lightData.y);
    b+=vec3(.85,.93,1.)*rim*pow(tilt(n,normalize(vec2(-.35,-.95))),2.)*.6;
    b+=spectrum(.2+.5*sat(.5*p.x/centerData.x+.5))*centerData.z*(.1+.5*l);
    return b;
  }
  void main(){
    vec2 p=(gl_FragCoord.xy/dims-.5)*vec2(402.,-226.125)-vec2(0.,.63);
    vec2 pt=p+vec2(201.,437.);
    lightDir=vec2(cos(lightData.x),sin(lightData.x));
    vec3 color=mix(vec3(.01,.017,.034),vec3(.004,.007,.016),sat(length(p/vec2(230,150))));
    vec2 tile=floor(pt/9.);
    float star=hash(vec3(tile,3.));
    if(star>.93){
      vec2 center=vec2(hash(vec3(tile,5.)),hash(vec3(tile,8.)))*.7+.15;
      float blink=.55+.45*sin(phase*6.283185*(1.+floor(3.*hash(vec3(tile,1.))))+star*90.);
      color+=vec3(.75,.85,1.)*(1.-smoothstep(0.,.1,length(fract(pt/9.)-center)))*(star-.93)*9.*blink;
    }
    color+=beams(p);
    float r=length(p);
    if(elapsed<3.){
      float radius=330.-260.*exp(-2.6*elapsed),f=(r-radius)/(3.+radius*.07);
      color+=spectrum(.15+r/330.)*exp(-f*f)*exp(-3.4*elapsed)*smoothstep(0.,.05,elapsed)*1.3*(.25+.9*exp(-angularSq(normalize(p))/1.2));
    }
    if(r<160.){
      vec4 chosen=petals[0];
      float d=1e4, glow=0.,shade=0.;
      for(int i=0;i<6;i++){
        vec4 pet=petals[i];float a=segment(p,pet);
        if(a<d){d=a;chosen=pet;}
        float oc=sat(pet.z);
        shade=max(shade,oc*exp(-max(a,0.)/7.));
        glow+=oc*sat(pet.w)*exp(-max(a,0.)/9.);
      }
      color=color*(1.-.62*shade)+spectrum(.08)*glow*.34;
      if(d<.5){
        vec2 n=normalize(vec2(segment(p+vec2(.6,0),chosen),segment(p+vec2(0,.6),chosen))-d+.00001);
        color=mix(color,glass(p,n,d,chosen),1.-smoothstep(-.4,.4,d));
      }
      d=capsule(p);
      color=color*(1.-.55*exp(-max(d,0.)/5.))+spectrum(.1)*exp(-max(d,0.)/12.)*centerData.z*.34;
      if(d<.5) color=mix(color,core(p,d),1.-smoothstep(-.4,.4,d));
    }
    outColor=vec4(1.-exp(-color*1.35),1.);
  }`;
  function gpu(){
    const layer=document.createElement('canvas');
    layer.width=640; layer.height=360;
    const gl=layer.getContext('webgl2',{alpha:false,antialias:false,depth:false});
    if(!gl)return null;
    const prog=gl.createProgram();
    function shader(kind,code){
      const s=gl.createShader(kind);gl.shaderSource(s,code);gl.compileShader(s);
      if(!gl.getShaderParameter(s,gl.COMPILE_STATUS))throw Error(gl.getShaderInfoLog(s));
      gl.attachShader(prog,s);
    }
    shader(gl.VERTEX_SHADER,`#version 300 es
    void main(){gl_Position=vec4(gl_VertexID==1?3.:-1.,gl_VertexID==2?3.:-1.,0.,1.);}`);
    shader(gl.FRAGMENT_SHADER,fragment);
    gl.linkProgram(prog);
    if(!gl.getProgramParameter(prog,gl.LINK_STATUS))throw Error(gl.getProgramInfoLog(prog));
    gl.useProgram(prog);
    const param=k=>gl.getUniformLocation(prog,k);
    const a=param('lightData'),b=param('centerData'),c=param('phase'),d=param('elapsed'),e=param('petals[0]');
    gl.uniform2f(param('dims'),layer.width,layer.height);
    return (ctx,s,geometry,fire)=>{
      if(gl.isContextLost())return false;
      gl.uniform4f(a,s.theta.x,s.flare.x,s.orbit.x,unit(s.spot.x));
      gl.uniform4f(b,s.width.x,s.height.x,s.glow.x,0);
      gl.uniform1f(c,(s.time%5.5)/5.5);
      gl.uniform1f(d,fire);
      gl.uniform4fv(e,geometry);
      gl.drawArrays(gl.TRIANGLES,0,3);
      ctx.drawImage(layer,0,0,640,360);
      return true;
    };
  }
  function simple(ctx,s,geo,fire){
    ctx.fillStyle='#04050b';ctx.fillRect(-210,-120,420,240);
    ctx.save();
    ctx.globalCompositeOperation='lighter';
    for(let i=0;i<160;i++){
      const a=i*tau/160;
      const reach=(1-unit(s.spot.x))*.42+unit(s.spot.x)*Math.exp(-Math.pow(from(a,s.theta.x)-s.theta.x,2)/.62);
      const op=unit((.11+.89*reach)*s.flare.x*(.6+.3*Math.sin(i*8+s.time)+.18*Math.cos(i*5+s.time*3)));
      const r=s.orbit.x+5*Math.cos(a*9+s.time), h=r+36+134*reach;
      ctx.save();ctx.rotate(a);
      const g=ctx.createLinearGradient(r,0,h,0);
      for(const [x,rgb] of [[0,"43,241,142"],[.29,"17,221,247"],[.57,"94,60,215"],[.94,"242,40,129"]])g.addColorStop(x,'rgba('+rgb+','+(1-x)*op+')');
      g.addColorStop(1,'transparent');ctx.fillStyle=g;ctx.beginPath();
      ctx.moveTo(r,-2);ctx.lineTo(h,-h*.022);ctx.lineTo(h,h*.022);ctx.lineTo(r,2);ctx.fill();ctx.restore();
    }
    ctx.restore();
    const paint=(w,lit)=>{
      ctx.shadowColor='#63ffdf';ctx.shadowBlur=lit?22:3;
      let g=ctx.createLinearGradient(0,0,w,0);
      g.addColorStop(0,lit?'#fafffd':'#070a11');g.addColorStop(.7,lit?'#72ffe4':'#0e1522');g.addColorStop(1,lit?'#9578fe':'#141d27');
      ctx.fillStyle=g;ctx.fill();ctx.lineWidth=.6;ctx.strokeStyle=lit?'#cff':'#38645f';ctx.stroke();
    };
    axes.forEach((_,i)=>{
      const [x,y,o,l]=geo.slice(4*i,4*i+4);
      if(o<.1)return;
      ctx.save();ctx.rotate(Math.atan2(y,x));ctx.translate(7*l,0);ctx.scale(o,o);
      ctx.beginPath();ctx.moveTo(36,-10);ctx.quadraticCurveTo(31,-15,43,-21);
      ctx.lineTo(60,-31);ctx.quadraticCurveTo(73,-38,78,-29);
      ctx.arc(0,0,84,-.35,.35);ctx.quadraticCurveTo(73,38,60,31);ctx.lineTo(43,21);
      ctx.quadraticCurveTo(31,15,36,10);ctx.closePath();paint(85,l>.48);ctx.restore();
    });
    ctx.save();ctx.beginPath();ctx.roundRect(-s.width.x,-s.height.x,s.width.x*2,s.height.x*2,s.height.x);
    paint(s.width.x,false);ctx.restore();
  }
  const icons=[
    "M-8 -1 Q-9 0 -8 1 L-1 7 Q1 8 1 6 L1 3 Q7 3 8 7 C10 0 7 -4 1 -4 L1 -6 Q1 -9 -1 -7 Z",
    "M-2 -4 H6 Q8 -4 8 -2 V6 Q8 8 6 8 H-2 Q-4 8 -4 6 V-2 Q-4 -4 -2 -4 Z M-4 4 H-6 Q-8 4 -8 2 V-6 Q-8 -8 -6 -8 H2 Q4 -8 4 -6 V-4",
    "M-5 -9 H5 Q6 -9 5 -7 L3 -5 V-1 L6 2 Q7 4 5 4 H1 L.5 10 H-.5 L-1 4 H-5 Q-7 4 -6 2 L-3 -1 V-5 L-5 -7 Q-6 -9 -5 -9",
    "M-4 -3 H-5 Q-7 -3 -7 -1 V7 Q-7 9 -5 9 H5 Q7 9 7 7 V-1 Q7 -3 5 -3 H4 M0 3 V-9 M-3 -6 L0 -9 3 -6",
    "M-7 -7 H7 Q8 -7 8 -6 V-4 H-8 V-6 Q-8 -7 -7 -7 Z M-7 -2 H7 V6 Q7 8 5 8 H-5 Q-7 8 -7 6 Z M-3 -1 V1 H3 V-1 Z",
    "M0 -5 C-3 -10 -9 -7 -9 -2 Q-9 2 0 8 Q9 2 9 -2 C9 -7 3 -10 0 -5 Z"
  ].map(d=>new Path2D(d));
  function details(ctx,s,geo){
    ctx.lineCap='round';ctx.lineJoin='round';
    axes.forEach((a,i)=>{
      const [x,y,o,l]=geo.slice(4*i,4*i+4);
      if(o<.45)return;
      const r=12+49.5*o+7*l,z=(.35+.65*o)*(1+.2*l),k=unit(l),alpha=unit((o-.45)*2);
      ctx.save();ctx.translate(x*r,y*r);ctx.scale(z,z);ctx.rotate(1.4*(o-1));
      ctx.globalAlpha=alpha*alpha*(3-2*alpha)*(.86+.14*k);
      ctx.fillStyle=ctx.strokeStyle='rgb('+(219-216*k)+','+(235-209*k)+','+(250-219*k)+')';
      if(i===1||i===3){ctx.lineWidth=1.65;ctx.stroke(icons[i])}
      else ctx.fill(icons[i],'evenodd');
      ctx.restore();
    });
    const cross=unit(s.cross.x);
    ctx.save();ctx.globalAlpha=cross;ctx.rotate((1-cross)*tau/4);ctx.scale(cross,cross);ctx.strokeStyle='white';ctx.lineWidth=1.7;
    ctx.beginPath();ctx.moveTo(-6,0);ctx.lineTo(6,0);ctx.moveTo(0,-6);ctx.lineTo(0,6);ctx.stroke();ctx.restore();
    ctx.textAlign="center";ctx.textBaseline='middle';ctx.fillStyle='white';ctx.font="600 14px 'Segoe UI', Arial";
    const k=unit(s.change.x);
    if(s.label.x>.01){
      ctx.save();const z=.8+.2*s.label.x;ctx.scale(z,z);
      for(let i=0;i<2;i++){
        const f=i?1-k:k;
        ctx.globalAlpha=unit(s.label.x)*unit(i?1.3*k:1-1.6*k);
        ctx.filter=f>.04?'blur('+(f*10)+'px)':'none';
        ctx.fillText(names[i?s.picked:s.previous],0,1.1+(i?1:-1)*10*f);
      }
      ctx.restore();
    }
    const ok=unit(s.success.x);
    if(ok>.01){
      ctx.save();ctx.globalAlpha=ok;ctx.font="600 16px 'Segoe UI', Arial";
      const name=results[s.last>=0?s.last:2], left=-10-ctx.measureText(name).width/2;
      if(ok<.9)ctx.filter='blur('+((1-ok)*12)+'px)';
      ctx.fillText(name,10+8*(1-ok),1);ctx.beginPath();ctx.moveTo(left,0);
      ctx.lineTo(left+5,5);ctx.lineTo(left+13,-5);
      ctx.strokeStyle='#8effcc';ctx.lineWidth=2.6;ctx.setLineDash([20*unit(ok*1.15-.1),40]);ctx.stroke();ctx.restore();
    }
    if(s.touch.x>.01){
      const v=Math.min(.28,Math.hypot(s.r.v,s.a.v*s.r.x)/1600),scale=s.touch.x;
      ctx.save();ctx.rotate(s.a.x);ctx.translate(s.r.x+26*unit(s.r.x/66),0);ctx.scale(scale*(1-v*.5),scale*(1+v));
      ctx.globalAlpha=unit(scale*1.2)*(s.down?.9:1);ctx.beginPath();ctx.arc(0,0,11.9,0,tau);ctx.fillStyle='rgba(255,255,255,.2)';ctx.strokeStyle='rgba(255,255,255,.65)';ctx.lineWidth=1.2;
      ctx.shadowColor='rgba(0,0,0,.4)';ctx.shadowBlur=10;ctx.fill();ctx.stroke();ctx.restore();
    }
  }
  let renderer;
  window.effects.menu=canvas=>{
    const c=canvas.getContext("2d");
    if(renderer===undefined){try{renderer=gpu()}catch(e){console.warn(e);renderer=null}}
    let live=null,clock=0,touch=null;
    function advance(t){
      const count=Math.max(0,Math.round((t-clock)*hz));
      for(let i=0;i<Math.min(count,hz*2);i++)step(live,live.time+1/hz,touch);
      clock+=count/hz;
    }
    return {
      reset(){live=null;touch=null},
      input(type,x,y,t){
        if(!live){
          live=copy(at(t));
          clock=t;touch={held:false,x:0,y:0};
        }else advance(t);
        touch.x=(x-320)/ratio;touch.y=(y-180)/ratio;
        if(type==="down"){
          touch.held=true;live.down=false;live.last=-1;live.sel=-1;
          live.r=spring();live.a=spring(Math.atan2(touch.y,touch.x));
        }
        if(type==="cancel")live.sel=-1;
        if(type==="up"||type==="cancel")touch.held=false;
      },
      draw(t){
        if(live)advance(t);
        const s=live||at(t),geo=new Float32Array(24);
        axes.forEach((a,i)=>{
          const o=s.expansion[i].x,r=a+1.15*(o-1);
          geo.set([Math.cos(r),Math.sin(r),o,s.push[i].x],4*i);
        });
        const fire=!s.down&&s.last>=0?s.time-s.release:9;
        c.save();c.setTransform(canvas.width/640,0,0,canvas.height/360,0,0);
        const ok=renderer&&renderer(c,s,geo,fire);
        c.translate(320,181);c.scale(ratio,ratio);
        if(!ok)simple(c,s,geo,fire);
        details(c,s,geo);c.restore();
      }
    };
  };
})();
