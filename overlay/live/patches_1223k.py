# 12-23 ① 오전 9시 전 「오늘」이 어제로 잡히던 것(세계 표준시로 날짜를 뽑음) 6개 도구 ② 나이 2027년 표 ③ 글자수 제목 ④ 배란일 근거 출처
_L = "(d=>new Date(d-d.getTimezoneOffset()*6e4).toISOString().slice(0,10))"
def _age():
    r = ''
    for y in range(2026, 1939, -1):
        r += '<tr><td><b>%d년생</b></td><td>%d세</td><td>%d세</td></tr>' % (y, 2026 - y, 2027 - y)
    return r
_card = ('<div class="card txt" id="table"><h2>2027년 나이표 (출생연도별 만나이)</h2>'
 '<p>2027년에는 <b>생일이 지나기 전까지 2026년 생일 뒤 나이 그대로</b>이고, 생일이 지나면 한 살 늘어납니다. 새해 첫날에 한꺼번에 늘지 않습니다.</p>'
 '<div class="tbl" style="max-height:440px;overflow:auto" tabindex="0" aria-label="출생연도별 만나이 표"><table><tr><th>출생연도</th><th>2027년 생일 전</th><th>생일 지난 뒤</th></tr>' + _age() + '</table></div>'
 '<h3>2027년에 달라지는 출생연도</h3><ul><li><b>술·담배 구매</b>: 2008년생은 2027년 1월 1일부터 살 수 있습니다. 생일과 관계없습니다.</li>'
 '<li><b>초등학교 입학</b>: 2020년생이 2027년 3월에 입학합니다.</li></ul></div>\n')
P = [
 ('src/age.js', "td.value=now.toISOString().slice(0,10)", "td.value=" + _L + "(now)"),
 ('src/annual-leave.js', "new Date().toISOString().slice(0,10)", _L + "(new Date())"),
 ('src/baby-months.js', "d0.toISOString().slice(0,10)", _L + "(d0)"),
 ('src/date-add.js', "const tz=d=>d.toISOString().slice(0,10)", "const tz=" + _L[1:-1]),
 ('src/ovulation.js', "d0.toISOString().slice(0,10)", _L + "(d0)"),
 ('src/pregnancy.js', "d0.toISOString().slice(0,10)", _L + "(d0)"),
 ('src/age.body.html', '<div class="ad">광고 자리</div>\n', '<div class="ad">광고 자리</div>\n' + _card),
 ('content.py', '청소년보호법(술·담배 구매), 병역법, 초·중등교육법(입학 나이) 등 일부 법은', '청소년보호법(술·담배 구매), 병역법 등 일부 법은'),
 ('build.py', "if s in ('pension-timing', 'age') else", "if s in ('pension-timing',) else"),
 ('build.py', '"만나이 계산기","날짜·시간","만나이 계산기"', '"만나이 계산기","날짜·시간","만나이 계산기 (2027년 나이표)"'),
 ('build.py', '"글자수 세기","글자·이미지","글자수 세기"', '"글자수 세기","글자·이미지","글자수 세기 (공백 포함·제외, 바이트)"'),
 ('src/ovulation.body.html', '임신 가능성이 가장 높습니다.</p></div>', '임신 가능성이 가장 높습니다.</p><p class="note">자료: <a href="https://www.msdmanuals.com/ko/home/%EC%97%AC%EC%84%B1-%EA%B1%B4%EA%B0%95-%EB%AC%B8%EC%A0%9C/%EA%B0%80%EC%A1%B1-%EA%B3%84%ED%9A%8D/%EC%83%9D%EC%8B%9D%EB%8A%A5%EB%A0%A5-%EC%9D%B8%EC%A7%80-%EA%B8%B0%EB%B0%98-%ED%94%BC%EC%9E%84%EB%B2%95" target="_blank" rel="noopener">MSD 매뉴얼 일반인용 (배란 시점·정자 생존 기간)</a>, 2026-12-23 확인</p></div>'),
 ('build.py', "'severance/': '2026-12-23',", "'severance/': '2026-12-23', 'age/': '2026-12-23', 'char-count/': '2026-12-23', 'ovulation/': '2026-12-23', 'date-add/': '2026-12-23',"),
]
