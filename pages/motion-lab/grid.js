// Honeycomb depth field. Physical reference: Stringers / SwiftUI / 3d-isometric-press-grid.
// The rounded key's geometry is ray-traced once, then depth-sorted and relit per press.
(() => {
  "use strict";
  const {exp,sin,cos,hypot,ceil,abs,min,max,floor,round,tanh} = Math;
  const pitch=76.21, scale=420/402, se=.6428, ce=.766, cot=ce/se;
  const half=38, tw=half*2, th=152, width=420,height=914;
  const limit=x=>x>1?1:x<0?0:x;
  const ease=x=>limit(x)*limit(x)*(3-2*limit(x));
  const keys=Array.from({length:261},(_,i)=>{
    const r=floor(i/9),x=((i%9)-4+.5*(r&1))*pitch,z=(r-14)*66;
    return {x,z,px:210+x*scale,py:457+z*scale*se};
  });
  function snap(x,y){
    let dist=Infinity, best=0;
    for(let i=0;i<keys.length;i++){
      const k=keys[i], d=(k.x-x)**2+(k.z-y/se)**2;
      if(d<dist){dist=d;best=i}
    }
    return best;
  }
  const dirs=Array.from({length:6},(_,i)=>[cos(i*Math.PI/3),sin(i*Math.PI/3)]);
  for(const k of keys){
    k.neighbors=dirs.map(([x,z])=>snap(k.x+pitch*x,(k.z+pitch*z)*se));
    k.dist=keys.map(b=>{
      const d=hypot(k.x-b.x,k.z-b.z)/pitch, f=exp(-d*d/.52);
      return [d*.098,(1-f)*exp(-.13*d),13*exp(-2*(d-1.5)**2)-50*f,exp(-10*d*d)];
    });
  }
  const sequence=[];
  function tap(x,y,t,h,p){sequence.push({key:snap(x,y),t,h,p})}
  tap(-114,-212,.06,.15,.85);tap(114,-85,.38,.14,.8);tap(-76,42,.66,.14,.95);
  [[-152,297],[-114,255],[-76,212],[0,212],[76,212],[114,170],[152,127]].forEach(([x,y],i)=>{
    let u=i/6; tap(x,y,1.16+.5*u*(.55+.45*u),.13,.62)
  });
  tap(0,-42,2.28,.62,1.3);tap(76,-297,4.02,.14,.95);tap(-76,-127,4.32,.14,.8);tap(38,85,4.62,.14,.95);
  const wave=t=>t<=0||t>3.8?0:sin(12.5*t)*exp(-3*t)*(1-exp(-11*t));
  function addImpact(press,age,weight,h,temp){
    if(age<=0||age>4.6)return;
    const p=press.p, hold=press.h, a=26*min(age,hold);
    let f=(1-exp(-a)*(1+a))*weight;
    const release=max(0,age-hold);
    const heat=f*exp(-1.7*release)*min(1,1.2*p);
    const direct=p*f*exp(-5.6*release)*cos(17*release);
    const incoming=weight*23*p, outgoing=weight*72*p*p*min(1,hold*2);
    const data=keys[press.key].dist;
    for(let i=0;i<keys.length;i++){
      const q=data[i];
      h[i]+=q[2]*direct+q[1]*(incoming*wave(age-q[0])+outgoing*wave(release-q[0]));
      temp[i]=max(temp[i],heat*q[3]);
    }
  }
  function profile(x,z){
    // Rounded hexagon from a circular corner and two support planes.
    x=abs(x);z=abs(z);
    if(z>.57735027*x){
      const rx=.5*x+.8660254*z;
      z=abs(.8660254*x-.5*z);x=rx;
    }
    if(z<14.780167)return x-35.6;
    return (x<25.6?-1:1)*hypot(x-25.6,z-14.780167)-10;
  }
  function sdf(x,y,z){
    let side=profile(x,z)+8, top=y+8;
    return (top<=0||side<=0?max(top,side):hypot(top,side))-8;
  }
  const lut=new Uint32Array(256*64);
  function palette(){
    const cool=[[.44,.16,0],[.88,.43,0],[1,.7,.02],[1,.90,.13],[1,.975,.58]],
          hot=[[.36,.03,.02],[.84,.13,.02],[1,.30,.07],[1,.44,.07],[1,.60,.20]],
          stops=[0,.22,.48,.8,1.15];
    for(let s=0;s<256;s++)for(let i=0;i<64;i++){
      let v=s*(1.15/255),j=v<.22?0:v<.48?1:v<.8?2:3,u=(v-stops[j])/(stops[j+1]-stops[j]);
      let val=0;
      for(let c=0;c<3;c++){
        let a=cool[j][c]*(1-u)+cool[j+1][c]*u,b=hot[j][c]*(1-u)+hot[j+1][c]*u;
        val|=round(255*(a+(b-a)*i/63))<<(8*c);
      }
      lut[i*256+s]=val;
    }
  }
  // Two phases along each axis keep highlight motion smooth on subpixel offsets.
  let atlas;
  function bake(){
    if(atlas)return;
    palette();
    const w=tw*2,h=th*2;
    const raw=atlas=new Float32Array(w*h*12);
    const lightLength=hypot(.62,.78,.3), lx=-.62/lightLength,ly=.78/lightLength,lz=.30/lightLength;
    const hw=hypot(lx,ly+se,lz+ce);
    for(let j=0;j<h;j++)for(let i=0;i<w;i++){
      const x=(i*.5-half)/scale, z0=(j*.5-28)/(scale*se);
      let y=min(.2,(43-z0)/cot),z=0,ok=false;
      for(let k=0;k<28;k++){
        z=z0+y*cot;if(z< -43||y< -135)break;
        const delta=sdf(x,y,z);
        if(delta<.04){ok=true;break}
        y-=max(.045,delta)*se;
      }
      if(!ok)continue;
      let dx=sdf(x+.2,y,z)-sdf(x-.2,y,z),dy=sdf(x,y+.2,z)-sdf(x,y-.2,z),dz=sdf(x,y,z+.2)-sdf(x,y,z-.2);
      const len=hypot(dx,dy,dz)||1;dx/=len;dy/=len;dz/=len;
      const scoop=.34/35.6*ease((dy-.8)*5)*ease((-profile(x,z)-6)/14);
      let nx=dx-x*scoop,nz=dz-z*scoop;
      const l=hypot(nx,dy,nz); nx/=l;nz/=l;
      const ny=dy/l;
      const diffuse=max(0,nx*lx+ny*ly+nz*lz);
      const reflect=2*(se*ny+ce*nz);
      const sheen=powPositive((nx*reflect*(-.30)+(ny*reflect-se)*.62+(nz*reflect-ce)*(-.72))/.996,26);
      const glint=powPositive((nx*lx+ny*(ly+se)+nz*(lz+ce))/hw,70)*(1-ease((dy-.93)/.065));
      let edge=-1e5,n=0;
      for(let k=0;k<6;k++){
        const proj=dirs[k][0]*x+dirs[k][1]*z;
        if(proj>edge){n=k;edge=proj}
      }
      const a=(j*w+i)*12;
      const facing=max(0,dx*dirs[n][0]+dz*dirs[n][1])**2;
      raw[a]=1;
      raw[a+1]=y;
      raw[a+2]=.195+.125*ny;
      raw[a+3]=diffuse*.68;
      raw[a+4]=.0046*ease((dy-.2)/.7);
      raw[a+5]=exp((edge-38.6)/13);
      raw[a+6]=facing;
      raw[a+7]=n;
      raw[a+8]=sheen*.17+glint*.55;
      raw[a+9]=exp(y/11)*(1-ease((dy-.3)/.5));
      raw[a+10]=max(facing,.35*exp((edge-38.6)/9)*dy)*(1-.67*dy);
      raw[a+11]=max(0,(x-35.6)*.90-z*.435+62);
    }
  }
  function powPositive(a,n){return a<=0?0:a**n}
  const clampByte=v=>v<0?0:v>255?255:v;
  // The 5.5 s capture begins partway into the five-second scripted loop.
  const offset=.878;
  window.effects.grid=(canvas)=>{
    bake();
    const ctx=canvas.getContext("2d"),work=document.createElement("canvas");
    work.width=width;work.height=height;
    const a=work.getContext('2d'),img=a.createImageData(width,height),
      pixels=new Uint32Array(img.data.buffer),heightMap=new Float32Array(261),heat=new Float32Array(261);
    let touches=[],held=null,start=-1;
    function reset(){touches=[];start=-1;held=null;}
    function input(type,x,y,t){
      if(start<0)start=t;
      const key=snap((x-210)/scale,(y-457)/scale);
      if(type==='move'&&!held)return;
      if(held&&(type==='down'||type==='move')&&held.key===key)return;
      if(held)held.h=max(.09,t-held.t);
      held=null;
      if(type==='down'||type==='move'){
        held={key,t,h:1e6,p:1};touches.push(held);
        if(touches.length>22)touches.shift()
      }
    }
    function draw(t){
      const hs=heightMap,delta=start<0?0:max(0,t-start),gate=exp(-7*delta);
      const clock=(t-delta+offset)%5;
      heat.fill(0);hs.fill(0);
      if(gate>.002)for(const p of sequence)addImpact(p,(clock-p.t+5)%5,gate,hs,heat);
      for(const p of touches)addImpact(p,t-p.t,1,hs,heat);
      for(let i=0;i<261;i++){
        let amp=hs[i]>0?76:50;hs[i]=amp*tanh(hs[i]/amp);
      }
      pixels.fill(0);
      const stride=tw*2*12, map=atlas;
      for(let i=260;i>=0;i--){
        const k=keys[i],z=hs[i],cy=k.py-ce*z*scale;
        if(cy< -120||cy>height+27||k.px< -37||k.px>457)continue;
        const xl=max(0,floor(k.px-half)),xr=min(width,ceil(k.px+37));
        const yt=max(0,floor(cy-28));
        // A full key two rows nearer the camera hides the rest of this column.
        const yb=min(height,ceil(cy+120),i<243?ceil(keys[i+18].py-hs[i+18]*ce*scale+4):height);
        const fx=round((xl+.5-k.px+half)*2),fy=round((yt+.5-cy+28)*2);
        const neighbors=k.neighbors, temp=heat[i], color=round(temp*63)*256;
        const blocking=max(hs[neighbors[3]],hs[neighbors[2]]);
        const tint=(1-.55*temp)*239;
        for(let y=yt;y<yb;y++){
          let q=(fy+(y-yt)*2)*stride+12*fx;
          let at=y*width+xl;
          const top=.20*ease(1-y/(914*.36)),bottom=.42*ease((y/914-.58)/.47);
          for(let x=xl;x<xr;x++,at++,q+=24){
            if(pixels[at]||!map[q])continue;
            const id=neighbors[map[q+7]],worldY=z+map[q+1],dif=hs[id]-worldY;
            const occ=dif>0 ? 1-.65*map[q+5]*min(1,dif/34):1;
            const wall=map[q+6]*limit((dif+6)/52);
            const ao=occ/(1+wall*(2+wall*3.68));
            const cast=blocking-worldY;
            const shadow=cast>0?limit((cast-1.15*map[q+11])/18)*.78:0;
            const v=map[q+2]*ao+map[q+3]*(1-.72*shadow)*(.65*ao+.35)+map[q+4]*max(-40,min(50,worldY));
            const rgb=lut[color+clampByte(v*221.74+.5)|0];
            const spec=map[q+8]*(1-.8*shadow)*ao*tint;
            const wallLight=map[q+9]*ao;
            const glow=heat[id]*map[q+10]*200/(1+abs(dif)*.036);
            let r=(rgb&255)+spec+wallLight*77+glow;
            let g=((rgb>>8)&255)+spec*.98+wallLight*33+glow*.26;
            let b=(rgb>>16)+spec*.82+glow*.02;
            r=clampByte(r+(255-r)*top);
            g=clampByte((g+(240-g)*top)*(1-.16*bottom));
            b=clampByte((b+(107-b)*top)*(1-.5*bottom)+2.5);
            pixels[at]=0xff000000|r|g<<8|b<<16;
          }
        }
      }
      a.putImageData(img,0,0);
      ctx.setTransform(canvas.width/420,0,0,canvas.height/914,0,0);
      ctx.fillStyle='#804514';ctx.fillRect(0,0,420,914);
      ctx.drawImage(work,0,0);
      ctx.fillStyle='#000';ctx.beginPath();ctx.roundRect(144.5,14.5,131,38.5,20);ctx.fill();
    }
    return {draw,input,reset};
  };
})();
