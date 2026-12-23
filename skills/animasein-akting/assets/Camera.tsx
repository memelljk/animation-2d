import React from 'react';
import {AbsoluteFill,useCurrentFrame} from 'remotion';
import {cameraPose} from './camera-pose.mjs';
type Pose = Partial<Record<'zoom'|'x'|'y'|'rotate'|'blur',number>>;
type Props = {from?:Pose;to?:Pose;start?:number;duration?:number;easing?:(t:number)=>number;origin?:string;shake?:number;shakeSpeed?:number;children:React.ReactNode};
export function Camera({children,origin='50% 50%', ...motion}:Props) {
  const p=cameraPose(useCurrentFrame(),motion);
  const transform=['translate('+p.x+'px,'+p.y+'px)','rotate('+p.rotate+'deg)','scale('+p.zoom+')'].join(' ');
  return <AbsoluteFill style={{overflow:'hidden'}}><AbsoluteFill style={{transformOrigin:origin,transform,filter:p.blur>0?'blur('+p.blur+'px)':undefined}}>{children}</AbsoluteFill></AbsoluteFill>;
}
