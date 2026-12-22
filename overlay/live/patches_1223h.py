# 12-23 서치콘솔 「리디렉션이 포함된 페이지 35」 원인: 내부 링크가 전부 …/index.html(→ …/ 로 튕김). 빌드 끝에 바로 가는 주소로 바꾼다
_new = """import glob as _gl
_pat = _re.compile('href="((?:https://kkultongarchive[.]com)?[a-z0-9/.-]*)index[.]html((?:[?#][^"]*)?)"')
_n = 0
for _f in _gl.glob('**/*.html', recursive=True):
    if _f.startswith(('src/', 'overlay/')): continue
    _x = open(_f, encoding='utf-8').read(); _y, _c0 = _pat.subn(lambda m: 'href="' + (m.group(1) or './') + m.group(2) + '"', _x); _n += _c0
    _y = _y.replace("U+'contact/index.html", "U+'contact/").replace("U+t[0]+'/index.html", "U+t[0]+'/")
    if _y != _x: open(_f, 'w', encoding='utf-8').write(_y)
print('link ok', _n)
print('build ok', len(T))"""
P = [
 ('build.py', "print('build ok', len(T))", _new),
 # 확인하러 연 방문(?v=숫자)은 방문 통계에서 뺀다
 ('build.py', "r='';navigator.sendBeacon(", "r='';if(!q.get('v'))navigator.sendBeacon("),
]
