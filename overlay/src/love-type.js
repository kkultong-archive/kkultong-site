const Q=[["A","연락이 평소보다 늦으면 나를 싫어하게 된 건 아닌지 불안해진다"],["A","상대의 마음이 식을까 봐 자주 확인하고 싶다"],["A","혼자 남겨질까 봐 두려운 마음이 든다"],["A","작은 말투 변화에도 신경이 써서 계속 생각한다"],["A","상대가 나만큼 나를 좋아하는지 자주 의심된다"],["V","상대가 너무 가까이 다가오면 답답하고 거리를 두고 싶다"],["V","힘들 때도 상대에게 기대기보다 혼자 해결하는 편이다"],["V","속마음이나 깊은 감정을 이야기하는 것이 불편하다"],["V","관계가 진지해질수록 도망치고 싶어진다"],["V","연애에서도 나만의 시간과 공간이 훨씬 중요하다"]];
const O=["전혀 아니다","아니다","보통이다","그렇다","매우 그렇다"];
$('lq').innerHTML='<div id="pg" class="note" style="margin-bottom:10px"></div>'+Q.map((q,i)=>`<fieldset style="border:0;padding:0;margin:0 0 16px"><legend style="font-weight:700;margin-bottom:6px">${i+1}. ${q[1]}</legend><div style="display:flex;gap:6px;flex-wrap:wrap">${O.map((o,j)=>`<label style="padding:7px 10px;border:1px solid #e5e4de;border-radius:8px;cursor:pointer"><input type="radio" name="q${i}" value="${j+1}"> ${o}</label>`).join('')}</div></fieldset>`).join('')+'<button class="btn" type="button" id="go">결과 보기</button> <span id="msg" class="note"></span>';
const upd=()=>{const n=Q.filter((_,i)=>document.querySelector(`input[name=q${i}]:checked`)).length;$('pg').textContent='답한 문항 '+n+' / '+Q.length};
$('lq').addEventListener('change',upd);upd();
const TY={
"안정형":["관계에서 편안하게 가까워지고 필요할 때 도움을 청할 줄 압니다. 혼자 있는 시간과 함께하는 시간의 균형이 좋습니다.","상대의 불안·회피 패턴을 비난하지 말고 안전한 대화 환경을 만들어 주세요. 안정형도 지치면 불안해질 수 있으니 자신의 한계를 말하세요."],
"불안형":["관계에 마음을 많이 쓰고 사랑을 깊이 느끼지만 상대의 반응에 크게 흔들립니다. 확인받고 싶은 마음이 강합니다.","연락 빈도로 사랑을 재지 말고 필요한 것을 구체적으로 부탁하세요. 불안이 올라오면 바로 연락하기 전에 10분 정리해 보세요."],
"회피형":["독립적이고 자기 공간을 중시하며 감정 표현을 어려워합니다. 가까워질수록 부담을 느낄 수 있습니다.","거리를 두고 싶을 때 말없이 사라지지 말고 시간이 필요하다고 먼저 말하세요. 작은 감정부터 말로 표현하는 연습이 도움이 됩니다."],
"불안회피형":["가까워지고 싶으면서도 상처받을까 두려워 밀어내는 모습이 번갈아 나타납니다. 감정의 폭이 클 수 있습니다.","감정이 크게 흔들릴 때 바로 결론 내리지 말고 하루 뒤 다시 이야기하세요. 믿을 수 있는 사람이나 상담에서 패턴을 말로 정리해 보는 것이 도움이 됩니다."]};
$('go').onclick=()=>{
 let a=0,v=0,miss=0;Q.forEach((q,i)=>{const c=document.querySelector(`input[name=q${i}]:checked`);if(!c){miss++;return}if(q[0]==='A')a+=+c.value;else v+=+c.value});
 if(miss){$('msg').textContent='아직 '+miss+'개 문항이 남았습니다.';return}$('msg').textContent='';
 const A=a/5,V=v/5;const hiA=A>=3.2,hiV=V>=3.2;
 const t=hiA&&hiV?"불안회피형":hiA?"불안형":hiV?"회피형":"안정형";const d=TY[t];
 const bar=(n,x,c)=>`<div style="margin:8px 0"><div style="display:flex;justify-content:space-between;font-size:14px"><b>${n}</b><span>${x.toFixed(1)} / 5</span></div><div style="height:10px;background:#ecebe5;border-radius:6px;overflow:hidden"><div style="width:${x/5*100}%;height:100%;background:${c}"></div></div></div>`;
 const r=$('lres');r.style.display='block';
 r.innerHTML=`<div class="big" style="font-size:34px;text-align:center">${t}</div><p>${d[0]}</p><h3>관계에서 도움이 되는 태도</h3><p>${d[1]}</p><h3>점수</h3>${bar('관계 불안',A,'#e9a516')}${bar('친밀감 회피',V,'#3b7dd8')}<p class="note">간이 테스트이며 진단이 아닙니다. 점수 3.2 이상을 높음으로 봅니다. 상황과 상대에 따라 달라질 수 있습니다.</p><button class="btn" type="button" id="again" style="background:#fff">다시 하기</button>`;
 r.scrollIntoView({behavior:'smooth'});
 $('again').onclick=()=>{document.querySelectorAll('#lq input').forEach(x=>x.checked=false);r.style.display='none';upd();$('lq').scrollIntoView()};
};
