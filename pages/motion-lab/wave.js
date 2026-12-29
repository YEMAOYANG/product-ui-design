// Liquid Wave Fill Counter | independent Canvas / WebGL rendering for Motion Lab.
// Motion reference: https://stringers.io/motion/?m=liquid-wave-fill-counter
(() => {
const W=402,H=874,N=112,dt=1/240,step=W/(N-1),tau=2*Math.PI;
const clamp=(x,a=0,b=1)=>Math.max(a,Math.min(b,x)),mix=(a,b,t)=>a+(b-a)*t;
const levelFor=n=>.73-.115*(n-2);
const make=(w,h)=>Object.assign(document.createElement('canvas'),{width:w,height:h});
class Spring{
  constructor(x,omega,z){Object.assign(this,{x,to:x,v:0,omega,z});}
  tick(){this.v+=dt*this.omega*(this.omega*(this.to-this.x)-2*this.z*this.v);this.x+=dt*this.v;}
}
class Pool{
  constructor(){
    this.seed=972389;this.count=this.prev=this.aim=2;this.i=this.drain=0;
    this.y=new Spring(.73,7.2,.46);this.p=new Spring(1,10.5,.86);this.hop=new Spring(0,15,.42);this.tap=new Spring(0,36,.6);
    this.surface=new Float64Array(N);this.speed=this.surface.slice();this.acc=this.surface.slice();this.fields=new Float32Array(2*N);
    this.bubbles=[];this.drops=[];this.sprays=[];this.down=null;this.script=true;
    for(let i=0;i<7;i++)this.bubble(this.rand(30,370),this.rand(660,860),this.rand(1.6,4.5));
  }
  rand(a,b){this.seed=(Math.imul(this.seed,1664525)+1013904223)>>>0;return mix(a,b,this.seed/4294967296);}
  bubble(x,y,r){this.bubbles.push({x,y,r,phi:this.rand(0,45)});}
  depth(x){const k=clamp(x/step,0,N-1),a=Math.min(N-2,Math.floor(k));return this.y.x*H+mix(this.surface[a],this.surface[a+1],k-a);}
  impulse(x,strength,sigma){
    for(let i=0;i<N;i++){const s=((i*step-x)/sigma)**2;this.speed[i]+=strength*(1-.9*s)*Math.exp(-s/2);}
  }
  countTo(n){
    if(n===this.count)return;
    this.prev=this.count;this.count=n;this.p.x=this.p.v=0;this.hop.v=-330;
  }
  clear(){
    this.aim=2;this.countTo(2);this.drain=1;
    Object.assign(this.y,{omega:5.6,z:.62,to:levelFor(2)});
    this.drops=this.drops.filter(d=>!d.main);
  }
  pour(x){
    if(this.aim>=7){this.clear();return;}
    this.aim++;this.drops.push({x,y:34,vx:0,vy:0,r:15,age:0,main:true});
  }
  collide(d){
    const {r,x}=d;
    if(!d.main){this.impulse(x,26*r,r+9);return;}
    this.impulse(x,900,40);this.countTo(Math.min(7,this.count+1));
    Object.assign(this.y,{omega:7.2,z:.44,to:levelFor(this.count)});this.y.v-=.12;
    const y=this.depth(x);
    for(let j=0;j<12;j++){
      const k=j/5.5-1+this.rand(-.08,.08);
      this.drops.push({x:x+34*k,y:y-2,vx:k*this.rand(150,330),vy:this.rand(-860,-420)*(1-.3*Math.abs(k)),r:this.rand(2.4,8)});
    }
    this.sprays.push({x,at:this.i+41});
    for(let j=0;j<9;j++)this.bubble(x+this.rand(-46,46),y+this.rand(50,150),this.rand(1.8,7.5));
  }
  tick(){
    if(this.script){
      const n=this.i%1200,seq=n-24;
      if(seq>=0&&seq<864&&seq%216===0){this.tap.to=1;this.pour(W/2+[-24,30,-8,20][seq/216]);}
      if(n>=53&&n<917&&(n-53)%216===0)this.tap.to=0;
      if(n===989)this.clear();
    }
    this.i++;
    while(this.sprays.length&&this.sprays[0].at<=this.i){
      const {x}=this.sprays.shift();this.impulse(x,-1050,17);
      for(let n=0;n<3;n++)this.drops.push({x:x+this.rand(-3,3),y:this.depth(x)-6-9*n,r:7.5-1.7*n,vx:this.rand(-22,22),vy:-560-130*n});
    }
    this.tap.tick();this.y.tick();this.p.tick();this.hop.tick();this.drain=Math.max(0,this.drain-1.15*dt);
    const h=this.surface,v=this.speed,a=this.acc;
    let mean=0;
    for(let i=0;i<N;i++){
      const l=i?i-1:0,r=i===N-1?i:i+1;
      a[i]=(108900*(h[l]+h[r]-2*h[i])+700*(v[l]+v[r]-2*v[i]))/(step*step)-16*h[i]-1.9*v[i];
      if(this.drain)a[i]+=1500*this.drain*Math.exp(-Math.pow((i/(N-1)-.5)/.13,2));
    }
    for(let i=0;i<N;i++){v[i]+=a[i]*dt;h[i]+=v[i]*dt;mean+=h[i];}
    for(let i=0;i<N;i++)h[i]-=.02*mean/N;
    const hits=[];
    this.drops=this.drops.filter(d=>{
      if(d.main&&(d.age+=dt)<.2){d.y=36+26*(5*d.age)**2;d.vy=1200*d.age;}
      else{d.vy+=(d.main?3900:2500)*dt;d.y+=d.vy*dt;d.x+=d.vx*dt;}
      if(d.vy>0&&d.y>this.depth(d.x)+.4*d.r){hits.push(d);return false;}
      return d.x>=-20&&d.x<=W+20;
    });
    for(const d of hits)this.collide(d);
    this.bubbles=this.bubbles.filter(b=>{b.y-=(34+15*b.r)*dt;b.x+=16*Math.sin(this.i*dt*3.4+b.phi)*dt;return b.y>=this.depth(b.x)+b.r;});
    if(this.bubbles.length<8)this.bubble(this.rand(24,W-24),H+10,this.rand(1.4,4.6));
  }
  heights(){
    const t=this.i*dt*tau/5;
    for(let i=0;i<N;i++){
      const u=i/(N-1);
      this.fields[i*2]=this.surface[i]+5.5*Math.sin(6.6*u-t*3)+3.2*Math.sin(11.7*u+t*4);
      this.fields[i*2+1]=.275*this.surface[N-1-i]+.35*this.surface[i]+5*Math.sin(u*5.4+t*2+1.4)+2.4*Math.sin(13*u-t*3);
    }
  }
}
const fragment=`#version 300 es
precision highp float;
out vec4 finalColor;
uniform sampler2D ink;
uniform vec2 cols[112];
uniform vec4 spray[48];
uniform int n;
uniform float level,clockT,blurR;
const vec2 size=vec2(402.,874.);
float hash(float x){return fract(sin(x*12.9898)*43758.5453);}
float noise1(float v){return mix(hash(floor(v)),hash(floor(v)+1.),smoothstep(0.,1.,fract(v)));}
float sat(float x){return clamp(x,0.,1.);}
float edge(float d){return 1.-smoothstep(-.7,.7,d);}
float blendD(float x,float y,float k){float h=max(k-abs(x-y),0.);return min(x,y)-h*h/(4.*k);}
float field(vec2 xy){
  vec2 p=mod(xy*6.28318,6.28318)-250.,s=p;
  float z=1.;
  for(int k=1;k<=4;k++){
    float b=(clockT*.55+12.)*(1.-3.5/float(k));
    s=p+vec2(cos(b-s.x)+sin(b+s.y),sin(b-s.y)+cos(b+s.x));
    z+=inversesqrt(dot(p*.005/vec2(sin(s.x+b),cos(s.y+b)),p*.005/vec2(sin(s.x+b),cos(s.y+b))));
  }
  return sat(pow(abs(1.17-pow(z*.25,1.4)),8.));
}
vec3 mask(vec2 xy){return texture(ink,xy/size).rgb;}
float digit(vec2 p){float w=mix(.5,.075,sat(blurR/5.));return smoothstep(.5-w,.5+w,mask(p).r);}
void main(){
 vec2 p=vec2(gl_FragCoord.x,914.-gl_FragCoord.y)*size/vec2(420.,914.);
 float phase=clockT;
 float px=p.x*111./402.,j=floor(px+.5),u=px-j;
 vec2 l=cols[max(0,int(j)-1)],a=cols[int(j)],r=cols[min(111,int(j)+1)];
 vec2 both=level+l*.5*(.5-u)*(.5-u)+a*(.75-u*u)+r*.5*(.5+u)*(.5+u);
 float tang=(l.x*(u-.5)-2.*u*a.x+r.x*(.5+u))*(111./402.);
 float front=both.x,rear=both.y-15.,dist=(front-p.y)*inversesqrt(1.+tang*tang);
 float d=dist,nearD=10000.;vec2 bead=vec2(1.);
 if(d>-3.){
   for(int i=0;i<n;i++){
    vec4 q=spray[i];vec2 z=p-q.xy;
    if(abs(z.x)>q.z+30.||abs(z.y)>q.z+q.w+30.) continue;
    float sep=length(z)-q.z;
    if(q.w>q.z*.9){
       float dy=.9*q.z/q.w, dx=sqrt(1.-dy*dy);
       float v=-z.y*dx-abs(z.x)*dy;
       if(v>dx*q.w) sep=length(z+vec2(0.,q.w))-.1*q.z;
       else if(v>0.) sep=dot(vec2(abs(z.x),-z.y),vec2(dx,dy))-q.z;
    }
    if(sep<nearD){nearD=sep;bead=z/q.z;}
    d=blendD(d,sep,min(26.,2.2*q.z));
   }
 }
 float v=p.y/874.;
 vec3 col=mix(vec3(1.,.973,.93),vec3(1.,.86,.755),smoothstep(.0,.85,v));
 col+=vec3(.1,.035,-.02)*exp(-length(p-vec2(330.,level-40.))*.006467);
 float num=digit(p);
 vec3 red=mix(vec3(1.,.44,.27),vec3(.93,.19,.20),smoothstep(.27,.63,v));
 red+=vec3(.35,.28,.2)*sat(num-digit(p-vec2(1.6,2.6)));
 red=mix(red,vec3(.62,.3,.55),.55*exp(-max(front-p.y,0.)/34.));
 col=mix(col*(1.-.07*mask(p-vec2(0.,12.)).r),red,num);
 col=mix(col,vec3(.42,.22,.20),mask(p).b*.8);
 if(p.y>rear-1.&&dist>-.7){
   float k=sat((p.y-rear)/max(front-rear,1.));
   vec3 film=mix(vec3(.80,.975,.95),vec3(.28,.83,.84),k);
   film+=.55*smoothstep(.38,.62,noise1(p.x*.055+k*2.+phase*1.5)*noise1(p.x*.021-phase*.9+k*3.));
   film=mix(film,red*.75+.25,num*.62*(1.-k*.5));
   col=mix(col,film,.9*edge(rear-p.y))+.45*exp(-abs(p.y-rear)/1.1);
 }
 if(d<.7){
  vec3 water;
  if(dist<0.){
   float dep=p.y-front;
   water=mix(vec3(.13,.82,.8),vec3(.02,.5,.77),smoothstep(0.,227.24,dep));
   water=mix(water,vec3(.035,.17,.5),smoothstep(139.84,646.76,dep));
   float k=p.x+dep*.36;
   float ray=noise1(k*.022+phase*.25)*noise1(k*.051-phase*.33);
   water+=vec3(.14,.288,.248)*smoothstep(.22,.75,ray)*exp(-dep/290.);
   float shine=field(vec2(p.x,p.y*1.35-level*.7)/330.);
   water+=vec3(.198,.342,.306)*shine*exp(-dep/210.);
   float ramp=smoothstep(0.,26.,dep);
   vec2 q=p+ramp*vec2(4.+2.8*sin(p.y*.042+phase*2.6),-3.+2.*cos(p.x*.03+phase*1.9));
   q.x+=16.*tang*exp(-dep/90.);
   float g=digit(q);
   vec3 ice=mix(vec3(1.,.99,.95),vec3(.6,.9,.95),smoothstep(0.,330.,dep));
   ice+=shine*.25*exp(-dep/260.)+.2*sat(g-digit(q-vec2(2.,3.)));
   ice-=vec3(.30,.10,.05)*sat(g-digit(q+vec2(1.5,4.)));
   water*=1.-.2*mask(q-vec2(6.,20.)).r*(1.-g);
   water=mix(water,ice,.96*vec3(digit(q+vec2(2.2,0.)),g,digit(q-vec2(2.2,0.))));
   water=mix(water,vec3(.93,1.,.99),.85*mask(q).b);
   water+=vec3(.315,.4125,.315)*exp(-dep/13.);
  }else{
   water=mix(vec3(.55,.97,.92),vec3(.05,.62,.8),smoothstep(-1.6,1.,bead.y+.35*bead.x));
   water+=.95*(1.-smoothstep(.12,.34,length(bead+vec2(.32,.36))));
   water+=vec3(.35,.5,.45)*smoothstep(.55,1.,length(bead))*smoothstep(.1,.9,bead.y);
  }
  water+=(.55+.45*sat(.5-tang*2.))*exp(-abs(d+1.2)/1.25)*(1.-smoothstep(2.,20.,dist))*.8;
  col=mix(col,water,edge(d));
 }
 finalColor=vec4(clamp((col-.5)*1.019+.494,0.,1.),1.);
}`;
function renderer(){
 const c=make(420,914),gl=c.getContext("webgl2",{alpha:false,antialias:false,preserveDrawingBuffer:false});
 if(!gl)return null;
 const p=gl.createProgram();
 function attach(type,code){const a=gl.createShader(type);gl.shaderSource(a,code);gl.compileShader(a);if(!gl.getShaderParameter(a,gl.COMPILE_STATUS))throw Error(gl.getShaderInfoLog(a));gl.attachShader(p,a);}
 attach(gl.VERTEX_SHADER,`#version 300 es
 void main(){gl_Position=vec4(gl_VertexID==1?3.:-1.,gl_VertexID==2?3.:-1.,0.,1.);}`);
 attach(gl.FRAGMENT_SHADER,fragment);gl.linkProgram(p);if(!gl.getProgramParameter(p,gl.LINK_STATUS))throw Error(gl.getProgramInfoLog(p));gl.useProgram(p);
 const loc={};for(const key of ['cols','spray','n','level','clockT','blurR'])loc[key]=gl.getUniformLocation(p,key);
 const tex=gl.createTexture(),data=new Float32Array(48*4);
 gl.bindTexture(gl.TEXTURE_2D,tex);
 for(const id of [gl.TEXTURE_MAG_FILTER,gl.TEXTURE_MIN_FILTER])gl.texParameteri(gl.TEXTURE_2D,id,gl.LINEAR);
 for(const id of [gl.TEXTURE_WRAP_S,gl.TEXTURE_WRAP_T])gl.texParameteri(gl.TEXTURE_2D,id,gl.CLAMP_TO_EDGE);
 return (state,img,b)=>{
   if(gl.isContextLost())return null;
   const count=Math.min(state.drops.length,48);
   for(let i=0;i<count;i++){
     const q=state.drops[i],f=q.main?clamp(q.age/.18,.25,1):1;
     data.set([q.x,q.y,q.r*f,q.main?19*f+15*clamp(q.vy/1500):clamp((Math.abs(q.vy)-260)/60,0,5)],i*4);
   }
   gl.uniform2fv(loc.cols,state.fields);gl.uniform4fv(loc.spray,data);gl.uniform1i(loc.n,count);
   gl.uniform1f(loc.level,state.y.x*H);gl.uniform1f(loc.clockT,state.i*dt);gl.uniform1f(loc.blurR,b);
   gl.texImage2D(gl.TEXTURE_2D,0,gl.RGBA,gl.RGBA,gl.UNSIGNED_BYTE,img);
   gl.drawArrays(gl.TRIANGLES,0,3);
   return c;
 };
}
const shapes=[
 null,null,
 'M89 78 C89 37 139 0 202 0 C264 0 300 31 300 84 C300 124 274 143 245 171 L181 230 Q177 234 184 234 L278 234 Q307 234 307 261 Q307 289 278 289 H118 Q87 289 87 260 Q87 242 105 224 L196 138 Q232 103 232 85 C232 67 218 53 195 53 C174 53 161 64 151 84 Q141 104 119 102 Q90 102 89 78 Z',
 'M89 69 C92 29 136 0 198 0 C262 0 301 27 301 72 C301 109 273 133 241 139 L241 141 C282 142 311 168 311 205 C311 257 263 289 195 289 C129 289 80 258 80 215 C80 198 94 187 111 187 C128 187 135 193 143 206 C153 226 170 236 195 236 C225 236 241 221 241 200 C241 176 221 166 193 166 H169 Q144 166 144 142 Q144 117 169 117 H191 C217 117 232 104 232 85 C232 66 217 53 194 53 C172 53 157 64 149 79 Q137 100 116 99 Q89 99 89 69 Z',
 'M201 228 H103 Q69 228 69 197 Q69 181 86 154 L172 23 Q186 0 219 0 Q263 0 263 36 V174 H276 Q301 174 301 201 Q301 228 276 228 H263 V255 Q263 289 232 289 Q201 289 201 255 Z M201 174 V58 H199 L126 171 V174 Z',
 'M95 36 Q97 0 135 0 H265 Q294 0 294 27 Q294 54 265 54 H155 L151 115 C165 99 187 95 213 95 C269 95 302 132 302 186 C302 248 256 289 192 289 C129 289 83 260 83 224 Q83 199 114 199 Q131 199 147 216 Q164 237 192 237 C221 237 236 217 236 189 C236 160 219 144 192 144 C176 144 166 148 150 161 Q139 171 122 171 C97 171 84 159 86 137 Z',
 'M287 61 Q293 88 260 89 Q246 89 231 73 Q216 53 194 53 C158 53 141 80 140 135 C154 112 178 100 211 100 C267 100 304 137 304 192 C304 250 258 289 194 289 C119 289 78 243 78 148 C78 52 124 0 196 0 C242 0 280 24 287 61 Z M146 194 C146 220 165 238 192 238 C218 238 237 219 237 194 C237 167 218 150 192 150 C165 150 146 168 146 194 Z',
 'M112 0 H280 Q308 0 308 28 Q308 44 295 69 L193 267 Q181 289 161 289 C136 289 119 269 132 244 L232 57 H112 Q85 57 85 29 Q85 0 112 0Z'
].map(s=>s?new Path2D(s):null);
const shifts=[0,0,0,2,12,5,6,1];
function layer(paper,s,p,b){
 const c=paper.getContext('2d');c.setTransform(1,0,0,1,0,0);c.fillStyle="black";c.fillRect(0,0,W,H);
 c.save();c.filter=b>.5?'blur('+b+'px)':'none';c.translate(197,.445*H+s.hop.x);c.scale(1+.0016*s.hop.x,1-.0022*s.hop.x);
 c.fillStyle='#f00';c.translate(-197,-144.5);
 for(const [n,opacity] of [[s.prev,1-p*p],[s.count,p*(2-p)]]){
  if(opacity<=0)continue;
  c.save();c.globalAlpha=opacity;c.translate(shifts[n],0);c.fill(shapes[n],'evenodd');c.restore();
 }
 c.restore();
 c.fillStyle='#00f';c.textAlign='center';c.textBaseline='middle';c.font='600 18px "Segoe UI",Arial,sans-serif';c.fillText('glasses today',197,.655*H);
 c.font='bold 13px Arial,sans-serif';
 for(let i=2;i<=14;i++){
   const major=i%2===0,y=levelFor(i/2)*H,w=major?20:10;
   c.beginPath();c.roundRect(380-w,y-1.15,w,major?2.5:2,1.1);c.fill();
   if(i%4===0)c.fillText((i/8).toFixed(1),342,y);
 }
}
function backup(ctx,s,p){
 const body=(back)=>{
   ctx.beginPath();ctx.moveTo(0,H);
   for(let i=0;i<N;i++)ctx.lineTo(i*step,s.y.x*H+s.fields[2*i+(back?1:0)]-(back?15:0));
   ctx.lineTo(W,H);ctx.closePath();
 };
 const number=color=>{ctx.save();ctx.fillStyle=color;ctx.translate(shifts[s.count],.445*H-144.5+s.hop.x);ctx.fill(shapes[s.count],'evenodd');ctx.restore();};
 const sky=ctx.createLinearGradient(0,0,0,H);
 sky.addColorStop(0,'#fff9ef');sky.addColorStop(1,'#ffdbbd');ctx.fillStyle=sky;ctx.fillRect(0,0,W,H);number('#fc593e');
 body(true);ctx.fillStyle='#acf7ef';ctx.fill();
 body(false);const g=ctx.createLinearGradient(0,s.y.x*H,0,s.y.x*H+560);
 g.addColorStop(0,'#2fe6db');g.addColorStop(.3,'#048ece');g.addColorStop(1,'#103184');ctx.fillStyle=g;ctx.fill();
 ctx.save();ctx.clip();number('#bfeef8');ctx.restore();
 for(const d of s.drops){ctx.beginPath();ctx.arc(d.x,d.y,d.r,0,tau);ctx.fillStyle='#38d7ed';ctx.fill();}
 ctx.textAlign='center';ctx.fillStyle=s.y.x>.655?'#784333':'#fff';ctx.font='600 18px Arial';ctx.fillText('glasses today',197,.655*H);
 for(let i=2;i<=14;i++){let y=levelFor(i/2)*H;ctx.fillStyle=y>s.y.x*H?'#fff':'#744';ctx.fillRect(380-(i%2?10:20),y,i%2?10:20,2);}
}
function bubble(ctx,b){
 ctx.save();ctx.globalCompositeOperation='screen';ctx.translate(b.x,b.y);ctx.scale(b.r,b.r);
 const grad=ctx.createRadialGradient(0,0,0,0,0,1);grad.addColorStop(0,'#ffffff12');grad.addColorStop(.6,'#ffffff20');grad.addColorStop(1,'#ffffff88');
 ctx.fillStyle=grad;ctx.beginPath();ctx.arc(0,0,1,0,tau);ctx.fill();ctx.fillStyle='white';ctx.beginPath();ctx.arc(-.35,-.45,.2,0,tau);ctx.fill();ctx.restore();
}
function header(c,s,p,t){
 function round(x,y,w,h,r,color){c.fillStyle=color;c.beginPath();c.roundRect(x,y,w,h,r);c.fill();}
 c.save();
 c.textAlign='left';c.textBaseline='middle';c.font='bold 17.2px "Segoe UI",Arial,sans-serif';c.fillStyle='#6b2e24';
 c.fillText('Hydration',26,89);c.textAlign='right';
 p=1-(1-p)**3;
 const prev=(s.prev*.25).toFixed(2)+' L',curr=(s.count*.25).toFixed(2)+' L';
 let d=0;
 for(let i=curr.length-1;i>=0;i--){
   const w=c.measureText(curr[i]).width;
   if(curr[i]!==prev[i]&&p<.98){
     c.globalAlpha=1-p;c.fillText(prev[i],W-26-d,88-12*p);
     c.globalAlpha=p;c.fillText(curr[i],W-26-d,88+12*(1-p));c.globalAlpha=1;
   }else c.fillText(curr[i],W-26-d,88);
   d+=w;
 }
 c.fillStyle='black';c.font='600 16px "Segoe UI",Arial,sans-serif';c.textAlign='left';c.fillText("9:41",56,33);
 round(138,14,126,37,19,'black');for(let i=0;i<4;i++)round(288+5*i,39-(4+3*i),4,4+3*i,1,'black');
 for(const r of [3,7,11]){c.lineWidth=2.45;c.strokeStyle='black';c.beginPath();c.arc(323,39,r,-2.38,-.76);c.stroke();}
 c.lineWidth=1;c.strokeStyle='#92948f';c.beginPath();c.roundRect(340,26.5,23,12,3.5);c.stroke();
 round(341.5,28,20,9,2.5,'#38bf54');round(364,30,2,5,1,'#999');
 c.beginPath();c.moveTo(353,25);c.lineTo(348,33);c.lineTo(352,33);c.lineTo(350,40);c.lineTo(357,31);c.lineTo(353,31);c.closePath();c.fillStyle='white';c.fill();c.lineWidth=.7;c.strokeStyle='#6b7744';c.stroke();
 if(t<.24){c.globalAlpha=.55*clamp(1.1-t*5);round(133,H-12,136,5,3,'#281a25');c.globalAlpha=1;}
 c.translate(W*.5,H*.898);const k=s.tap.x;c.scale(1-.05*k,1-.09*k);
 c.shadowColor='rgba(4,27,77,.38)';c.shadowBlur=(18-8*k)*2.1;c.shadowOffsetY=(12-7*k)*2.1;
 const g=c.createLinearGradient(0,-30,0,30);g.addColorStop(0,'#fff');g.addColorStop(1,'#ddf5f6');round(-98,-30,196,60,30,g);
 c.shadowColor='transparent';c.strokeStyle='#fff';c.lineWidth=1.5;c.stroke();
 c.fillStyle='#0b2f6b';c.font='bold 18px "Segoe UI",Arial,sans-serif';c.textAlign='center';c.fillText('Add a glass',12,1);
 c.translate(-54,0);c.scale(1+.25*k,1+.25*k);c.fillStyle='#ff5a3c';c.fill(new Path2D('M0 -9 C-2 -5 -6 0 -6 3 A6 6 0 0 0 6 3 C6 0 2 -5 0 -9Z'));
 c.restore();
}
window.effects.wave=canvas=>{
 const c=canvas.getContext('2d'),paper=make(W,H);
 let gl;try{gl=renderer();}catch(e){console.warn('Using Canvas fallback',e.message);}
 let s=new Pool(),manual=false;
 function advance(t){
   const goal=Math.round((Math.max(0,t)+.846)*240);
   if(goal<s.i&&!manual)s=new Pool();
   if(goal-s.i>2400&&manual)s.i=goal-2400;
   while(s.i<goal)s.tick();
 }
 function draw(t){
   advance(t);s.heights();c.setTransform(canvas.width/W,0,0,canvas.height/H,0,0);
   const p=clamp(s.p.x),blur=19*Math.sin(Math.PI*p);
   layer(paper,s,p,blur);const frame=gl&&gl(s,paper,blur);
   if(frame)c.drawImage(frame,0,0,W,H);else backup(c,s,p);
   for(const b of s.bubbles)bubble(c,b);
   header(c,s,p,t);
 }
 function input(type,x,y,t){
   x*=W/420;y*=H/914;advance(t);
   if(type==='down'){
     manual=true;s.script=false;
     s.down={x,y,last:x,button:Math.abs(y-.898*H)<31&&Math.abs(x-W/2)<98};
     s.tap.to=+s.down.button;
   }
   const start=s.down;if(!start)return;
   const movement=Math.abs(x-start.x)+Math.abs(y-start.y);
   if(type==='move'&&!start.button&&movement>6){s.impulse(x,Math.min(260,14*Math.abs(x-start.last)),34);start.last=x;}
   if(type==='up'||type==='cancel'){
     if(type==='up'){
       if(start.button||movement<6)s.pour(W/2+(start.button?s.rand(-26,26):clamp(x-W/2,-40,40)));
       else if(y-start.y>140)s.clear();
     }
     s.tap.to=0;s.down=null;
   }
 }
 return {draw,input,reset(){s=new Pool();manual=false;}};
};
})();
