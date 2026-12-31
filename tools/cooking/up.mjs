import {createRequire} from 'module';import fs from 'fs';import {execFileSync} from 'child_process';
const require=createRequire(import.meta.url);
const tf=require('@tensorflow/tfjs');const w=require('@tensorflow/tfjs-backend-wasm');
w.setWasmPaths(process.cwd()+'/node_modules/@tensorflow/tfjs-backend-wasm/dist/');
await tf.setBackend('wasm');await tf.ready();
const kind=process.argv[2];const S=4;
const D=`node_modules/@upscalerjs/${kind}/models/x4/`;
const L=tf.layers.Layer;const g=i=>Array.isArray(i)?i[0]:i;
class MB extends L{constructor(){super({});this.beta=.2}call(i){return tf.mul(g(i),.2)}static get className(){return 'MultiplyBeta'}}
class PS extends L{constructor(){super({})}computeOutputShape(s){return[s[0],s[1],s[2],3]}call(i){return tf.depthToSpace(g(i),S,'NHWC')}static get className(){return 'PixelShuffle4x'}}
tf.serialization.registerClass(MB);tf.serialization.registerClass(PS);
const j=JSON.parse(fs.readFileSync(D+'model.json'));
const bufs=j.weightsManifest[0].paths.map(p=>fs.readFileSync(D+p));const b=Buffer.concat(bufs);
const m=await tf.loadLayersModel({load:async()=>({modelTopology:j.modelTopology,weightSpecs:j.weightsManifest[0].weights,weightData:b.buffer.slice(b.byteOffset,b.byteOffset+b.length)})});
for(const f of process.argv.slice(3)){const t=Date.now();
 const [W,H]=execFileSync('python3',['-c',`from PIL import Image;print(*Image.open("${f}").size)`]).toString().trim().split(' ').map(Number);
 const raw=execFileSync('python3',['-c',`import sys;from PIL import Image;sys.stdout.buffer.write(Image.open("${f}").convert("RGB").tobytes())`],{maxBuffer:1e9});
 const T=64,P=8;const out=Buffer.alloc(W*H*S*S*3);
 for(let y=0;y<H;y+=T)for(let x=0;x<W;x+=T){const x0=Math.max(0,x-P),y0=Math.max(0,y-P),x1=Math.min(W,x+T+P),y1=Math.min(H,y+T+P),w=x1-x0,h=y1-y0;
  const a=new Float32Array(w*h*3);for(let r=0;r<h;r++)for(let c=0;c<w*3;c++)a[r*w*3+c]=raw[((y0+r)*W+x0)*3+c]/255;
  const o=tf.tidy(()=>m.predict(tf.tensor4d(a,[1,h,w,3])).clipByValue(0,1).mul(255).round().dataSync());
  const ex=Math.min(x+T,W),ey=Math.min(y+T,H);
  for(let Y=y*S;Y<ey*S;Y++)for(let X=x*S;X<ex*S;X++)for(let c=0;c<3;c++)out[(Y*W*S+X)*3+c]=o[((Y-y0*S)*w*S+(X-x0*S))*3+c];}
 const n=f.replace('.jpg',`_${kind}.png`);execFileSync('python3',['-c',`import sys;from PIL import Image;Image.frombytes("RGB",(${W*S},${H*S}),sys.stdin.buffer.read()).save("${n}")`],{input:out,maxBuffer:1e9});
 console.log(n,(Date.now()-t)/1000);}
