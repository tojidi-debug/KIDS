import React from 'react';
import {registerRoot,Composition,AbsoluteFill,Img,staticFile,useCurrentFrame,useVideoConfig,interpolate,Easing} from 'remotion';
// 글 층(text.png)을 줄 단위로 나눠 차례로 나타낸다. rows: [위, 높이, 왼쪽, 너비, 시작초]
const R:number[][]=[[30,118,0,1080,0.05],[148,140,0,1080,0.2],[298,42,0,1080,0.42],...[0,1,2,3,4,5].map(i=>[342+i*48,48,0,1080,0.5+i*0.06]),[640,20,0,1080,0.9],...[0,1,2,3,4].map(i=>[668+i*66,62,0,1080,0.98+i*0.13])];
const clamp={extrapolateLeft:'clamp',extrapolateRight:'clamp'} as const;
const Row:React.FC<{r:number[]}>=({r})=>{const f=useCurrentFrame();const {fps}=useVideoConfig();const [y,h,x,w,s]=r;
 const p=interpolate(f,[s*fps,(s+0.34)*fps],[0,1],{...clamp,easing:Easing.bezier(0.2,0.9,0.25,1)});
 if(f<s*fps)return null;
 return <div style={{position:'absolute',left:x,top:y+(1-p)*16,width:w,height:h,overflow:'hidden',opacity:Math.min(1,p*1.6)}}><Img src={staticFile('text.png')} style={{position:'absolute',left:-x,top:-y,width:1080,height:1920}}/></div>};
const Glints:React.FC=()=>{const f=useCurrentFrame();const {fps}=useVideoConfig();const t=f/fps;const n=26;
 return <svg width={1080} height={1920} style={{position:'absolute'}}>{Array.from({length:n},(_,i)=>{const a=Math.sin(i*91.7)*.5+.5,b=Math.sin(i*47.3+2)*.5+.5;const x=640+a*420,y=1016+b*150;const k=Math.max(0,Math.sin(t*(2.2+a*1.6)+i*2.1));const s=(2.5+b*3.5)*k;return <path key={i} d={`M${x-s*3.2} ${y}Q${x} ${y-s*.7} ${x+s*3.2} ${y}Q${x} ${y+s*.7} ${x-s*3.2} ${y}`} fill="#fff6d8" opacity={.85*k}/>})}</svg>};
const Steam:React.FC=()=>{const f=useCurrentFrame();const {fps}=useVideoConfig();const t=f/fps;
 return <svg width={1080} height={1920} style={{position:'absolute'}}>{[0,1,2].map(i=>{const u=((t/3.2+i/3)%1);const x=430+i*105,y=1275-u*170;const w=14*Math.sin(u*5+i*2);const o=Math.sin(Math.PI*u)*.5;return <path key={i} d={`M${x} ${y+70}C${x-26+w} ${y+40} ${x+28+w} ${y+14} ${x+w} ${y-22}C${x-18+w} ${y-48} ${x+10+w} ${y-66} ${x+4+w} ${y-84}`} fill="none" stroke="#fffaf0" strokeWidth={9-u*4} strokeLinecap="round" opacity={o}/>})}</svg>};
const Recipe:React.FC=()=>{return <AbsoluteFill><Img src={staticFile('bg.png')} style={{width:1080,height:1920}}/><Glints/><Steam/>{R.map((r,i)=><Row key={i} r={r}/>)}
 <Img src={staticFile('mark.png')} style={{position:'absolute',right:30,bottom:22}}/></AbsoluteFill>};
registerRoot(()=><Composition id="Recipe" component={Recipe} width={1080} height={1920} fps={30} durationInFrames={150}/>);
