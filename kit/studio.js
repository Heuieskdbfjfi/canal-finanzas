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
// Todo de una vez, con la ventana «Subir vídeos» abierta. Acaba en Visibilidad con «Programar» desplegado.
window.todo=async id=>{
  const hasta=async(f,t=40000)=>{const i=Date.now();while(!f()){if(Date.now()-i>t)throw 'tarda demasiado';await zz(300)}};
  const s=await sube(id);await hasta(()=>document.querySelector('ytcp-uploads-dialog #title-textarea #textbox'));await zz(2500);
  const r=await rellena(id);const q=document.querySelector('ytcp-uploads-dialog');
  for(let i=0;i<3;i++){q.querySelector('#next-button').click();await zz(1500)}
  q.querySelector('#second-container-expand-button')?.click();await zz(1000);return {s,...r}};
// Después: abrir el calendario, clic en el día; clic en la hora y ELEGIRLA EN LA LISTA (escribirla a veces falla):
//   [...document.querySelectorAll('tp-yt-paper-item')].find(x=>x.textContent.trim()=='17:00').scrollIntoView({block:'center'}) y clic encima.
// Captura para comprobar fecha y hora, Programar, esperar 10 s y leer el aviso. Mirar la miniatura en la lista: hay un límite diario (el 26-12-2026 entraron 4).

// SI LA CONEXIÓN VA LENTA (27-12-2026): no usar «todo». Bajar antes en segundo plano y mirar PR cada minuto; usar el SHA del commit de «subidas»:
//   window.BL={};PR={};baja=async(k,u)=>{const r=await fetch(u,{cache:'no-store'});const l=r.body.getReader(),c=[];let t=0,x;while(!(x=await l.read()).done){c.push(x.value);PR[k]=t+=x.value.length}BL[k]=new Blob(c);PR[k]='ok '+t}
//   Con PR='ok ...': meter el Blob en input[name=Filedata] como hace «pon»; luego textos, miniatura, «no es para niños» y contenido IA, en pasos cortos (cada llamada tiene 45 s).
// Sustituir uno programado: subir el nuevo, programarlo y dejar el viejo en privado (clic en «Programado» > Guardar o publicar > Privado > Guardar).
// Horas exactas de todo lo programado (29-12-2026): en …/videos/short o …/videos/upload, esperar 8 s y pegar esto. Compararlas con datos/publicados.json: el registro puede equivocarse.
window.horas=()=>[document.querySelector('#entity-name')?.innerText,...[...document.querySelectorAll('ytcp-video-row')].map(r=>{const v=r.video,s=v.scheduledPublishingDetails?.scheduledPublishings?.[0]?.scheduledTimeSeconds;return [v.title.slice(0,64),v.videoId,s?new Date(s*1000).toLocaleString('es-ES',{timeZone:'Europe/Madrid',day:'2-digit',month:'2-digit',hour:'2-digit',minute:'2-digit'}):v.privacy||v.draftStatus,v.publicMetrics?.externalViewCount||''].join(' | ')})];
