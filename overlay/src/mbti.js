const Q=[
["EI","여럿이 어울리고 나면 에너지가 차오른다","혼자 쉬는 시간이 있어야 에너지가 회복된다"],
["EI","처음 보는 사람과도 먼저 말을 거는 편이다","아는 사람이 먼저 말을 걸어 주면 편하다"],
["EI","생각은 말하면서 정리되는 편이다","말하기 전에 머릿속에서 정리를 끝내는 편이다"],
["EI","주말 약속이 없으면 허전하다","주말에 아무 약속이 없으면 반갑다"],
["EI","모임에서 분위기를 이끄는 쪽이 많다","모임에서 듣거나 소수와 깊게 이야기하는 쪽이 많다"],
["EI","전화가 와도 부담이 별로 없다","전화보다 문자나 메신저가 훨씬 편하다"],
["SN","설명은 구체적인 사례와 숫자가 있어야 이해된다","설명은 큰 그림과 아이디어를 먼저 들으면 이해된다"],
["SN","검증된 방법을 따르는 것이 안심된다","새로운 방법을 시도해 보는 것이 재미있다"],
["SN","지금 눈앞의 현실과 할 일에 집중한다","앞으로의 가능성과 '만약에'를 자주 상상한다"],
["SN","사실과 경험을 이야기할 때 편하다","의미와 패턴, 비유를 이야기할 때 편하다"],
["SN","세부 사항을 잘 기억하는 편이다","전체 인상과 느낌을 더 잘 기억하는 편이다"],
["SN","실용적인 것이 좋다","독창적인 것이 좋다"],
["TF","결정할 때 논리와 원칙이 먼저 떠오른다","결정할 때 사람들의 감정과 관계가 먼저 떠오른다"],
["TF","갈등이 생기면 누가 맞는지 따져 본다","갈등이 생기면 서로의 마음이 상하지 않는 방법부터 찾는다"],
["TF","친구가 고민을 말하면 해결책을 알려 주고 싶다","친구가 고민을 말하면 먼저 공감해 주고 싶다"],
["TF","냉정하다는 말을 들은 적이 있다","감정적이라는 말을 들은 적이 있다"],
["TF","칭찬보다 정확한 피드백이 더 도움이 된다","정확한 피드백도 따뜻한 말투로 들어야 받아들여진다"],
["TF","공정함이 배려보다 중요하다","배려가 공정함만큼 중요하다"],
["JP","일정을 미리 짜고 그대로 하면 마음이 편하다","그날 기분과 상황에 따라 유연하게 움직이는 것이 편하다"],
["JP","할 일은 마감보다 훨씬 일찍 끝내 둔다","마감이 가까워져야 집중이 잘된다"],
["JP","물건과 파일이 정해진 자리에 있어야 한다","어디 있는지만 알면 정리가 덜 되어도 괜찮다"],
["JP","여행은 시간표와 예약을 꼼꼼히 짠다","여행은 큰 틀만 정하고 가서 정한다"],
["JP","결정을 빨리 내리고 마무리하는 편이다","선택지를 열어 두고 더 알아보고 싶다"],
["JP","계획이 갑자기 바뀌면 스트레스를 받는다","계획이 바뀌어도 오히려 신선하다"]];
const TY={
ISTJ:["청렴한 관리자","책임감이 강하고 원칙과 사실을 중시합니다. 맡은 일은 끝까지 해내고 약속을 지킵니다.","성실함, 꼼꼼함, 신뢰감","변화나 새로운 방식에 늦게 반응할 수 있음","회계, 행정, 공무, 품질관리, 법무"],
ISFJ:["따뜻한 수호자","조용히 주변을 챙기고 기억하는 사람입니다. 실질적인 도움을 주며 안정을 만듭니다.","배려심, 세심함, 헌신","거절을 어려워해 혼자 떠안기 쉬움","간호, 교육, 상담, 사무지원, 서비스"],
INFJ:["통찰력 있는 조언자","깊은 의미와 사람의 성장을 생각하는 이상주의자입니다. 조용하지만 신념이 단단합니다.","통찰, 공감, 장기 비전","완벽주의와 지나친 기대로 지치기 쉬움","상담, 글쓰기, 교육, 기획, 비영리"],
INTJ:["전략가","독립적으로 큰 계획을 세우고 효율적으로 실행합니다. 논리와 장기 목표를 중시합니다.","분석력, 계획력, 독립심","감정 표현이 적어 차갑게 보일 수 있음","전략기획, 개발, 연구, 컨설팅, 투자"],
ISTP:["실용적인 해결사","말보다 손과 행동으로 문제를 풉니다. 위기에서 침착하고 도구와 원리를 잘 다룹니다.","침착함, 적응력, 문제 해결","장기 계획과 감정 표현이 부담스러울 수 있음","엔지니어, 정비, 보안, 운동, 현장 기술"],
ISFP:["온화한 예술가","조용히 자기만의 감각과 가치를 지키며 현재를 음미합니다. 강요하지 않는 다정함이 있습니다.","감수성, 유연함, 진정성","갈등을 피하다 속으로 쌓아 둘 수 있음","디자인, 요리, 사진, 케어, 반려동물 관련"],
INFP:["이상주의 중재자","내면의 가치와 진정성을 중시하며 사람과 이야기에 깊이 공감합니다. 상상력이 풍부합니다.","공감, 창의성, 가치 중심","현실 업무와 마감에 부담을 느낄 수 있음","작가, 상담, 콘텐츠, 교육, 비영리"],
INTP:["논리적인 탐구자","원리를 파고들고 아이디어를 구조화하는 것을 좋아합니다. 호기심이 끝이 없습니다.","분석, 독창성, 객관성","결론을 미루거나 실행이 늦어질 수 있음","연구, 개발, 데이터, 설계, 학문"],
ESTP:["활동적인 도전가","즉각 행동하며 상황을 읽는 감각이 뛰어납니다. 위기에 강하고 분위기를 살립니다.","추진력, 현실감각, 사교성","충동적 결정과 장기 계획 부족","영업, 창업, 운동, 응급, 이벤트"],
ESFP:["자유로운 연예인","지금 이 순간을 즐기고 주변을 즐겁게 합니다. 사람에 대한 관심과 친화력이 높습니다.","유쾌함, 친화력, 현장 적응","지루한 반복과 장기 준비가 힘들 수 있음","서비스, 방송, 교육, 행사, 판매"],
ENFP:["열정적인 활동가","새로운 사람과 아이디어에 설레며 가능성을 나눕니다. 주변에 에너지를 줍니다.","열정, 아이디어, 사람 이해","시작은 많고 마무리가 약할 수 있음","기획, 마케팅, 교육, 콘텐츠, 상담"],
ENTP:["재기 넘치는 토론가","논쟁과 아이디어 확장을 즐기며 기존 방식을 새롭게 봅니다. 임기응변이 좋습니다.","창의성, 말솜씨, 도전정신","세부 실행과 반복 업무가 약할 수 있음","창업, 기획, 컨설팅, 개발, 법무"],
ESTJ:["엄격한 관리자","조직과 규칙을 세우고 일을 효율적으로 밀어붙입니다. 책임을 분명히 합니다.","리더십, 조직력, 추진력","융통성이 부족해 보일 수 있음","경영, 관리, 군·공무, 운영, 금융"],
ESFJ:["사교적인 외교관","사람들을 챙기고 화합을 만듭니다. 전통과 예의를 중시하고 협력을 잘합니다.","친화력, 책임감, 배려","남의 평가에 예민해질 수 있음","교육, 의료, 인사, 서비스, 행사"],
ENFJ:["정의로운 사회운동가","사람의 가능성을 보고 이끌어 주는 리더입니다. 공감과 설득력이 높습니다.","공감, 리더십, 소통","타인을 챙기느라 자신을 돌보지 못할 수 있음","교육, 상담, 인사, 홍보, 비영리"],
ENTJ:["대담한 통솔자","목표를 정하고 사람과 자원을 조직해 성과를 냅니다. 결단력이 있습니다.","결단력, 전략, 추진력","타인의 속도와 감정을 놓칠 수 있음","경영, 창업, 법조, 컨설팅, 프로젝트 관리"]};
const mq=$('mq');
mq.innerHTML='<div id="pg" class="note" style="margin-bottom:10px"></div>'+Q.map((q,i)=>`<fieldset style="border:0;padding:0;margin:0 0 16px"><legend style="font-weight:700;margin-bottom:6px">${i+1}. 나에게 더 가까운 쪽은?</legend><label style="display:block;padding:8px 10px;border:1px solid #e5e4de;border-radius:8px;margin-bottom:6px;cursor:pointer"><input type="radio" name="q${i}" value="0"> ${q[1]}</label><label style="display:block;padding:8px 10px;border:1px solid #e5e4de;border-radius:8px;cursor:pointer"><input type="radio" name="q${i}" value="1"> ${q[2]}</label></fieldset>`).join('')+'<button class="btn" type="button" id="go">결과 보기</button> <span id="msg" class="note"></span>';
const upd=()=>{const n=Q.filter((_,i)=>document.querySelector(`input[name=q${i}]:checked`)).length;$('pg').textContent='답한 문항 '+n+' / '+Q.length};
mq.addEventListener('change',upd);upd();
$('go').onclick=()=>{
 const sc={E:0,I:0,S:0,N:0,T:0,F:0,J:0,P:0};let miss=0;
 Q.forEach((q,i)=>{const c=document.querySelector(`input[name=q${i}]:checked`);if(!c){miss++;return}sc[q[0][+c.value]]++});
 if(miss){$('msg').textContent='아직 '+miss+'개 문항이 남았습니다.';return}
 $('msg').textContent='';
 const ax=[['E','I'],['S','N'],['T','F'],['J','P']];
 const t=ax.map(([a,b])=>sc[a]>sc[b]?a:b).join('');
 const d=TY[t];
 const bars=ax.map(([a,b])=>{const pa=Math.round(sc[a]/6*100),w=Math.abs(sc[a]-sc[b]);return `<div style="margin:8px 0"><div style="display:flex;justify-content:space-between;font-size:14px"><span><b>${a}</b> ${sc[a]}</span><span>${w<=1?'경계 (두 쪽 설명을 함께 읽어 보세요)':''}</span><span>${sc[b]} <b>${b}</b></span></div><div style="height:10px;background:#ecebe5;border-radius:6px;overflow:hidden"><div style="width:${pa}%;height:100%;background:#e9a516"></div></div></div>`}).join('');
 const r=$('mres');r.style.display='block';
 r.innerHTML=`<div class="big" style="font-size:34px;text-align:center">${t}</div><p style="text-align:center;font-size:18px;font-weight:700;margin:4px 0 14px">${d[0]}</p><p>${d[1]}</p><ul><li><b>강점</b> ${d[2]}</li><li><b>조심할 점</b> ${d[3]}</li><li><b>어울리는 일</b> ${d[4]}</li></ul><h3>축별 점수</h3>${bars}<p class="note">간이 테스트 결과이며 공식 MBTI 결과와 다를 수 있습니다. 같은 유형이라도 사람마다 다릅니다.</p><button class="btn" type="button" id="again" style="background:#fff">다시 하기</button> <a class="btn" href="../mbti-match/index.html" style="background:#fff;text-decoration:none">궁합 보러 가기</a>`;
 r.scrollIntoView({behavior:'smooth'});
 $('again').onclick=()=>{document.querySelectorAll('#mq input').forEach(x=>x.checked=false);r.style.display='none';upd();mq.scrollIntoView()};
};
