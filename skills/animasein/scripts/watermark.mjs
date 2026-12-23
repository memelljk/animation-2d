// Pixel coordinates on the final canvas. The PNG already includes opacity and shadow.
export const assetURL = new URL('../assets/watermark-animasein.png',import.meta.url);
export function placement(frame,fps=30,width=1080) {
  if(!Number.isInteger(frame)||frame<0||!(fps>0)||!(width>0)) throw RangeError('Invalid timeline or screen width');
  const k=width/1080;
  return [frame<Math.round(35*fps)?56:556,186,468,108].map(value=>value*k);
}
export function watermark(ctx,logo,frame,fps=30) {
  ctx.save();
  ctx.resetTransform();
  ctx.globalAlpha=1;
  ctx.globalCompositeOperation='source-over';
  ctx.shadowColor='transparent';
  ctx.filter='none';
  ctx.drawImage(logo,...placement(frame,fps,ctx.canvas.width));
  ctx.restore();
}
