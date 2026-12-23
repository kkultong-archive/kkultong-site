# 12-23 대조 2회차(8편): 연차수당↔퇴직금, 실업급여 2027 상한, 근저당 설정비 부담, 중도 입사 보험료, 기초연금 2027
def _f(s, *p): FIXES.setdefault(s, []).extend(p)
_f('annual-leave-rules',
 ('퇴사할 때 남은 연차도 같은 방식으로 정산하고, 이 금액은 퇴직금 계산에도 들어갑니다.</p>', '퇴사할 때 남은 연차도 같은 방식으로 정산합니다.</p>\n<p>다만 <b>퇴사하면서 받는 연차수당은 퇴직금 계산에 들어가지 않습니다.</b> 고용노동부 지침은 퇴직 전에 이미 받을 권리가 확정된 연차수당만 그 금액의 3/12을 평균임금에 넣도록 합니다. 회사가 낸 퇴직금 계산서에 작년 연차수당이 빠져 있지 않은지 보세요.</p>'),
 ('쓰지 못한 연차는 수당으로 정산되고, 이 금액은 퇴직금 계산에도 포함될 수 있습니다.', '쓰지 못한 연차는 수당으로 정산됩니다. 퇴사 때문에 받게 된 이 수당은 퇴직금 계산에 넣지 않습니다.'))
SRC['annual-leave-rules'] = SRC['annual-leave-rules'] + [('한국노동연구원 노동리뷰 2024년 4월호: 연차수당과 평균임금(고용노동부 지침 인용)', 'https://repository.kli.re.kr/bitstream/2021.oak/11278/2/%eb%85%b8%eb%8f%99%eb%a6%ac%eb%b7%b0_no.229_2024.4_8.pdf')]
_f('unemployment-benefit-2026',
 ("이대로면 지금 상한액(68,100원)보다 높아지기 때문에, 정부는 상한액을 하한액의 103%(하루 약 70,534원)로 연동하는 개편을 추진하고 있습니다.", "그런데 지금 상한액은 68,100원이라 하한액이 더 높아집니다. 법은 계산한 금액이 하한액보다 낮으면 하한액을 주게 하므로, 상한액이 그대로라면 <b>하루 8시간 일한 사람은 월급과 관계없이 68,480원</b>을 받습니다. 정부는 상한액을 하한액의 약 103%(하루 7만 500원대)로 올리는 시행령 개정안을 입법예고했고, 2026년 12월 23일까지 확정 소식은 확인하지 못했습니다."))
SRC['unemployment-benefit-2026'] = SRC['unemployment-benefit-2026'] + [('정책브리핑: 2026년 구직급여 상한액 68,100원', 'https://www.korea.kr/news/policyNewsView.do?newsId=148956574')]
_f('house-buying-extra-costs',
 ('대출을 받으면 인지세와 근저당 설정 관련 비용도 확인하세요.', '은행 대출을 받으면 근저당 설정 등기비는 은행이 내고, 인지세는 은행과 반반씩, 국민주택채권 비용은 빌리는 사람이 냅니다.'),
 ('<li>대출을 받으면 근저당 설정비와 보증료</li><li>관리비 예치금, 장기수선충당금 선납</li>', '<li>대출을 받으면 인지세 절반, 국민주택채권 비용, 보증료(보증이 붙는 대출)</li><li>관리비 예치금(선수관리비)</li>'))
SRC['house-buying-extra-costs'] = SRC['house-buying-extra-costs'] + [('공정거래위원회 보도자료: 은행 대출 근저당 설정비·인지세 부담 기준', 'https://m.korea.kr/briefing/pressReleaseView.do?newsId=155739058')]
_f('insurance-4-2026',
 ('월 중간에 입사하면 입사일부터 일할 계산이 아니라 그 달 전체가 적용되는 보험이 있어, 첫 월급 명세서가 예상과 다를 수 있습니다.', '국민연금과 건강보험은 날짜로 나눠 떼지 않습니다. <b>1일에 입사하면 그달부터, 2일 이후에 입사하면 다음 달부터</b> 냅니다. 국민연금은 본인이 원하면 입사한 달부터 낼 수도 있습니다. 반대로 다니던 회사를 그만두는 달은 월 중간에 나가도 한 달 치를 냅니다. 그래서 7월 10일에 입사했다면 7월 월급에서는 두 보험료가 빠지지 않고 8월 월급부터 빠집니다.'))
SRC['insurance-4-2026'] = SRC['insurance-4-2026'] + [('국민연금공단: 입사 후 보험료는 언제부터 내나', 'https://www.npsonair.kr/advantages/3638')]
_f('basic-pension-2026-eligibility',
 ('작년에 떨어졌어도 기준액이 매년 오르니 다시 신청해 볼 만합니다.</li></ul>', '작년에 떨어졌어도 기준액이 매년 바뀌니 다시 신청해 볼 만합니다.</li></ul>\n<h2>2027년에는 얼마로 바뀌나요?</h2>\n<p>2027년 선정기준액은 12월 23일 현재 아직 발표되지 않았습니다. 2026년 기준액은 2026년 1월 1일에 발표됐습니다. 소득이 낮은 어르신에게 더 주고 부부 감액을 줄이는 정부안도 있지만 확정된 내용이 아니라서 위 표에는 넣지 않았습니다. 발표되면 이 글과 계산기를 새 금액으로 고칩니다.</p>'))
SRC['basic-pension-2026-eligibility'] = SRC['basic-pension-2026-eligibility'] + [('이데일리(2026-01-01): 2026년 선정기준액 단독 247만 원', 'https://news.nate.com/view/20260101n09627')]
for _k in ('annual-leave-rules', 'unemployment-benefit-2026', 'house-buying-extra-costs', 'insurance-4-2026', 'basic-pension-2026-eligibility', 'employment-contract-checklist', 'parental-leave-pay-2026', 'income-tax-rate-table-2026', 'vat-calculation-method-2026', 'salary-net-table-2026', 'brokerage-fee-calculation-2026', 'overtime-pay-calc', 'pension-early-or-late', 'minimum-wage-2027', 'rent-conversion-rate-2026', 'freelancer-income-tax-filing-guide'): RV[_k] = '2026-12-23'
