function run(){const base=+$('use').value*(+$('fp').value),a=parseFloat(String($('area').value).replace(/,/g,''))||0,u=Math.max(1,Math.floor(num($('unit').value))||1);
if(a<=0){$('out').innerHTML='<p>바닥면적을 넣어 주세요</p>';return}
const need=Math.ceil(a/base-1e-9),cnt=Math.ceil(need/u);
$('out').innerHTML='<p>능력단위 기준 소화기 최소 개수</p><b>'+cnt+'개</b><p>기준면적 '+base+'㎡마다 1단위 → 필요 능력단위 '+need+'단위 (A급 '+u+'단위 소화기 기준)</p><p>층마다, 33㎡ 이상 거실마다, 보행거리 20m 이내 기준 때문에 실제로는 더 필요할 수 있습니다.</p>'}
live(['use','area','fp','unit'],run);
