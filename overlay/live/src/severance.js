let ot=0;$('o').addEventListener('input',()=>{ot=1});$('w').addEventListener('input',()=>{if(!ot)$('o').value=Number(num($('w').value)).toLocaleString()});
function run(){const a=new Date($('s1').value),b=new Date($('s2').value);if(isNaN(a)||isNaN(b)||b<=a){$('out').innerHTML='<b>날짜를 확인해 주세요</b>';return}
const h=Math.min(40,num($('h').value));if(h<15){$('out').innerHTML='<b>주 15시간 미만은 법정 퇴직금 대상이 아닙니다</b>';return}
const days=Math.round((b-a)/864e5),p=new Date(b);p.setMonth(p.getMonth()-3);const d3=Math.round((b-p)/864e5);
const w3=num($('w').value)*3+num($('b').value)*3/12+num($('l').value)*3/12,avg=w3/d3,ord=num($('o').value)/Math.ceil(h*1.2*365/84)*h/5,base=Math.max(avg,ord),sev=base*30*days/365;
const y=Math.floor(days/365),m=Math.floor(days%365/30.4);
if(days<365){$('out').innerHTML='<b>재직 '+days+'일 — 1년이 안 되어 법정 퇴직금 대상이 아닙니다</b><p>1년(365일)이 되려면 '+(365-days)+'일 더 일해야 합니다.</p>';return}
$('out').innerHTML='<p>예상 퇴직금 (세전)</p><b>'+won(sev)+'</b><p>재직 '+days.toLocaleString()+'일 (약 '+y+'년 '+m+'개월) · 1일 평균임금 '+won(avg)+' · 1일 통상임금 '+won(ord)+'</p><p>둘 중 큰 <b style="font-size:inherit">'+(ord>avg?'통상임금':'평균임금')+'</b>으로 계산했습니다.</p>'}
live(['s1','s2','w','b','l','o','h'],run);
