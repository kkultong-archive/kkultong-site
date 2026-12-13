const AN=["쥐","소","호랑이","토끼","용","뱀","말","양","원숭이","닭","개","돼지"],BR=["자","축","인","묘","진","사","오","미","신","유","술","해"],ST=["갑","을","병","정","무","기","경","신","임","계"],EL=["목","목","화","화","토","토","금","금","수","수"],CL=["청","청","적","적","황","황","백","백","흑","흑"];
const DAY=["일","월","화","수","목","금","토"];
function zod(m,d){const k=m*100+d;if(k>=1222||k<120)return"염소자리";if(k<219)return"물병자리";if(k<321)return"물고기자리";if(k<420)return"양자리";if(k<521)return"황소자리";if(k<622)return"쌍둥이자리";if(k<723)return"게자리";if(k<823)return"사자자리";if(k<923)return"처녀자리";if(k<1023)return"천칭자리";if(k<1123)return"전갈자리";return"사수자리"}
$('go').onclick=()=>{
 const v=$('bd').value;if(!v){$('out').innerHTML='<p class="note">생년월일을 넣어 주세요.</p>';return}
 const [y,m,d]=v.split('-').map(Number);const dt=new Date(y,m-1,d);
 const a=((y-4)%12+12)%12,s=((y-4)%10+10)%10;
 const gj=ST[s]+BR[a]+'년';
 const t=new Date();let nb=new Date(t.getFullYear(),m-1,d);
 if(nb<new Date(t.getFullYear(),t.getMonth(),t.getDate())){nb=new Date(t.getFullYear()+1,m-1,d)}
 const man=t.getFullYear()-y-((t.getMonth()+1<m||(t.getMonth()+1===m&&t.getDate()<d))?1:0);
 const left=Math.round((nb-new Date(t.getFullYear(),t.getMonth(),t.getDate()))/864e5);
 const same=[];for(let i=y-36;i<=y+36;i+=12)if(i>1900&&i<2100)same.push(i);
 const early=(m===1||(m===2&&d<=19));
 const prevA=(a+11)%12;
 const rows=[["띠",AN[a]+'띠'],["60갑자",gj+' ('+CL[s]+AN[a]+')'],["별자리",zod(m,d)],["태어난 요일",DAY[dt.getDay()]+'요일'],["만 나이",man+'세'],["다음 생일",left===0?'오늘이 생일입니다':left+'일 남음'],["같은 띠 해",same.join(', ')]].map(([k,v])=>`<tr><th style="text-align:left;padding:8px 10px;background:#f0efe9;width:30%">${k}</th><td style="padding:8px 10px">${v}</td></tr>`).join('');
 $('out').innerHTML=`<div class="big" style="text-align:center;font-size:34px">${AN[a]}띠 · ${zod(m,d)}</div><table style="width:100%;border-collapse:collapse;border:1px solid #e5e4de;margin-top:12px">${rows}</table>${early?`<p class="note">${m}월 ${d}일생은 입춘(2월 4일경)이나 음력 설날 기준으로는 <b>${AN[prevA]}띠</b>일 수 있습니다. 양력 연도 기준 결과는 ${AN[a]}띠입니다.</p>`:''}`};
$('go').click();
