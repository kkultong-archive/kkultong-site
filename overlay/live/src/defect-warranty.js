const DW=[[2,'마감','도배·타일·페인트·가구'],[3,'설비·창호','배관·난방·창문·전기·단열'],[5,'방수·지붕','방수층·지붕·콘크리트'],[10,'뼈대·지반','기둥·보·내력벽·지반']];
const dwP=v=>{const m=/^(\d{4})-(\d\d)-(\d\d)$/.exec(v);return m?new Date(+m[1],+m[2]-1,+m[3]):null};
const dwE=(d,y)=>{const e=new Date(d.getFullYear()+y,d.getMonth(),d.getDate());if(e.getMonth()!=d.getMonth())e.setDate(0);return e};
const dwF=d=>d.getFullYear()+'.'+(d.getMonth()+1)+'.'+d.getDate()+'.';
const dwL=e=>{const n=new Date();return Math.round((e-new Date(n.getFullYear(),n.getMonth(),n.getDate()))/864e5)};
const dwS=n=>n>0?n.toLocaleString('ko-KR')+'일 남음':n==0?'오늘까지 확인':'지남';
function dwT(t,d,w){return '<h3>'+t+'</h3><div class="tbl"><table><thead><tr><th>공사</th><th>끝나는 날</th><th>남은 날</th></tr></thead><tbody>'+DW.filter(x=>!w||x[0]==w).map(x=>{const e=dwE(d,x[0]);return '<tr><td><b>'+x[1]+' '+x[0]+'년</b><br>'+x[2]+'</td><td>'+dwF(e)+'</td><td>'+dwS(dwL(e))+'</td></tr>'}).join('')+'</tbody></table></div>'}
function run(){const d=dwP($('day').value),u=dwP($('use').value),w=+$('what').value;
if(!d){$('out').innerHTML='<p>집을 넘겨받은 날을 넣어 주세요</p>';$('tb').innerHTML='';return}
const r=DW.filter(x=>!w||x[0]==w).map(x=>[x,dwE(d,x[0])]),n=r.find(x=>dwL(x[1])>0);
$('out').innerHTML=dwL(d)>0?'<p>아직 입주 전입니다</p><b>'+dwF(d)+'부터 셉니다</b><p>아래 표는 그날 집을 넘겨받는다고 본 날짜입니다.</p>':n?'<p>집 안에서 '+(w?'이 공사가':'가장 먼저')+' 끝나는 날</p><b>'+dwF(n[1])+'</b><p>'+n[0][1]+' '+n[0][0]+'년, '+dwL(n[1]).toLocaleString('ko-KR')+'일 남았습니다. 이날이 되기 전에 서면으로 청구하세요.</p>':'<p>집 안 하자 기간</p><b>'+(dwL(r[r.length-1][1])==0?'오늘까지 확인하세요':'지났습니다')+'</b><p>'+(w&&w<10?'원인이 다른 공사라면 기간이 남아 있을 수 있습니다. 「전부 보기」로 확인하세요.':'기간 안에 이미 청구한 기록이 있다면 찾아 두세요.')+'</p>';
$('tb').innerHTML=dwT('집 안',d,w)+(u?dwT('복도·옥상·주차장',u,w):'')}
live(['day','what','use'],run);
