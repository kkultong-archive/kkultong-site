# 12-23 검색 노출: 오늘 고친 글의 수정일을 사이트맵에 반영, 프리랜서 글로 가는 링크 4곳 추가
_k = '<a href="../freelancer-33-tax/index.html">%s</a>'
P = [
 ('build.py', "if DOMAIN:\n    urls = ['']", "for _s, _v in {**{k: '2026-12-23' for k in FIXES}, **RV, **PUB}.items(): LASTMOD['blog/' + _s + '/'] = max(_v, RV.get(_s, ''), '2026-12-23' if _s in FIXES else '', REVIEW)\nLASTMOD.update({'': '2026-12-23', 'blog/': '2026-12-23', 'freelancer/': '2026-12-23', 'severance/': '2026-12-23', **{'blog/' + k + '/': '2026-12-23' for k in ('first-year-dog-care-checklist', 'dog-food-amount-guide', 'dog-cat-water-intake-guide', 'fire-extinguisher-install-standard-2026')}})\nif DOMAIN:\n    urls = ['']"),
 ('tips_1208.py', '3.3% 세금은 프리랜서 3.3% 세금 글에서 자세히 다뤘습니다.</p>', '2027년 1월 1일부터 받는 돈은 2.2%만 뗍니다. ' + _k % '3.3%가 2.2%로 바뀌는 시점과 실수령액' + '에 자세히 정리했습니다.</p>'),
 ('tips_1212.py', '<p>3.3% 계산기로 세전·세후를 확인하고,', '<p>' + _k % '프리랜서 3.3%가 1월부터 2.2%로 바뀌는 내용' + '을 먼저 보고, 3.3% 계산기로 세전·세후를 확인하세요.</p>\n<p>'),
 ('tips_money.py', '3.3%를 떼는 프리랜서는 회사가 4대보험을 내지 않고,', _k % '3.3%를 떼는 프리랜서' + '는 회사가 4대보험을 내지 않고,'),
 ('tips_1212.py', '"3.3%로 하자"는 제안이', '"' + _k % '3.3%' + '로 하자"는 제안이'),
]
