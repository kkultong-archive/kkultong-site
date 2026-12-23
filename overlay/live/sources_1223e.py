# 12-23 대조 3회차(남은 8편): 기간 말일, 강아지 배변 훈련, 실업급여 2027, 고양이 물양 기준과 출처
def _f(s, *p): FIXES.setdefault(s, []).extend(p)
_f('anniversary-counting', ('마지막 날이 토요일이나 공휴일이면 그다음 날까지로 봅니다.', '마지막 날이 토요일이나 공휴일이면 그다음 날까지로 봅니다. 토요일에 끝나는 기간은 일요일도 공휴일이라 월요일까지입니다. 계약서에 다른 규칙을 적었다면 그 규칙이 먼저입니다.'))
SRC['anniversary-counting'] = SRC['anniversary-counting'] + [('대법원 2006마851 결정: 말일이 토요일이면 월요일에 끝남', 'https://www.law.go.kr/LSW//precInfoP.do?precSeq=64787')]
_f('first-year-dog-care-checklist', ('배변 훈련은 자주 밖으로 데려가고 성공할 때마다 칭찬하는 방식이 효과적입니다.', '배변 훈련은 자고 일어난 뒤, 먹고 난 뒤, 놀고 난 뒤에 배변패드로 데려가고 성공할 때마다 바로 칭찬하면 됩니다. 예방접종이 끝나기 전에는 바깥 대신 집 안 패드로 시작하세요.'))
_f('quit-money-checklist', ('2026년 퇴사자는 하루 66,048원~68,100원을 가입기간과 나이에 따라 120~270일 받습니다.', '2026년 퇴사자는 하루 8시간 일했다면 하루 66,048원~68,100원을 가입기간과 나이에 따라 120~270일 받습니다. 2027년 1월 1일 이후에 퇴사하면 하한액이 하루 68,480원으로 오릅니다.'))
_f('dog-cat-water-intake-guide', ('고양이는 이보다 훨씬 적은 양이라도 평소보다 눈에 띄게 늘면 상담하는 것이 안전합니다.', '고양이는 기준이 훨씬 낮습니다. 하루 1kg당 45ml를 넘으면 많이 마시는 것으로 보는 수의학 자료도 있습니다. 4kg 고양이가 물그릇에서 하루 200ml 넘게 마시는 날이 이어지거나, 그보다 적어도 평소보다 눈에 띄게 늘었다면 상담하세요.'))
SRC['dog-cat-water-intake-guide'] = [('코넬대 수의대 반려견 건강센터: 개가 하루에 마시는 물(영어)', 'https://riney.vet.cornell.edu/member-benefits-health-tips/polyuria-polydipsia-april-2024'), ('dvm360: 개와 고양이가 물을 많이 마실 때의 기준(영어)', 'https://www.dvm360.com/view/ins-and-outs-polyuria-and-polydipsia-veterinary-practice/1000')]
SRC['dog-food-amount-guide'] = [('미국동물병원협회(AAHA) 2021 영양 지침: 필요 칼로리 계산식과 계수(영어 PDF)', 'https://www.AAHA.org/globalassets/02-guidelines/2021-nutrition-and-weight-management/resourcepdfs/nutritiongl_box1.pdf')]
SRC['apartment-pyeong'] = [('뉴시스: 전용·공용·공급·계약면적 정리', 'https://www.newsis.com/view/NISX20201218_0001275460'), ('토스피드: 공급면적과 전용면적의 차이', 'https://toss.im/tossfeed/article/housing_0424')]
for _k in ('anniversary-counting', 'apartment-pyeong', 'dog-cat-water-intake-guide', 'dog-food-amount-guide', 'first-year-dog-care-checklist', 'quit-money-checklist', 'stamp-on-document'): RV[_k] = '2026-12-23'
