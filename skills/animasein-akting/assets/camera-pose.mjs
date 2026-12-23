export function cameraPose(frame,{from={},to={},start=0,duration=60,easing=u=>u*u*(3-2*u),shake=0,shakeSpeed=1}={}){
 const t=duration<=0?Number(frame>=start):Math.max(0,Math.min(1,(frame-start)/duration));
 const u=easing(t),pose={};
 for(const k of ['zoom','x','y','rotate','blur']){
  const a=from[k]??(k==='zoom'?1:0);
  pose[k]=a+((to[k]??a)-a)*u;
 }
 if(shake&&t>0&&t<1){
  const amp=Math.sin(t*Math.PI)*shake,phase=(frame-start)*shakeSpeed;
  pose.x+=amp*Math.sin(phase*1.79);pose.y+=amp*Math.sin(phase*2.31+.85);
 }
 return pose;
}
