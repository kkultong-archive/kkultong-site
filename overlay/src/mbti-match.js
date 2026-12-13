const L=["ISTJ","ISFJ","INFJ","INTJ","ISTP","ISFP","INFP","INTP","ESTP","ESFP","ENFP","ENTP","ESTJ","ESFJ","ENFJ","ENTJ"];
$('ma').innerHTML=$('mb').innerHTML=L.map(x=>`<option>${x}</option>`).join('');$('ma').value='ENFP';$('mb').value='ISTJ';
const TX={
EI:{same:["둘 다 에너지 방식이 같아 쉬는 법·약속 잡는 속도가 비슷합니다. 둘 다 외향이면 활동이 많아 쉴 틈을 놓치기 쉽고, 둘 다 내향이면 만남이 줄어들 수 있으니 의식적으로 약속을 만드세요."],diff:["한쪽은 사람들과 있을 때, 다른 쪽은 혼자 있을 때 충전됩니다. 외향 쪽은 대화를, 내향 쪽은 혼자만의 시간을 서로 존중해 주면 균형이 맞습니다."]},
SN:{same:["세상을 보는 방식이 같아 말이 짧아도 통합니다. 둘 다 S면 현실적이지만 변화에 늦고, 둘 다 N이면 아이디어는 풍부하지만 실행이 흐려질 수 있습니다."],diff:["S는 구체적 사실을, N은 큰 그림을 말해서 같은 이야기를 해도 어긋나기 쉽습니다. 구체 예시와 큰 목적을 함께 이야기하는 습관이 필요합니다."]},
TF:{same:["결정 기준이 같아 갈등 때 서로의 방식이 이해됩니다. 둘 다 T면 감정 표현을, 둘 다 F면 사실 확인을 의식적으로 챙기세요."],diff:["T는 해결책을, F는 공감을 먼저 줘서 오해가 생길 수 있습니다. 위로가 필요한지 해결책이 필요한지 먼저 물어보면 좋습니다."]},
JP:{same:["생활 리듬이 비슷해 일정과 정리 문제가 적습니다. 둘 다 J면 융통성이, 둘 다 P면 마감 관리가 약해질 수 있습니다."],diff:["J는 미리 정하길, P는 열어 두길 원해서 일정 문제로 부딪힙니다. 큰 틀은 J가 정하고 세부는 P에게 자유를 주는 식의 합의가 도움이 됩니다."]}};
const AX=[["EI","에너지 방식"],["SN","정보 받아들이기"],["TF","결정 방식"],["JP","생활 리듬"]];
$('go').onclick=()=>{
 const a=$('ma').value,b=$('mb').value;let sc=50;
 const rows=AX.map(([k,nm],i)=>{const same=a[i]===b[i];
  if(k==='SN')sc+=same?20:-5;else if(k==='JP')sc+=same?10:0;else if(k==='EI')sc+=same?5:8;else sc+=same?5:7;
  const t=TX[k][same?'same':'diff'][0];
  return `<div style="border:1px solid #e5e4de;border-radius:10px;padding:10px 12px;margin:8px 0"><b>${nm}</b> <span class="note">${a[i]} ↔ ${b[i]} · ${same?'같음':'다름'}</span><br>${t}</div>`}).join('');
 sc=Math.max(35,Math.min(99,sc));
 const m=sc>=85?'대화가 잘 통하고 편한 조합':sc>=70?'차이를 알고 배려하면 좋은 조합':sc>=55?'서로 다른 점이 많아 대화가 필요한 조합':'다름이 커서 이해가 필요한 조합';
 $('out').innerHTML=`<div class="big" style="text-align:center"><div style="font-size:15px">${a} × ${b}</div><div style="font-size:44px;font-weight:800;color:#b97a00">${sc}점</div><div style="font-size:16px">${m}</div></div>${rows}<p class="note">재미용 수치이며 관계를 예측하지 않습니다.</p>`};
$('go').click();
