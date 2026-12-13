const pad=n=>String(n).padStart(2,'0');
const now=new Date();$('td').value=now.getFullYear()+'-'+pad(now.getMonth()+1)+'-'+pad(now.getDate());
function rng(seed){let a=seed>>>0;return()=>{a|=0;a=a+0x6D2B79F5|0;let t=Math.imul(a^a>>>15,1|a);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296}}
const P={
총운:["작은 행운이 따르는 날입니다. 미뤄 둔 일을 하나만 끝내 보세요.","무난하고 평온한 하루입니다. 서두르지 않으면 실수가 없습니다.","주변의 도움이 닿는 날입니다. 먼저 부탁해 보세요.","생각이 많아지는 날입니다. 메모로 정리하면 길이 보입니다.","기대하지 않던 소식이 들어올 수 있습니다.","컨디션이 올라오는 날입니다. 중요한 일은 오전에 하세요.","한 박자 쉬어 가면 좋은 날입니다. 무리한 약속은 피하세요.","새로운 시도에 운이 따릅니다. 작게 시작해 보세요."],
금전운:["지출을 한 번 더 확인하면 새는 돈을 막습니다.","작은 절약이 쌓이는 날입니다.","충동구매 유혹이 있습니다. 하루만 미뤄 보세요.","받을 돈이나 환급 소식을 확인해 보면 좋습니다.","큰 결정은 내일로 미루세요.","점심 한 번을 도시락으로 바꾸면 만족도가 높습니다."],
연애운:["가까운 사람에게 먼저 안부를 건네 보세요.","솔직한 한마디가 분위기를 좋게 합니다.","오해가 생기기 쉬우니 말투를 부드럽게 하세요.","새로운 만남은 평소와 다른 장소에서 생깁니다.","혼자만의 시간이 오히려 마음을 채워 줍니다.","작은 선물이나 간식이 관계를 따뜻하게 합니다."],
일운:["우선순위 세 가지만 정하면 하루가 가벼워집니다.","동료의 의견에서 힌트를 얻습니다.","마감이 있다면 오후 일찍 끝내 두세요.","보고나 정리를 해 두면 나중에 빛납니다.","회의에서는 결론부터 말하면 좋습니다.","새로운 배움이 업무에 바로 도움이 됩니다."],
건강운:["물을 평소보다 한 잔 더 마셔 보세요.","어깨와 목을 풀어 주면 개운합니다.","잠깐 걷는 것만으로 컨디션이 올라갑니다.","늦은 카페인은 피하세요.","눈이 피로한 날입니다. 화면에서 눈을 자주 떼세요.","가벼운 스트레칭이 도움이 됩니다."],
조언:["오늘은 '일단 해 보기'가 정답입니다.","말을 줄이고 들으면 얻는 날입니다.","정리 정돈이 행운을 부릅니다.","감사한 일 하나를 떠올려 보세요.","남과 비교하지 말고 어제의 나와 비교하세요.","작은 약속을 지키는 것이 큰 신뢰가 됩니다.","쉬는 것도 일의 일부입니다.","웃으면 운이 따라옵니다."]};
const COL=["빨강","주황","노랑","초록","파랑","남색","보라","분홍","하양","검정","베이지","하늘색"],DIR=["동쪽","서쪽","남쪽","북쪽","남동쪽","북서쪽"],TIME=["오전 7시","오전 10시","정오 12시","오후 2시","오후 4시","오후 7시","밤 9시"];
$('go').onclick=()=>{
 const b=$('bd').value,t=$('td').value;if(!b||!t){$('out').innerHTML='<p class="note">생년월일과 날짜를 모두 넣어 주세요.</p>';return}
 const seed=parseInt((b+t).replace(/\D/g,'').slice(0,16))%2147483647;
 const r=rng(seed),pick=a=>a[Math.floor(r()*a.length)],star=()=>1+Math.floor(r()*5);
 const keys=["총운","금전운","연애운","일운","건강운"];
 const rows=keys.map(k=>{const s=star();return `<div style="border:1px solid #e5e4de;border-radius:10px;padding:10px 12px;margin:8px 0"><b>${k}</b> <span style="color:#e9a516;letter-spacing:2px">${'★'.repeat(s)}${'☆'.repeat(5-s)}</span><br>${pick(P[k])}</div>`}).join('');
 const lucky=`<div style="display:flex;gap:8px;flex-wrap:wrap;margin:10px 0"><span class="meta">행운의 색 ${pick(COL)}</span><span class="meta">행운의 숫자 ${1+Math.floor(r()*45)}</span><span class="meta">좋은 방향 ${pick(DIR)}</span><span class="meta">좋은 시간 ${pick(TIME)}</span></div>`;
 $('out').innerHTML=`<h3>${t.replace(/-/g,'.')} 운세</h3>${rows}${lucky}<div class="note"><b>오늘의 한마디</b> ${pick(P.조언)}</div><p class="note">오락용입니다. 실제 사주·점술이 아닙니다.</p>`};
$('go').click();
