# 12-23 폰 화면 고침(사장님 12:50 "모바일 다 깨지던데"): 좁은 폰·글자 크게 쓰는 폰에서 잘리고 겹치던 것
_t = '''td{white-space:normal;word-break:keep-all}'''
_theme = _t + '''
/* 12-23 폰 화면 */
[hidden]{display:none!important}
body{word-break:keep-all;overflow-wrap:break-word}
h2{text-wrap:balance}
input+span{flex:none}
.post th{text-align:left;white-space:normal}
@media(max-width:760px){
 .top2{gap:10px;padding:0 12px;height:auto;min-height:58px}.logo{font-size:19px;white-space:nowrap}.hlink{white-space:nowrap}
 input,select{font-size:16px;padding:12px 10px}
 input[type=date],input[type=time],input[type=datetime-local]{padding:12px 6px;letter-spacing:-.03em}
 .card{padding:16px 14px}.big{padding:18px 16px;margin-top:10px}.row{flex-wrap:wrap}.row>div{min-width:min(100%,8.2em)}.big b{overflow-wrap:anywhere}
   table{font-size:12.5px}.post td,.post th,.post thead th{padding:9px 3px;font-size:12.5px;letter-spacing:-.03em}.card>.btn{margin-top:10px}
 .btns .btn{padding:13px 8px}.seg button{min-width:48px}
}
@media(max-width:560px){
 .pc .th2{width:112px;margin:12px 0 12px}.pc .tx{padding:10px 0 10px 12px}.pc b{font-size:16px;-webkit-line-clamp:3}
}
'''
_h = '''@media(hover:none){#fl{display:none}}'''
_home = _h + '''
#net{width:max-content;transform:scale(var(--k,1));transform-origin:0 50%}
@media(max-width:760px){
 .hero .mn{gap:0 10px;flex:1 1 100%;justify-content:space-between;font-size:clamp(13px,4vw,16px)}.mn a{white-space:nowrap}
 .home header.hero nav{padding-top:12px;padding-bottom:0;gap:0}
 .stage{height:auto;display:flex;flex-direction:column;align-items:center;padding:12px 20px 28px}
 .home .stage h1{position:relative;left:50%;right:auto;top:0;align-self:flex-start;width:max-content;font-size:37vw;transform:translateX(-50%) scale(var(--k,1));transform-origin:50% 0}
 .bot{display:contents}.bot p{order:1;text-align:center;text-wrap:balance;font-size:clamp(17px,5.2vw,26px);margin:6px 0 10px}.bot p br{display:none}
 #dog{order:2;position:relative;left:auto;bottom:auto;height:min(92vw,400px);transform:none!important}
 .home .srch{order:3;position:relative;z-index:3;width:100%;margin-top:-34px}.home .srch input{padding:0 6px 0 16px;font-size:16px}.home .srch button{padding:0 18px;white-space:nowrap;flex:none}
 .cbox{padding:22px 18px}.cbox input{font-size:26px;padding:0 14px}.cbox .r{gap:10px}.cbox .r span:last-child{white-space:nowrap}
 .home h2{font-size:clamp(40px,13vw,72px);line-height:1.06}.bbq h2{font-size:clamp(32px,10vw,56px)}.bm h2{font-size:clamp(30px,9vw,52px)}
 .calc>div:first-child,.cbox{flex-basis:100%}.calc>div:first-child p{font-size:17px}
 .nw em{width:66px;font-size:13px}.nw a{gap:10px}
 .home .bbq{height:auto;min-height:420px;display:flex;align-items:flex-end;padding:200px 20px 20px}.bbq>div{position:relative;left:auto;bottom:auto;max-width:100%}
 .cats{gap:4px 22px;font-size:clamp(26px,8.6vw,50px)}.cat sup{font-size:14px}
}'''
_j = "$('bmTip').textContent=m}})()"
_js = "$('bmTip').textContent=m};var H=d.querySelector('.stage h1'),N=$('net');function fit(){H.style.setProperty('--k',Math.min(1,d.documentElement.clientWidth*.94/H.offsetWidth));N.style.setProperty('--k',Math.min(1,pay.clientWidth/N.offsetWidth))}fit();addEventListener('resize',fit);addEventListener('load',fit);pay.addEventListener('input',fit);if(d.fonts)d.fonts.ready.then(fit)})()"
P = [
 ('theme3.css', _t, _theme),
 ('home2.py', _h, _home),
 ('home2.py', _j, _js),
 ('build.py', '도구 검색 (예: 연봉, 퇴직금, 타이머)', '도구 찾기'),
 # 옛 모양 파일이 폰에 남아 새 화면과 섞이지 않게
 ('build.py', 'assets/style.css"><link', 'assets/style.css?v=1223m"><link'),
 ('build.py', 'assets/design.css">', 'assets/design.css?v=1223m">'),
 ('home2.py', '퇴직금도<br>강아지', '퇴직금도 <br>강아지'),
 # 소화기 계산기: 면적·능력단위 아래에 「= 330원」이라고 잘못 뜨던 것
 ('src/fire-extinguisher.body.html', 'id="area" class="m"', 'id="area" class="n"'),
 ('src/fire-extinguisher.body.html', 'id="unit" class="m"', 'id="unit" class="n"'),
 # 금액칸 아래 한글 금액이 만 원 밑을 버리던 것(187,000 → 「18만 원」)
 ('src/_common.js', "'= '+man(v):''", "'= '+(v>1e4&&v%1e4?man(v-v%1e4).replace('원','')+won(v%1e4):man(v)):''"),
 # 표의 짧은 금액이 「약 / 24.6만 / 원」처럼 세 줄로 갈라지던 것
 ('build.py', "    if _y != _x: open(_f, 'w'", "    _y = _re.sub('<t[dh]>[^<]*(?:<b>[^<]*)?', lambda m: _re.sub('([0-9]만|[0-9]억) 원', chr(92)+'1'+chr(160)+'원', m.group(0)), _y)\n    if _y != _x: open(_f, 'w'"),
]
