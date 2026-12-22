_K = ('KB의 생각: 2.2% 적용 대상과 그대로 3.3%인 직업(2026.12.15)', 'https://kbthink.com/tax/guide/freelancer-withholding-tax-cut.html')
_H = ('경북도민일보: 원천징수세율 2% 인하 국회 통과', 'https://www.hidomin.com/news/articleView.html?idxno=732201')
_C = ('충청일보: 국회를 통과한 2027년 세법(적용 시기)', 'https://www.ccdailynews.com/news/articleView.html?idxno=2457770')
_N = ('네이트뉴스: 월세 공제 한도 1,400만 원, 2027년 1월 1일 이후 지급분부터', 'https://news.nate.com/view/20261201n04783')
SRC['freelancer-33-tax'] = [_H, _K] + SRC['freelancer-33-tax']
SRC['year-end-tax-settlement-guide'] = [_C, _N] + SRC['year-end-tax-settlement-guide']
RV['freelancer-33-tax'] = '2026-12-23'
FIXES['year-end-tax-settlement-guide'].append(('늘어난 한도가 언제 낸 월세부터 적용되는지는 국세청 안내로 확인하세요.', '2027년 1월 1일 이후에 내는 월세부터라서, 2027년 초에 하는 연말정산(2026년 월세)에는 1,000만 원 한도가 적용됩니다.'))
