// Sube y rellena un vídeo en YouTube Studio (navegador de la app, cuenta Nickel vs Dime).
// Antes: Crear > Subir vídeos (abre la ventana). Luego: await sube('id'), esperar, await rellena('id'). Después, a mano: Siguiente x3 > Programar.
const RAW='https://raw.githubusercontent.com/Heuieskdbfjfi/canal-finanzas/';
const zz=ms=>new Promise(r=>setTimeout(r,ms));
async function pon(sel,url,name,type){const b=await (await fetch(url,{cache:'no-store'})).blob();const d=new DataTransfer();d.items.add(new File([b],name,{type}));const e=document.querySelector(sel);e.files=d.files;e.dispatchEvent(new Event('change',{bubbles:true}));return b.size}
window.sube=id=>pon('input[name=Filedata]',RAW+'subidas/'+id+'.mp4',id+'.mp4','video/mp4');
window.rellena=async id=>{
  const g=await (await fetch(RAW+'main/historias/'+id+'/guion.json?'+Date.now())).json();const q=document.querySelector('ytcp-uploads-dialog')||document;
  const esc=async(s,t)=>{const e=q.querySelector(s+' #textbox');e.focus();document.execCommand('selectAll');document.execCommand('insertText',false,t);await zz(400);return e.innerText.length};
  const a=await esc('#title-textarea',g.titulo),b=await esc('#description-textarea',g.descripcion+'\n\n'+g.etiquetas.map(x=>'#'+x).join(' '));
  const m=await pon('input#file-loader',RAW+'subidas/'+id+'.jpg','miniatura.jpg','image/jpeg');
  const rad=async n=>{const r=q.querySelector('tp-yt-paper-radio-button[name='+n+']');r?.click();await zz(300);return r?.getAttribute('aria-checked')};
  const k=await rad('VIDEO_MADE_FOR_KIDS_NOT_MFK');q.querySelector('#toggle-button')?.click();await zz(1500);
  return {a,b,m,kids:k,ia:await rad('VIDEO_HAS_ALTERED_CONTENT_YES'),promo:await rad('VIDEO_PAID_PRODUCT_PLACEMENT_NO'),titulo:q.querySelector('#title-textarea #textbox').innerText,enlace:q.querySelector('a[href*="youtube.com/shorts"],a[href*="youtu.be"]')?.href}};
