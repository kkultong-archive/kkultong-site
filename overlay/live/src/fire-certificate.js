function run(){const b=$('biz').value,f=v=>parseFloat(String($(v).value).replace(/,/g,''))||0,sh=(i,o)=>{$(i).style.display=o?'':'none'};
const fl=$('floor').value,loc=b=='food'||b=='pc';
sh('gF',b=='food');sh('gL',loc);sh('gD',loc&&fl=='g');sh('gA',b=='academy');sh('gO',b=='academy'&&$('near').value=='aca');
const say=(h,t)=>{$('out').innerHTML='<p>확인 결과</p><b>'+h+'</b><p>'+t+'</p>'},Y='대상입니다',N='대상이 아닙니다',Q='소방서에 확인하세요';
const free=fl=='g'&&$('door').value=='y'&&$('duplex').value=='n';
if(b=='food'){const a=f('farea'),m=fl=='b'?66:100;if(a<=0)return say('넓이를 넣어 주세요','영업장 바닥면적이 필요합니다.');
if(a<m)return say(N,(fl=='b'?'지하층':'지상층')+' 기준 '+m+'㎡보다 작습니다. 넓히거나 옆 가게를 합치면 다시 확인하세요.');
return free?say(N,'1층이고 문이 바깥 땅과 바로 이어져 빠집니다.'):say(Y,(fl=='b'?'지하층':'지상층')+' 기준 '+m+'㎡ 이상입니다.'+(fl=='g'?' 1층이어도 '+($('door').value=='n'?'복도를 거쳐 들어가는 가게':'복층 가게')+'는 빠지지 않습니다.':''))}
if(b=='pc')return free?say(N,'1층이고 문이 바깥 땅과 바로 이어져 빠집니다.'):say(Y,'넓이와 관계없습니다.'+(fl=='g'?' 1층이어도 '+($('door').value=='n'?'복도를 거쳐 들어가는 가게':'복층 가게')+'는 빠지지 않습니다.':' 1층이 아니면 작아도 대상입니다.'));
if(b=='academy'){const r=f('room'),h=f('hall'),n=Math.round(r/1.9+h/4.6),w=$('near').value,c='수용인원 '+n.toLocaleString('ko-KR')+'명으로 계산됩니다. ';if(r+h<=0)return say('넓이를 넣어 주세요','강의실 등 넓이가 필요합니다.');
if($('wall').value=='y'&&(n<300||w!='none')&&w!='none'&&n>=100)return say(n>=300?Q:N,c+(n>=300?'300명 이상이면 대상이지만, 방화구획으로 나뉜 학원은 빠질 수 있습니다. 도면을 보여 주고 물어보세요.':'같은 건물의 다른 가게와 방화구획으로 나뉘어 있어 빠집니다.'));
if(n>=300)return say(Y,c+'300명 이상이면 혼자 있어도 대상입니다.');
if(w=='aca'){const t=n+f('other');if(t<300)return say(N,c+'다른 학원과 합쳐도 '+t.toLocaleString('ko-KR')+'명이라 300명 아래입니다.');return n>=100?say(Y,c+'다른 학원과 합쳐 '+t.toLocaleString('ko-KR')+'명입니다. 운영자가 달라도 합쳐서 셉니다.'):say($('wall').value=='y'?N:Q,c+($('wall').value=='y'?'방화구획으로 나뉘어 있습니다.':'우리 학원은 100명 아래지만 합치면 '+t.toLocaleString('ko-KR')+'명입니다. 어떻게 볼지 관할 소방서에 물어보세요.'))}
if(n>=100&&w!='none')return say(Y,c+'100명 이상이고 같은 건물에 '+(w=='dorm'?'기숙사':'다른 다중이용업소')+'가 있습니다.');
return say(N,c+(n>=100?'300명 아래이고 같은 건물에 해당하는 곳이 없습니다. 나중에 다른 학원이나 노래방이 들어오면 바뀔 수 있습니다.':'100명 아래입니다. 강의실을 늘리면 다시 계산하세요.'))}
if(b=='esc')return say(Y,'2022년부터 다중이용업소에 들어간 업종입니다. 놀이시설 종류에 따라 다를 수 있으니 등록 종류를 소방서에 함께 알려 주세요.');
if(b=='bath')return say(Q,'찜질 시설이 있고 물로 씻는 곳을 뺀 수용인원이 100명 이상이면 대상입니다. 찜질 시설을 갖춘 다른 형태도 대상이 될 수 있습니다.');
if(b=='golf')return say(Y,'실내에 방을 하나 이상 나눠 만들어 골프를 치게 하는 곳이면 대상입니다. 방을 나누지 않았다면 소방서에 확인하세요.');
if(b=='etc')return say(Q,'옷가게, 미용실, 사무실처럼 이 목록에 없는 업종은 대개 대상이 아닙니다. 방을 여러 개로 나누거나 잠을 자는 가게라면 소방서에 확인하세요.');
say(Y,'넓이나 층과 관계없이 완비증명서를 받아야 하는 업종입니다.')}
live(['biz','farea','floor','door','duplex','room','hall','near','other','wall'],run);
