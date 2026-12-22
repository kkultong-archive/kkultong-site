# 12-23 애드센스 보완: 글마다 누를 수 있는 근거 링크(SRC), 틀린 곳 고침(FIXES), 보강(ADD), 실제로 다시 대조한 날(RV)
# LAW 이름은 국가법령정보센터 주소로 바뀐다. RV 는 실제로 숫자를 다시 대조한 글만 넣는다(고치지 않은 글의 날짜를 새것으로 바꾸지 않는다)
def LAW(n): return ('국가법령정보센터: ' + n, 'https://www.law.go.kr/법령/' + n.replace(' ', ''))
_NH = ('국민건강보험공단: 2026년 달라지는 건강·장기요양제도', 'https://www.nhis.or.kr/renewal_popup/poster/20260204_poster_longdesc_1.html')
_EZ = 'https://www.easylaw.go.kr/CSA/template/hwp/csm/'
SRC = {
 'health-insurance-after-quitting': [('찾기쉬운 생활법령정보: 임의계속가입', _EZ + '1063/2-1-3-5/parsed/content.view.html'), ('피부양자 소득·재산 기준(국민건강보험법 시행규칙 별표 1의2)', 'https://www.law.go.kr/flDownload.do?flSeq=120798031'), LAW('국민건강보험법')],
 'insurance-4-2026': [_NH, LAW('국민연금법'), LAW('고용보험법')],
 'salary-net-table-2026': [_NH, LAW('국민연금법'), LAW('소득세법')],
 'insurance-rates-2027': [LAW('국민연금법'), LAW('국민건강보험법')],
 'diet-calorie-basics': [('질병관리청 국가건강정보포털: 비만과 허리둘레 기준', 'https://health.kdca.go.kr/healthinfo/biz/health/ntcnInfo/healthSourc/thtimtCntnts/thtimtCntntsView.do?thtimt_cntnts_sn=39')],
 'emergency-food-3days': [('미국 정부 재난대비 안내 Ready.gov: 물 비축(영어)', 'https://www.ready.gov/water'), ('도봉구청: 비상대비물자 준비요령', 'https://www.dobong.go.kr/Contents.asp?code=10010087&tab=5'), ('연수구청: 가족비상계획', 'https://www.yeonsu.go.kr/safety/safe/keeper/emergency.asp')],
 'fair-draw-tips': [('MDN 웹 문서: 암호용 난수 함수', 'https://developer.mozilla.org/ko/docs/Web/API/Crypto/getRandomValues'), LAW('개인정보 보호법')],
 'stamp-on-document': [LAW('형법'), LAW('전자서명법')],
 'annual-leave-rules': [LAW('근로기준법')], 'overtime-pay-calc': [LAW('근로기준법')],
 'weekly-holiday-pay-2026': [LAW('근로기준법'), LAW('근로기준법 시행령')],
 'minimum-wage-2027': [LAW('최저임금법')],
 'employment-contract-checklist': [LAW('근로기준법'), LAW('최저임금법')],
 'severance-pay-how-much': [LAW('근로자퇴직급여 보장법'), LAW('근로기준법')],
 'quit-money-checklist': [LAW('근로자퇴직급여 보장법'), LAW('근로기준법'), LAW('고용보험법')],
 'unemployment-benefit-2026': [LAW('고용보험법')], 'parental-leave-pay-2026': [LAW('고용보험법 시행령')],
 'pension-early-or-late': [LAW('국민연금법')], 'basic-pension-2026-eligibility': [LAW('기초연금법')],
 'anniversary-counting': [LAW('민법'), LAW('행정기본법')],
 'brokerage-fee-calculation-2026': [LAW('공인중개사법 시행규칙')],
 'house-buying-extra-costs': [LAW('지방세법'), LAW('공인중개사법 시행규칙')],
 'car-tax-annual-payment-2027': [LAW('지방세법')],
 'card-deduction-guide-2026': [LAW('조세특례제한법')], 'hometown-donation-tax-credit-2026': [LAW('조세특례제한법')],
 'deposit-interest-tax-2026': [LAW('소득세법')], 'income-tax-rate-table-2026': [LAW('소득세법')],
 'pension-irp-tax-credit-2026': [LAW('소득세법')], 'freelancer-33-tax': [LAW('소득세법')],
 'freelancer-income-tax-filing-guide': [LAW('소득세법')], 'year-end-tax-settlement-guide': [LAW('소득세법')],
 'vat-calculation-method-2026': [LAW('부가가치세법')],
 'jeonse-contract-checklist': [LAW('주택임대차보호법')], 'rent-conversion-rate-2026': [LAW('주택임대차보호법')],
 'dog-registration-fine': [LAW('동물보호법')], 'first-year-dog-care-checklist': [LAW('동물보호법')],
}
RV = {k: '2026-12-23' for k in 'health-insurance-after-quitting insurance-4-2026 diet-calorie-basics emergency-food-3days fair-draw-tips gpa-convert-tips loan-repayment-compare stock-averaging-down-math'.split()}
FIXES = {
 'health-insurance-after-quitting': [
  ('소득뿐 아니라 <b>재산(집·자동차)</b>에도 보험료가 부과되어 고지서가 예상보다 커질 수 있습니다.', '소득뿐 아니라 <b>집·토지·전월세 보증금 같은 재산</b>에도 보험료가 붙어 고지서가 예상보다 커질 수 있습니다. 자동차에 매기던 보험료는 2024년에 없어졌고, 재산은 과세표준에서 1억 원을 먼저 뺀 뒤 계산합니다.'),
  ('소득+재산+차량 기준 · 기본값', '소득+재산 기준 · 기본값'),
  ('퇴사 전 직장가입 기간이 일정 기간 이상(통산 1년 이상, 퇴직 직전 계속 1년 이상 등 요건)', '퇴직 전 18개월 가운데 직장가입자였던 기간을 모두 더해 1년 이상(회사를 옮겼어도 합산)'),
  ('퇴직 전 12개월 보수월액 평균 기준(전액 본인 부담)', '최근 12개월 보수월액 평균으로 계산. 회사 몫까지 본인이 내지만 절반을 깎아 주는 경감이 있어 재직 때 내던 수준과 비슷'),
  ('소득 + 재산 + 자동차', '소득 + 재산'),
  ('퇴직 후 최초로 지역가입자 보험료 고지서를 받은 날부터 2개월 안에 신청해야 합니다. 이 기간이 지나면 신청할 수 없고, 보험료를 납부하지 않으면 자격이 상실될 수 있습니다.', '기준은 퇴직한 날이 아닙니다. <b>처음 받은 지역보험료 고지서에 적힌 납부기한에서 2개월이 지나기 전까지</b> 신청해야 합니다. 예를 들어 첫 고지서의 납부기한이 2월 10일이면 4월 10일 전에 끝내는 것이 안전합니다. 신청한 뒤 처음 나온 보험료를 납부기한부터 2개월이 지나도록 내지 않으면 자격을 잃습니다.'),
  ('연간 소득 합계(이자·배당·사업·근로·연금·기타)가 2천만 원 이하 같은 소득 기준을 충족해야 합니다.', '연간 소득 합계(이자·배당·사업·근로·연금·기타)가 <b>2,000만 원 이하</b>여야 합니다.'),
  ('재산세 과세표준 합계가 일정 금액 이하여야 하고, 일정 금액을 넘으면 연 소득이 낮아야 합니다.', '재산세 과세표준 합계가 <b>5억 4,000만 원 이하</b>여야 합니다. 5억 4,000만 원 초과 9억 원 이하면 연 소득이 1,000만 원 이하일 때만 됩니다. 시세가 아니라 재산세 고지서에 적힌 과세표준으로 봅니다.'),
  ('사업자등록이 있으면 원칙적으로 어렵습니다.', '사업소득이 없어야 합니다. 사업자등록이 없고 사업소득이 연 500만 원 이하면 없는 것으로 봅니다(주택임대소득은 이 예외에서 빠집니다).'),
 ],
 'diet-calorie-basics': [('<li>한 달에 체중의 5% 이내로 천천히 줄이면 요요 위험이 낮습니다.</li>', '<li>위 계산처럼 일주일에 0.5kg 안팎으로 천천히 줄이는 계획이 오래 버티기 쉽습니다.</li>')],
 'insurance-4-2026': [('월 60시간(주 15시간) 이상 일하는 근로자는 아르바이트도 4대보험 대상입니다.', '월 60시간(주 15시간) 이상 일하는 근로자는 아르바이트도 4대보험 대상입니다. 산재보험은 일하는 시간과 관계없이 적용됩니다.')],
}
def _t(h, r): return '<div class="tbl"><table><thead><tr>' + ''.join('<th>' + x + '</th>' for x in h) + '</tr></thead><tbody>' + ''.join('<tr>' + ''.join('<td>' + x + '</td>' for x in y) + '</tr>' for y in r) + '</tbody></table></div>'
ADD = {
 'loan-repayment-compare': '<h2>기간을 줄이면 얼마나 달라지나</h2><p>같은 1억 원, 연 4.5%를 기간만 바꿔 계산했습니다.</p>' + _t(['기간', '원리금균등 매달', '원리금균등 총이자', '원금균등 첫 달', '원금균등 총이자'], [['10년', '1,036,384원', '약 2,437만 원', '1,208,333원', '약 2,269만 원'], ['20년', '632,649원', '약 5,184만 원', '791,667원', '약 4,519만 원'], ['30년', '506,685원', '약 8,241만 원', '652,778원', '약 6,769만 원']]) + '<p>30년을 20년으로 줄이면 매달 약 12만 6천 원을 더 내고 총이자는 약 3,057만 원 줄어듭니다. 상환 방식을 바꾸는 것(약 1,472만 원)보다 기간을 줄이는 효과가 더 큽니다.</p><h2>금리 0.5%p는 얼마 차이인가</h2>' + _t(['연 금리(1억·30년 원리금균등)', '매달', '총이자'], [['3.5%', '449,045원', '약 6,166만 원'], ['4.0%', '477,415원', '약 7,187만 원'], ['4.5%', '506,685원', '약 8,241만 원'], ['5.0%', '536,822원', '약 9,326만 원']]) + '<p>0.5%p마다 총이자가 1,000만 원 넘게 벌어집니다. 갈아타기 비용이 이보다 작은지부터 비교하세요.</p>',
 'gpa-convert-tips': '<h2>바로 찾아 쓰는 환산표</h2><p>비례 환산(내 학점 ÷ 원래 만점 × 바꿀 만점)으로 계산해 소수 둘째 자리까지 적은 값입니다.</p>' + _t(['내 학점', '4.5 만점일 때 → 4.3 만점', '4.3 만점일 때 → 4.5 만점'], [['4.3', '4.11', '4.50'], ['4.0', '3.82', '4.19'], ['3.8', '3.63', '3.98'], ['3.5', '3.34', '3.66'], ['3.3', '3.15', '3.45'], ['3.0', '2.87', '3.14']]) + '<h2>전공 평점까지 직접 계산하는 예</h2><p>전공 3과목이 3학점 A+(4.5), 3학점 B+(3.5), 2학점 A0(4.0)이면 (13.5 + 10.5 + 8.0) ÷ 8 = 4.0입니다. 과목 수(3)로 나누지 않고 학점 합(8)으로 나누는 것이 핵심입니다.</p>',
 'fair-draw-tips': '<h2>당첨 확률은 얼마나 되나</h2><p>제비뽑기는 먼저 뽑든 나중에 뽑든 확률이 같습니다. 10명 가운데 1명을 뽑으면 첫 번째 사람도 마지막 사람도 10%입니다. 두 번째 사람이 당첨되려면 앞사람이 꽝(9/10)이고 남은 9장 가운데 당첨(1/9)을 뽑아야 하므로 9/10 × 1/9 = 1/10이 됩니다.</p>' + _t(['인원', '1명 뽑을 때', '3명 뽑을 때'], [['5명', '20%', '60%'], ['10명', '10%', '30%'], ['20명', '5%', '15%'], ['30명', '약 3.3%', '10%']]) + '<h2>그대로 붙여 쓰는 추첨 공지</h2><p>「○월 ○일 오후 8시, 참가자 20명 가운데 3명을 제비뽑기로 정합니다. 첫 결과로 확정하고 다시 뽑지 않습니다. 추첨 화면은 녹화해 올립니다. 당첨자는 이름 가운데 글자를 가려 발표합니다.」</p><p>시각, 인원, 뽑는 수, 재추첨 여부, 발표 방법 다섯 가지가 들어 있으면 나중에 따질 일이 거의 없습니다.</p>',
}
def POSTX(s, h):
    for a, b in FIXES.get(s, []):
        assert h.count(a) == 1, (s, a[:40], h.count(a)); h = h.replace(a, b)
    return h + ADD.get(s, '')
def SRCB(s):
    v = SRC.get(s)
    if not v: return ''
    return '<h2>근거 원문 보기</h2><ul>' + ''.join('<li><a href="' + u + '" target="_blank" rel="noopener">' + n + '</a></li>' for n, u in v) + '</ul>'
