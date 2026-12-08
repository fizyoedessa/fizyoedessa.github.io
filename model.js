document.getElementById('load').textContent='3B model yükleniyor…';

import * as THREE from 'three';
import {GLTFLoader} from 'three/addons/loaders/GLTFLoader.js';
import {MeshoptDecoder} from 'three/addons/libs/meshopt_decoder.module.js';

const {R,showInfo,D,V}=window.REG;
const $=id=>document.getElementById(id);
const stage=$('stage'),cv=$('cv'),mk=$('mk'),load=$('load'),regions=$('regions'),modes=$('modes');
const branch=$('branch'),bbox=$('bbox'),blines=$('blines'),opts=$('opts'),acts=$('acts'),res=$('res'),det=$('det');
const reduce=matchMedia('(prefers-reduced-motion: reduce)').matches;
const WA='https://wa.me/905327043796?text=';
let cur=-1,manualUntil=0,mode='kas',open=false,pick=-1;
let renderer;
try{renderer=new THREE.WebGLRenderer({canvas:cv,antialias:true,alpha:true})}catch(e){load.textContent='Bu tarayıcı 3B modeli gösteremiyor.';}
if(renderer){
renderer.setPixelRatio(Math.min(devicePixelRatio,2));
renderer.toneMapping=THREE.ACESFilmicToneMapping;renderer.toneMappingExposure=1.05;
const scene=new THREE.Scene();
const cam=new THREE.PerspectiveCamera(28,1,10,10000);
scene.add(new THREE.HemisphereLight(0xfff4e2,0x0c1716,1.5));
const key=new THREE.DirectionalLight(0xfff1dc,2.6);key.position.set(900,1400,1600);scene.add(key);
const rim=new THREE.DirectionalLight(0x7fd1b9,1.8);rim.position.set(-1400,600,-1200);scene.add(rim);
const pivot=new THREE.Group();scene.add(pivot);
const AMBER=new THREE.Color(0xf2a541);
const mats={},muscleMeshes=[],pickable=[];let brainMesh=null;
let D0=4000,zoom=1,zt=1;const F=new THREE.Vector3(),Ft=new THREE.Vector3();
const placeCam=()=>{cam.position.set(F.x,F.y+40/zoom,F.z+D0/zoom);cam.lookAt(F)};
const zclamp=z=>Math.max(1,Math.min(3.2,z));
const setZoom=z=>{zt=zclamp(z);if(zt>1.02)manualUntil=Math.max(manualUntil,performance.now()+12000);zoomUI()};
const fit=()=>{const w=stage.clientWidth,h=stage.clientHeight;if(!w||!h)return;renderer.setSize(w,h,false);cam.aspect=w/h;
 const half=Math.max(860,(350/cam.aspect));const d=half/Math.tan(THREE.MathUtils.degToRad(cam.fov/2))*1.04;D0=d;placeCam();cam.updateProjectionMatrix()};
const ro=new ResizeObserver(fit);ro.observe(stage);

const apply=()=>{const whole=cur>=0&&!R[cur].g.length,neuro=cur>=0&&R[cur].k==='neuro';for(const k in mats){const u=mats[k].userData,on=cur>=0&&R[cur].g.includes(k);u.t=on?1:0;
  if(k.startsWith('m_'))u.ot=(on||cur<0||whole)?1:(neuro?.12:.32);
  else if(k!=='cartilage'&&k!=='brain')u.ot=neuro?.18:1}};
const select=(i,manual)=>{cur=i;showInfo(i);if(manual)manualUntil=performance.now()+12000;apply()};

// branch box
const esc=t=>String(t).replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const resetWarn=()=>{acts.innerHTML='<button type="button" data-a="evet">Evet, danıştım</button><button type="button" data-a="hayir">Henüz danışmadım</button>';res.hidden=true;res.textContent=''};
const openBranch=i=>{select(i,true);open=true;pick=-1;manualUntil=Infinity;
 $('bt').textContent=R[i].n+': şikâyetiniz hangisi?';
 opts.innerHTML=R[i].c.map((c,j)=>`<button type="button" data-j="${j}" aria-pressed="false">${esc(c)}</button>`).join('');
 det.hidden=true;opts.hidden=false;bbox.classList.remove('wide');resetWarn();branch.hidden=false;bbox.scrollTop=0};
const closeBranch=()=>{open=false;branch.hidden=true;blines.innerHTML='';manualUntil=performance.now()+8000};
$('bx').addEventListener('click',closeBranch);
addEventListener('keydown',e=>{if(e.key==='Escape'&&open)closeBranch()});
opts.addEventListener('click',e=>{const b=e.target.closest('button');if(!b)return;pick=+b.dataset.j;
 const r=R[cur],c=r.c[pick];$('dt').textContent=c;$('dp').textContent=(D[r.k]||{})[c]||'';
 const vv=V[r.k+'|'+c]||{},vb=$('vids');vb.replaceChildren();[['ig','Instagram\'da izle'],['yt','YouTube\'da izle']].forEach(([key,label])=>{if(!vv[key])return;const a=document.createElement('a');a.href=vv[key];a.target='_blank';a.rel='noopener';a.textContent=label;vb.appendChild(a)});vb.hidden=!vb.children.length;
 opts.hidden=true;det.hidden=false;bbox.classList.add('wide');resetWarn();bbox.scrollTop=0;$('back').focus({preventScroll:true})});
$('back').addEventListener('click',()=>{pick=-1;det.hidden=true;opts.hidden=false;bbox.classList.remove('wide');resetWarn();opts.querySelectorAll('button').forEach(x=>x.setAttribute('aria-pressed','false'))});
acts.addEventListener('click',e=>{const b=e.target.closest('button');if(!b)return;
 acts.querySelectorAll('button').forEach(x=>x.setAttribute('aria-pressed',x===b));
 const r=R[cur],what=pick>=0?r.c[pick]:r.n+' bölgesindeki şikâyetim';
 if(b.dataset.a==='evet'){
  res.textContent='';res.hidden=true;
  const old=acts.querySelector('a.wa');if(old)old.remove();
  const a=document.createElement('a');a.className='wa';a.textContent='WhatsApp\'tan randevu';
  a.href=WA+encodeURIComponent(`Merhaba, ${what.toLocaleLowerCase('tr')} için hekimimin planıyla fizyoterapi randevusu almak istiyorum.`);acts.appendChild(a);
 }else{
  const old=acts.querySelector('a.wa');if(old)old.remove();
  res.textContent='Önce hekiminize danışmanızı öneririz. Tanı ve tedavi planı hekiminiz tarafından belirlenir; fizyoterapi bu plana göre yapılır.';res.hidden=false;
 }});
regions.addEventListener('click',e=>{const b=e.target.closest('button');if(b)openBranch(+b.dataset.i)});
const setMode=m=>{mode=m;modes.querySelectorAll('button').forEach(b=>b.setAttribute('aria-pressed',b.dataset.m===m));for(const o of muscleMeshes)o.visible=m==='kas'};
modes.addEventListener('click',e=>{const b=e.target.closest('button');if(b){setMode(b.dataset.m);if(!open)manualUntil=performance.now()+12000}});

// drag to turn, tap to pick
const ray=new THREE.Raycaster(),ndc=new THREE.Vector2();
const regionOf=(name,pt)=>{const byName=R.findIndex(r=>r.g.includes(name));if(byName>=0)return byName;
 let best=-1,bd=1e9;R.forEach((r,i)=>{if(!r.a)return;const dx=Math.abs(pt.x)-Math.abs(r.a[0]),dy=pt.y-r.a[1],dz=pt.z-r.a[2],d=Math.hypot(dx,dy,dz);if(d<bd){bd=d;best=i}});
 return bd<240?best:-1};
const tap=(x,y)=>{const rc=stage.getBoundingClientRect();ndc.set((x-rc.left)/rc.width*2-1,-((y-rc.top)/rc.height)*2+1);ray.setFromCamera(ndc,cam);
 const hit=ray.intersectObjects(pickable,false).find(h=>h.object.visible);
 if(!hit){if(open)closeBranch();return}
 const pt=pivot.worldToLocal(hit.point.clone()),nm=hit.object.userData.nm,i=regionOf(nm,pt);
 if(i>=0)openBranch(i);else if(open)closeBranch()};
let yaw=0,drag=null,userYaw=0;const pts=new Map();let pinch=null;
const zb=$('zoom');const zoomUI=()=>{if(!zb)return;zb.querySelector('[data-z="in"]').disabled=zt>=3.19;zb.querySelector('[data-z="out"]').disabled=zt<=1.01;zb.querySelector('[data-z="0"]').disabled=zt<=1.01&&Math.abs(userYaw)<.01};
if(zb){zb.addEventListener('pointerdown',e=>e.stopPropagation());zb.addEventListener('click',e=>{const b=e.target.closest('button');if(!b)return;const z=b.dataset.z;if(z==='in')setZoom(zt*1.45);else if(z==='out')setZoom(zt/1.45);else{userYaw=0;setZoom(1)}})}
stage.addEventListener('wheel',e=>{if(!e.ctrlKey)return;e.preventDefault();setZoom(zt*Math.exp(-e.deltaY*.01))},{passive:false});
const pdist=()=>{const [a,b]=[...pts.values()];return Math.hypot(a.x-b.x,a.y-b.y)||1};
stage.addEventListener('pointerdown',e=>{if(e.target.closest('.bbox,.zoom'))return;pts.set(e.pointerId,{x:e.clientX,y:e.clientY});if(pts.size===2){drag=null;pinch={d:pdist(),z:zt}}});
addEventListener('pointermove',e=>{if(!pts.has(e.pointerId))return;pts.set(e.pointerId,{x:e.clientX,y:e.clientY});if(pinch&&pts.size===2)setZoom(pinch.z*pdist()/pinch.d)});
const pend=e=>{pts.delete(e.pointerId);if(pts.size<2)pinch=null};addEventListener('pointerup',pend);addEventListener('pointercancel',pend);
stage.addEventListener('pointerdown',e=>{if(e.target.closest('.bbox,.zoom')||pts.size>1)return;drag={x:e.clientX,y:e.clientY,y0:userYaw,moved:false};if(!open)manualUntil=performance.now()+12000});
addEventListener('pointermove',e=>{if(!drag)return;const dx=e.clientX-drag.x;if(Math.abs(dx)>6||Math.abs(e.clientY-drag.y)>6)drag.moved=true;if(drag.moved){userYaw=drag.y0+dx*.008;zoomUI()}});
addEventListener('pointerup',e=>{if(drag&&!drag.moved&&!pinch)tap(e.clientX,e.clientY);drag=null});
addEventListener('pointercancel',()=>drag=null);

const loader=new GLTFLoader();loader.setMeshoptDecoder(MeshoptDecoder);
const onProg=x=>{load.textContent=`3B model yükleniyor… ${Math.round(x.loaded/1024)} KB`};
const onLoad=g=>{
 g.scene.traverse(o=>{if(o.isMesh){o.geometry.computeVertexNormals();
  const nm=(o.name||o.parent?.name||'').replace(/_\d+$/,'');
  let m;
  if(nm==='m_tendon')m=new THREE.MeshStandardMaterial({color:0xd8c2ae,roughness:.45});
  else if(nm.startsWith('m_'))m=new THREE.MeshStandardMaterial({color:0xa5403a,roughness:.42});
  else if(nm.startsWith('disc'))m=new THREE.MeshStandardMaterial({color:0x7fd1b9,roughness:.5});
  else if(nm==='brain')m=new THREE.MeshStandardMaterial({color:0xd9b3a8,roughness:.6});
  else if(nm==='cartilage')m=new THREE.MeshStandardMaterial({color:0xcfd6cf,roughness:.7,transparent:true,opacity:.55});
  else m=new THREE.MeshStandardMaterial({color:0xe9e4d8,roughness:.62});
  m.emissive=new THREE.Color(0xf2a541);m.emissiveIntensity=0;
  m.userData={t:0,v:0,o:1,ot:1,base:m.color.clone()};mats[nm]=m;o.material=m;o.userData.nm=nm;pickable.push(o);
  if(nm.startsWith('m_')){muscleMeshes.push(o);o.renderOrder=1}
  if(nm==='brain'){o.visible=false;brainMesh=o}}});
 const box=new THREE.Box3().setFromObject(g.scene),c=box.getCenter(new THREE.Vector3());
 g.scene.position.sub(c);
 const holder=new THREE.Group();holder.rotation.x=-Math.PI/2;holder.add(g.scene);
 holder.updateMatrixWorld(true);
 const b2=new THREE.Box3().setFromObject(holder),c2=b2.getCenter(new THREE.Vector3());holder.position.sub(c2);
 pivot.add(holder);window.REG.has3d=true;stage.classList.add('ready');load.remove();modes.hidden=false;if(zb)zb.hidden=false;zoomUI();fit();setMode(mode);select(0,false);
};
const get=async url=>{const r=await fetch(url);if(!r.ok)throw new Error(r.status);const rd=r.body.getReader(),parts=[];let n=0;
 for(;;){const {done,value}=await rd.read();if(done)break;parts.push(value);n+=value.length;onProg({loaded:n})}
 const buf=await new Blob(parts).arrayBuffer();
 return new Promise((ok,no)=>loader.parse(buf,'',g=>{onLoad(g);ok()},no))};
get('/anatomi.glb').catch(()=>{load.textContent='3B model yüklenemedi.'});

const layoutBranch=(mx,my,nolines)=>{const W=stage.clientWidth,H=stage.clientHeight,bw=bbox.offsetWidth,bh=bbox.offsetHeight;
 const right=mx<=W/2,gap=nolines?-bw/2:Math.max(36,Math.min(170,W*.16));
 let left=right?mx+gap:mx-gap-bw;left=Math.max(8,Math.min(W-bw-8,left));
 const top=Math.max(8,Math.min(H-bh-8,my-bh*.42));
 bbox.style.left=left+'px';bbox.style.top=top+'px';
 if(nolines){blines.innerHTML='';return}
 const sr=stage.getBoundingClientRect(),ex=right?left:left+bw;
 const targets=det.hidden?[...opts.children]:[$('dt')];
 blines.innerHTML=targets.map(o=>{const r=o.getBoundingClientRect(),oy=r.top-sr.top+r.height/2;
  if(oy<top+6||oy>top+bh-6)return'';const cx=(mx+ex)/2;
  return `<path d="M${mx} ${my}C${cx} ${my} ${cx} ${oy} ${ex} ${oy}" fill="none" stroke="#F2A541" stroke-width="1.6" stroke-opacity=".75"/><circle cx="${ex}" cy="${oy}" r="3" fill="#F2A541"/>`}).join('')};

const v=new THREE.Vector3();let last=performance.now(),cycleAt=last+5600;
const tick=now=>{
 const dt=Math.min(.05,(now-last)/1000);last=now;const k1=reduce?1:Math.min(1,dt*4);
 if(!open&&cur>=0&&!reduce&&zt<1.02&&now>manualUntil&&now>cycleAt){let n=cur;do{n=(n+1)%R.length}while(!R[n].a);select(n,false);cycleAt=now+5600}
 if(now<=manualUntil)cycleAt=Math.max(cycleAt,Math.min(manualUntil,now+1e7));
 const target=(cur>=0?R[cur].y:0)+(reduce||open?0:Math.sin(now/2600)*.12)+userYaw;
 yaw+=(target-yaw)*(reduce?1:Math.min(1,dt*2.2));pivot.rotation.y=yaw;
 for(const k in mats){const m=mats[k],u=m.userData;
  u.v+=(u.t-u.v)*k1;u.o+=(u.ot-u.o)*k1;
  if(k!=='cartilage'){m.color.copy(u.base).lerp(AMBER,u.v*.8);m.emissiveIntensity=u.v*.35}
  if(k!=='cartilage'&&k!=='brain'){const tr=u.o<.99;if(m.transparent!==tr){m.transparent=tr;m.depthWrite=!tr||k.startsWith('m_');m.needsUpdate=true}m.opacity=u.o}}
 if(brainMesh)brainMesh.visible=(mats.brain?.userData.v||0)>.02||(cur>=0&&R[cur].k==='neuro')
 if(cur>=0&&pivot.children.length&&!R[cur].a){mk.classList.remove('on');if(open)layoutBranch(stage.clientWidth/2,stage.clientHeight*.3,true)}
 else if(cur>=0&&pivot.children.length){const a=R[cur].a;v.set(a[0],a[1],a[2]);pivot.localToWorld(v);v.project(cam);
  const behind=v.z>1,mx=(v.x+1)/2*stage.clientWidth,my=(1-v.y)/2*stage.clientHeight;
  mk.style.transform=`translate(${mx}px,${my}px)`;mk.classList.toggle('on',!behind);
  if(open)layoutBranch(mx,my)}
 zoom+=(zt-zoom)*(reduce?1:Math.min(1,dt*6));const f=Math.min(1,Math.max(0,(zoom-1)/.6));
 if(cur>=0&&R[cur].a&&pivot.children.length){Ft.set(R[cur].a[0],R[cur].a[1],R[cur].a[2]);pivot.localToWorld(Ft);Ft.multiplyScalar(f)}else Ft.set(0,0,0);
 F.lerp(Ft,reduce?1:Math.min(1,dt*5));placeCam();
 renderer.render(scene,cam);requestAnimationFrame(tick)};
requestAnimationFrame(tick);
}
