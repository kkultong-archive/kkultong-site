$('yr').value=new Date()<new Date(2027,0,1)?'3':'2';
function run(){const R=+$('yr').value,t=g=>{const it=Math.floor(g*R/1000)*10,lt=Math.floor(it/100)*10;return{it,lt,net:g-it-lt}};
const toN=$('mode').value==='g';$('vL').textContent=toN?'세전 금액 (계약 금액)':'받고 싶은 실수령액';const v=num($('v').value);
let g=toN?v:Math.ceil(v/(1-R*.011));if(!toN)while(t(g).net<v)g++;const r=t(g);
$('out').innerHTML='<p>'+(toN?'실수령액':'세전으로 받아야 할 금액')+'</p><b>'+won(toN?r.net:g)+'</b><p>소득세 '+R+'% '+won(r.it)+' + 지방소득세 0.'+R+'% '+won(r.lt)+' = 세금 '+won(r.it+r.lt)+'</p>'+(toN?'':'<p>세전 '+won(g)+' → 실수령 '+won(r.net)+'</p>')}
live(['mode','v','yr'],run);
