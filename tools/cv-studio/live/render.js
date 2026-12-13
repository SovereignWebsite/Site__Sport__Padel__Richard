const reduce=matchMedia('(prefers-reduced-motion:reduce)').matches, nums=Object.keys(photos).sort(),fmt=s=>s.replace(/\{(\w+)\}/g,(_,k)=>d[k]),set=(id,s)=>$(id).textContent=s
const groups=[['20','11','12'],['14','13','15','16'],['17','18','09','10'],['dubai','wpt','19'],['04','01','08','portrait'],['wpt','dubai','05','09'],['02','06','11','14'],['portrait','19','03','07']]
function desc(k){return ({20:'Wimbledon',dubai:'Dubai · 2022',wpt:'Madrid · 2022',portrait:'Portrait'})[k]||(+k<9?'adidas shoot':+k<11?'Padel':+k<17?'Tennis':'Lisbon · 2012')}
const credit=k=>+k?'Richard Brooks':'@richardbrooks_'
let mode=location.hash==='#anatomy'?1:0,idx=[0,0],pic,timer,zoom=false,spin=0,turn=-.82,pitch=.19,drag=null,spread=.8,goal=.8,auto=true
const points=[[47,14],[43,34],[50,51.33],[47,64.67],[52,87.33]]
function btn(root,func,label){let b=document.createElement('button');b.onclick=func;b.ariaLabel=label;$(root).append(b);return b}
const pins=points.map(([x,y],i)=>{let b=btn('world',()=>select(i),d.stops[i][1]);b.className='pin';b.style.left=x+'%';b.style.top=y+'%';b.innerHTML=(i+1)+'<span>'+d.stops[i][0].slice(0,4)+'</span>';return b})
const tabs=d.layers.map(([name],i)=>{let b=btn('layers',()=>select(i),name);b.textContent=name;return b})
function position(){
 let i=idx[0],[x,y]=points[i],h=$('world').offsetHeight,w=$('world').offsetWidth,scale=zoom?1.75:1
 let offset=(p,size,box)=>{let m=Math.max(0,(size*scale-box)/2);return Math.max(-m,Math.min(m,(.5-p/100)*size*scale))}
 $('world').style.transform='translate('+offset(x,w,$('map').offsetWidth)+'px,'+offset(y,h,$('map').offsetHeight)+'px) scale('+scale+')'
}
function select(i,manual=true){
 if(manual)stop()
 let n=mode?3:5;i=idx[mode]=(i+n)%n
 let [date,title,body]=mode?['0'+(i+1)+' / '+['Face','Core','Frame'][i],...d.layers[i]]:d.stops[i]
 set('date',date);set('title',title);set('copy',fmt(body));set('count','0'+(i+1)+' / 0'+n)
 $('facts').replaceChildren()
 if(mode){
 let rows=[[['British tour','No. '+d.gb],['WPT','No. '+d.wpt],['WPT pairs','No. '+d.pair]],d.coaches.slice(0,3).map(([year,name])=>[year,name]),[['2026 · Head Coach',d.academy]]][i]
 for(let [label,value] of rows){let el=document.createElement('div'),head=document.createElement('small');head.textContent=label;el.append(head,value);$('facts').append(el)}
 }
 set('next',i===n-1?'Restart ↻':mode?'Next layer →':'Next stop →')
 $('story').classList.remove('enter');void $('story').offsetWidth;$('story').classList.add('enter')
 ;(mode?tabs:pins).forEach((b,j)=>b.classList.toggle('on',i===j))
 if(!mode)position()
 else if(manual){turn=-.82;pitch=.19;auto=true;goal=.8;$('split').value=80}
 $('thumbs').replaceChildren()
 let list=groups[i+5*mode]
 list.forEach(k=>{let b=btn('thumbs',()=>{stop();show(k)},desc(k));b.dataset.k=k;b.style.backgroundImage='url('+photos[k]+')'})
 show(list[0]);dirty=true
}
function show(k){pic=k;$('hero').src=photos[k];$('hero').alt=desc(k);set('caption',desc(k));set('credit','© '+credit(k));for(let b of $('thumbs').children)b.classList.toggle('on',b.dataset.k===k)}
function display(m){
 stop();mode=m;document.body.classList.toggle('tech',!!m)
 ;['atlas','anatomy'].forEach((x,j)=>$(x).setAttribute('aria-pressed',m===j))
 select(idx[m],false);frame(performance.now(),true)
}
function stop(){clearInterval(timer);timer=null;set('play','▶  Play tour')}
$('play').onclick=()=>{if(timer)return stop();set('play','Ⅱ  Pause');timer=setInterval(()=>select(idx[mode]+1,false),6500)}
$('next').onclick=()=>select(idx[mode]+1);$('prev').onclick=()=>select(idx[mode]-1)
$('atlas').onclick=()=>display(0);$('anatomy').onclick=()=>display(1)
$('zoom').onclick=()=>{zoom=!zoom;set('zoom',zoom?'− Overview':'＋ Explore');position()}
let x0
$('map').onpointerdown=e=>x0=e.clientX
$('map').onpointerup=e=>{if(Math.abs(e.clientX-x0)>45)select(idx[0]+Math.sign(x0-e.clientX))}
let ni=0
function light(n){ni=(n+nums.length)%nums.length;let k=nums[ni];$('big').src=photos[k];$('big').alt=desc(k);set('label',desc(k)+'   /   © '+credit(k));set('index',(ni+1)+' / '+nums.length);if(!$('light').open)$('light').showModal();stop()}
$('gallery').onclick=$('photo').onclick=()=>light(nums.indexOf(pic));$('back').onclick=()=>light(ni-1);$('forward').onclick=()=>light(ni+1);$('closeBtn').onclick=()=>$('light').close()
$('big').ontouchstart=e=>x0=e.touches[0].clientX;$('big').ontouchend=e=>{let a=x0-e.changedTouches[0].clientX;if(Math.abs(a)>45)light(ni+Math.sign(a))}
onkeydown=e=>{if(e.target.tagName==='INPUT')return;let s={ArrowRight:1,ArrowLeft:-1}[e.key];if(s)$('light').open?light(ni+s):select(idx[mode]+s)}
set('name',d.name);set('home',d.web+' ↗');$('home').href=$('site').href='https://'+d.web+'/';set('details',d.credential+'   /   '+d.languages)
function program(g,v,f){
 let p=g.createProgram()
 for(let [k,s] of [[g.VERTEX_SHADER,v],[g.FRAGMENT_SHADER,f]]){let a=g.createShader(k);g.shaderSource(a,s);g.compileShader(a);if(!g.getShaderParameter(a,g.COMPILE_STATUS))throw Error(g.getShaderInfoLog(a));g.attachShader(p,a)}
 g.linkProgram(p);if(!g.getProgramParameter(p,g.LINK_STATUS))throw Error(g.getProgramInfoLog(p));g.useProgram(p);return p
}
function buffer(g,p,arr,fields,stride){let b=g.createBuffer();g.bindBuffer(g.ARRAY_BUFFER,b);g.bufferData(g.ARRAY_BUFFER,new Float32Array(arr),g.STATIC_DRAW);let off=0;for(let [k,n] of fields){let a=g.getAttribLocation(p,k);g.enableVertexAttribArray(a);g.vertexAttribPointer(a,n,g.FLOAT,false,stride*4,off*4);off+=n}}
function ball(){
 const g=$('orb').getContext('webgl',{preserveDrawingBuffer:true});if(!g)throw Error()
 let p=program(g,'attribute vec2 a;varying vec2 v;void main(){v=a;gl_Position=vec4(a,0.,1.);}',`precision mediump float;varying vec2 v;uniform float t;
 void main(){float r=dot(v,v);if(r>1.)discard;vec3 n=vec3(v,sqrt(1.-r));float a=n.x*cos(t)+n.z*sin(t);float b=smoothstep(.05,.1,abs(a-.7*cos(4.*n.y)));gl_FragColor=vec4(mix(vec3(1.),vec3(.88,1.,.02),b)*(.64+.44*dot(n,vec3(-.45,.6,.65))),1.);}`)
 buffer(g,p,[-1,-1,1,-1,-1,1,1,1],[['a',2]],2)
 return t=>{g.uniform1f(g.getUniformLocation(p,'t'),t);g.drawArrays(g.TRIANGLE_STRIP,0,4)}
}
function bat(){
 const g=$('gl').getContext('webgl',{antialias:true,preserveDrawingBuffer:true,alpha:true});if(!g)throw Error('No WebGL')
 const p=program(g,`attribute vec3 a,n;attribute float part;uniform vec4 pose;uniform vec2 size;varying vec3 N,P;varying float L;
 void main(){L=part;P=a;vec3 b=a;b.z+=max(0.,2.-part)*pose.z;
 float c=cos(pose.x),s=sin(pose.x),h=cos(pose.y),u=sin(pose.y);
 mat3 rot=mat3(c,0.,-s,0.,1.,0.,s,0.,c)*mat3(1.,0.,0.,0.,h,u,0.,-u,h);
 b=rot*(b-vec3(0.,0.,pose.z));N=rot*n;
 vec2 q=mat2(.97,.243,-.243,.97)*b.xy;
 gl_Position=vec4(q*size+vec2(0.,.12),-b.z*.32,1.-b.z*.105);}`,
 `precision highp float;varying vec3 N,P;varying float L;uniform vec4 pose;
 void main(){vec3 n=normalize(N);if(n.z<0.)n=-n;
 float lit=.3+.65*max(0.,dot(n,normalize(vec3(-.45,.72,.6))));
 float rim=pow(1.-max(0.,n.z),3.);
 vec3 cyan=vec3(.13,.88,1.);vec3 col=vec3(.1,.18,.24);
 if(L<2.5){
 float r=length((P.xy-vec2(0.,.39))/vec2(.59,.68));
 float h=length(mod(P.xy+.063,.126)-.063);
 if(r<.88&&abs(n.z)>.32){if(h<.036)discard;if(h<.043)col=vec3(.48,.62,.69);}
 float weave=sin((P.x+P.y)*175.)*sin((P.x-P.y)*175.);
 if(L==1.)col=vec3(.72,.84,.84)+weave*.06;else col+=weave*.038;
 if(r>.935||abs(r-.9)<.006)col=abs(pose.w-L)<.1?cyan:vec3(.25,.43,.5);
 if(L==0.&&abs(P.y-.32+.7*abs(P.x))<.043)col=cyan;
 }else if(L==4.)col=vec3(.95)-.3*smoothstep(.8,1.,fract(P.y*17.+P.x*3.));
 else if(L==5.)col=cyan;
 float spec=pow(max(dot(n,normalize(vec3(-.64,.18,.75))),0.),19.);
 gl_FragColor=vec4(col*lit+spec*.42+rim*cyan*.55,1.);}`)
 let arr=[]
 function tube(layer,rings){
 function v(i,t){let [x,y,z,rx,ry,rz]=rings[i];return [x+rx*Math.cos(t),y+ry*Math.sin(t),z+rz*Math.sin(t)]}
 function tri(a,b,c){let [x,y,z]=b.map((k,i)=>k-a[i]),[u,v,w]=c.map((k,i)=>k-a[i]),n=[y*w-z*v,z*u-x*w,x*v-y*u],l=Math.hypot(...n)||1;for(let q of [a,b,c])arr.push(...q,...n.map(k=>k/l),layer)}
 for(let i=1;i<rings.length;i++)for(let j=0;j<96;j++){let t=j*Math.PI/48,s=(j+1)*Math.PI/48,A=v(i-1,t),B=v(i-1,s),C=v(i,s),D=v(i,t);tri(A,B,C);tri(A,C,D)}
 }
 for(let i=0;i<3;i++){let z=(1-i)*.098;tube(i,[[0,0],[.94,0],[1,-.012],[1,-.075],[.94,-.09],[0,-.09]].map(([r,k])=>[0,.39,z+k,r*.59,r*.68,0]))}
 function grip(l,y,b,w,x=0,u=0){tube(l,[[x,y,-.14,0,0,0],[x,y,-.14,w,0,w],[u,b,-.14,w,0,w],[u,b,-.14,0,0,0]])}
 for(let i of [-1,1])grip(3,-.16,-.53,.052,i*.265,0)
 grip(4,-.5,-1.045,.087);grip(5,-.48,-.525,.095);grip(5,-1.04,-1.085,.105)
 buffer(g,p,arr,[['a',3],['n',3],['part',1]],7);g.enable(g.DEPTH_TEST)
 return (angle,w,h)=>{let s=Math.min(.66,w/h*.78);g.viewport(0,0,g.canvas.width,g.canvas.height);g.clear(g.COLOR_BUFFER_BIT|g.DEPTH_BUFFER_BIT);g.uniform2f(g.getUniformLocation(p,'size'),s*h/w,s);g.uniform4f(g.getUniformLocation(p,'pose'),angle,pitch,spread*.56,idx[1]);g.drawArrays(g.TRIANGLES,0,arr.length/7)}
}
let draw,roll,dirty=true,at=0,gl=$('gl'),path=$('path'),len=path.getTotalLength()
try{roll=ball()}catch{$('orb').style.cssText='background:yellow;border-radius:50%'}
try{draw=bat()}catch(err){console.warn(err);gl.style.background='url(BAT_HERE) center 30% / auto 72% no-repeat';set('hint','Illustrated view · Select a layer');$('split').parentElement.hidden=true;$('split').parentElement.style.display='none'}
const marks=points.map(([x,y])=>{let best=1e9,t=0;for(let i=0;i<=500;i++){let q=path.getPointAtLength(len*i/500),v=Math.hypot(q.x-x,q.y-y*1.5);if(v<best){best=v;t=len*i/500}}return t})
gl.onpointerdown=e=>{stop();gl.setPointerCapture(e.pointerId);drag=[e.clientX,e.clientY,turn,pitch];auto=false}
gl.onpointermove=e=>{if(!drag)return;turn=drag[2]+(e.clientX-drag[0])*.012;pitch=Math.max(-1.25,Math.min(1.25,drag[3]+(e.clientY-drag[1])*.009));dirty=true}
gl.onpointercancel=()=>drag=null
gl.onpointerup=e=>{if(drag&&Math.hypot(e.clientX-drag[0],e.clientY-drag[1])<7){let x=(e.clientX-gl.getBoundingClientRect().left)/gl.clientWidth;select(Math.min(2,Math.floor(x*3)))}drag=null}
$('split').oninput=e=>{stop();goal=e.target.value/100;dirty=true}
$('reset').onclick=()=>select(idx[1])
onresize=()=>{position();dirty=true}
function frame(ms,single=false){
 if(mode&&draw){
 if(dirty||(!reduce&&auto)||Math.abs(goal-spread)>.001){
 let w=gl.clientWidth,h=gl.clientHeight,r=Math.min(1.65,devicePixelRatio)
 if(gl.width!==Math.round(w*r)||gl.height!==Math.round(h*r)){gl.width=Math.round(w*r);gl.height=Math.round(h*r)}
 spread=reduce?goal:spread+(goal-spread)*.12
 draw(turn+(auto&&!reduce?.16*Math.sin(ms*.00076):0),w,h);dirty=false}
 }else if(!mode&&(!reduce||dirty)){
 let a=marks[idx[0]];at=reduce?a:at+(a-at)*.073;let q=path.getPointAtLength(at)
 $('orb').style.left=q.x+5+'%';$('orb').style.top=(q.y/1.5-2+(reduce?0:.8*Math.sin(ms*.003)))+'%';roll?.(at*.9+ms*.001);dirty=false
 }
 if(!single)requestAnimationFrame(frame)
}
display(mode);requestAnimationFrame(frame)
