# 12-22 쿠파스 고지 문구: 링크가 있는 페이지 첫 부분에 정확한 문구(총괄 16:38, 사장님 「주의점 반드시 지키고」)
# (파일, 찾을 글, 바꿀 글) — 바꿀 글이 이미 있으면 건너뜀
P = [('src/heating-bill.body.html', '기본값은 서울 주택용 단가입니다.</p>', '기본값은 서울 주택용 단가입니다.</p>\n<p class="disc" style="background:#fff7e0;border:1px solid #f0c040;border-radius:8px;padding:10px 12px;font-weight:700;margin:0 0 14px">이 포스팅은 쿠팡 파트너스 활동의 일환으로, 이에 따른 일정액의 수수료를 제공받습니다.</p>'), ('content3.py', '<p class="disc"><b>쿠팡 파트너스 활동의 일환으로 수수료를 받을 수 있습니다.</b></p>', '<p class="disc"><b>이 포스팅은 쿠팡 파트너스 활동의 일환으로, 이에 따른 일정액의 수수료를 제공받습니다.</b></p>'), ('src/emergency-food.body.html', '장보기 목록까지 한 번에.</p>', '장보기 목록까지 한 번에.</p>\n<p class="disc" style="background:#fff7e0;border:1px solid #f0c040;border-radius:8px;padding:10px 12px;font-weight:700;margin:0 0 14px">이 포스팅은 쿠팡 파트너스 활동의 일환으로, 이에 따른 일정액의 수수료를 제공받습니다.</p>')]

# 12-22 23시 글마다 실제 날짜 표시(애드센스 「가치가 별로 없는 콘텐츠」 — 모든 글이 「최종 검토 2026-12-12」로만 찍혀 12-20 이후 글까지 날짜가 틀렸음)
# 근거: 꿀통아카이브\정보글_발행기록.md. 새 글은 여기 한 줄 추가. 날짜를 모르는 글은 넣지 않는다(지어내지 않음)
PUB = {}
for _d, _s in {
 '2026-11-26': 'salary-net-table-2026 severance-pay-how-much unemployment-benefit-2026 weekly-holiday-pay-2026 basic-pension-2026-eligibility pension-early-or-late stock-averaging-down-math',
 '2026-11-28': 'insurance-4-2026 annual-leave-rules parental-leave-pay-2026 freelancer-33-tax minimum-wage-2027 overtime-pay-calc',
 '2026-12-04': 'car-tax-annual-payment-2027 dog-food-amount-guide insurance-rates-2027',
 '2026-12-08': 'income-tax-rate-table-2026 dog-cat-water-intake-guide',
 '2026-12-10': 'deposit-interest-tax-2026 vat-calculation-method-2026',
 '2026-12-11': 'rent-conversion-rate-2026 brokerage-fee-calculation-2026',
 '2026-12-20': 'pension-irp-tax-credit-2026',
 '2026-12-21': 'card-deduction-guide-2026',
 '2026-12-22': 'hometown-donation-tax-credit-2026 fire-extinguisher-install-standard-2026',
 '2026-12-23': 'multi-use-business-fire-certificate apartment-defect-warranty-period',
 '2026-12-24': 'academy-fire-certificate-capacity engineering-labor-rate-2027',
 '2026-12-25': 'marriage-registration-2026-or-2027 belongings-of-deceased-before-discarding',
}.items():
    for _x in _s.split(): PUB[_x] = _d
P += [
 ('pages.py', 'for s, t, d, c, lead, body, cta in TIPS:\n', 'PUB = ' + repr(PUB) + '\nfor s, t, d, c, lead, body, cta in TIPS:\n    _p = PUB.get(s, ""); _r = max(_p, REVIEW)\n'),
 ('pages.py', '<h1>{html.escape(t)}</h1><p class="meta">최종 검토 {REVIEW}</p><p class="lead">{lead}</p>', '<h1>{html.escape(t)}</h1><p class="meta">{("발행 " + _p + " · ") if _p else ""}최종 검토 {_r}</p><p class="lead">{lead}</p>'),
 ('pages.py', '"headline": t, "description": d, "dateModified": REVIEW, "author"', '"headline": t, "description": d, **({"datePublished": _p} if _p else {}), "dateModified": _r, "author"'),
 ('build.py', "LASTMOD = {'heating-bill/': '2026-12-20'}", "LASTMOD = {'heating-bill/': '2026-12-22', 'emergency-food/': '2026-12-22', 'fire-extinguisher/': '2026-12-22', **{'blog/' + k + '/': max(v, REVIEW) for k, v in " + repr(PUB) + ".items()}}"),
]

# 12-22 23:30 사장님 승인 — 새 디자인: 첫 화면(home2.py), 안쪽 페이지 공통 모양(theme3.css)
P += [
 ('build.py', "_sh.copy('src/../design.css','assets/design.css')", "_sh.copy('src/../design.css','assets/design.css'); open('assets/design.css', 'a', encoding='utf-8').write(open('theme3.css', encoding='utf-8').read())"),
 ('build.py', "exec(open('pages.py').read())", "exec(open('home2.py', encoding='utf-8').read()); exec(open('pages.py').read())"),
 ('build.py', '<link rel="stylesheet" href="{up}assets/design.css">', '<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Black+Han+Sans&display=swap"><link rel="stylesheet" href="{up}assets/design.css">'),
]

