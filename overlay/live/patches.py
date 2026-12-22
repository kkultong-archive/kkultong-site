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