# 12-23 쿠팡 링크(사장님 21:53 직접 지시로 만든 것, 활동 채널 추가완료 12-22 23:26 확인). 고지 문구는 링크보다 먼저, 글 맨 위. 상품 이름은 파트너스 화면 그대로. 3번(360ml K급)은 주방용 기준에 맞는지 확인 못 해 넣지 않음
_L = 'https://link.coupang.com/a/'
COUP = {
 'fire-extinguisher-install-standard-2026': ('소화기 고를 때 볼 것: 능력단위 표시, 제조일(분말소화기는 10년), KC·KFI 인증 표시', [('대동소방 ABC 분말형 소화기 가정용 3.3kg', 'jGwAiCb1CS'), ('아이로드 KFI 자동차 겸용 ABC 분말 소화기 1.5kg', 'jGS8ng3eCG')]),
 'dog-food-amount-guide': ('눈대중으로 푸면 양이 매번 달라집니다. 그램으로 재는 도구가 있으면 편합니다.', [('도그스쿱 사료 무게 측정 스푼', 'jGTO4AsCPs'), ('모이쯔 스마트 자동급식기 4L', 'jGUtbuIL8u')]),
 'dog-cat-water-intake-guide': ('물그릇은 자주 씻을 수 있고 미끄러지지 않는 것이 좋습니다.', [('올스텐 미끄럼방지 밥그릇·물그릇', 'jGV1H00kJE'), ('페키움 정수기·급식기 묶음(두 가지가 같이 들어 있습니다)', 'jGU6YdtuW4')]),
 'first-year-dog-care-checklist': ('첫 달에 가장 많이 쓰는 것부터 준비하세요. 하네스는 가슴둘레를 재고 고르세요.', [('탐사 실속형 배변패드 50개입', 'jGWoznqwmq'), ('해피펫밀리 데이지 하네스 리드줄 세트', 'jGW6iKHL0C')]),
 'diet-calorie-basics': ('칼로리 계산은 음식 무게를 재는 데서 시작합니다.', [('카스 주방용 저울 K23', 'jGXKozYACq')]),
}
_D = '<p class="disc" style="background:#fff1c2;border:2px solid #1a0d08;border-radius:8px;padding:12px 14px;font-weight:700;margin:0 0 14px">이 포스팅은 쿠팡 파트너스 활동의 일환으로, 이에 따른 일정액의 수수료를 제공받습니다.</p>'
def _box(n, items):
    return '<div class="card"><h2>같이 보면 좋은 상품</h2><p>' + n + '</p><div class="rel" style="grid-template-columns:1fr">' + ''.join('<a href="' + _L + c + '" target="_blank" rel="sponsored nofollow noopener">' + a + ' — 쿠팡에서 보기</a>' for a, c in items) + '</div><p class="note">2026-12-23 작성일 기준 상품입니다. 가격과 재고는 쿠팡에서 확인하세요. 직접 써 본 후기가 아닙니다.</p></div>'
_C = {k: _box(*v) for k, v in COUP.items()}
P += [
 ('pages.py', '최종 검토 {_r}</p><p class="lead">', '최종 검토 {_r}</p>{CDISC if s in COUPB else ""}<p class="lead">'),
 ('pages.py', """<div class="card"><h2>바로 계산해 보기</h2>' + btns + '</div>' + more)""", """<div class="card"><h2>바로 계산해 보기</h2>' + btns + '</div>' + COUPB.get(s, '') + more)"""),
 ('pages.py', 'NAME = {t[0]: t[1] for t in T}', 'CDISC = ' + repr(_D) + '\nCOUPB = ' + repr(_C) + '\nNAME = {t[0]: t[1] for t in T}'),
]

# 12-23 애드센스 보완: 근거 링크·고침·보강(sources.py)
P += [
 ('pages.py', "{PHOTOS(s, body)}{MORE.get(s, '')}</div>'", "{PHOTOS(s, POSTX(s, body + MORE.get(s, '')))}{SRCB(s)}</div>'"),
 ('pages.py', '_r = max(_p, REVIEW)\n', '_r = max(_p, REVIEW, RV.get(s, ""))\n'),
 ('pages.py', 'NAME = {t[0]: t[1] for t in T}\n', "NAME = {t[0]: t[1] for t in T}\nexec(open('sources.py', encoding='utf-8').read())\n"),
 ('pages.py', '집에 머무를 수 있는 상황이라면 2주치를 비축해 두라는 권고도 많습니다.</p>', '집에 머무를 수 있는 상황이라면 2주치를 비축해 두라는 권고도 많습니다.</p>\n<h2>우리나라 안내는 두 가지로 나뉩니다</h2>\n<p>대피할 때 들고 나가는 가방은 <b>약 3일분</b>, 전쟁 같은 비상사태에 대비해 집에 두는 물자는 <b>30일분</b>을 권합니다. 구청이 안내하는 집 비축 목록에는 쌀·라면·통조림과 함께 버너와 부탄가스 15개 이상, 담요, 건전지 라디오, 손전등이 들어 있습니다. 처음부터 30일분을 채우기 어려우면 3일분 가방부터 만들고, 장볼 때마다 조금씩 늘리면 됩니다.</p>'),
 ('pages.py', '비상용품 안내를 함께 참고하세요.</p>\n</div>', "비상용품 안내를 함께 참고하세요.</p>''' + SRCB('emergency-food-3days') + '''\n</div>"),
]
