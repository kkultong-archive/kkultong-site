# 저장소 overlay/live/ 의 글·계산기 원본을 드라이브 원본 위에 덧씌운다 (12-22: 드라이브 올리기가 10~40분 밀려 배포가 옛 원본으로 빌드된 사고 대책)
# 규칙: overlay/live/ 에는 드라이브 원본에도 똑같이 들어가는 파일만 둔다. 드라이브 원본이 올라간 것(크기)을 확인하면 live 파일은 지운다.
import os, re, shutil
L = 'overlay/live'
if os.path.isdir(L):
    for d, _, fs in os.walk(L):
        for f in fs:
            src = os.path.join(d, f); rel = os.path.relpath(src, L)
            if os.path.dirname(rel): os.makedirs(os.path.dirname(rel), exist_ok=True)
            shutil.copy(src, rel)
    t = open('tips.py', encoding='utf-8').read(); add = ''
    for f in sorted(os.listdir(L)):
        m = re.fullmatch(r'(tips_\w+)\.py', f)
        if m and ('from %s import' % m.group(1)) not in t:
            for n in re.findall(r'^(NEW\d+)\s*=', open(os.path.join(L, f), encoding='utf-8').read(), re.M):
                add += 'from %s import %s\nTIPS += [x for x in %s if x[0] not in {t[0] for t in TIPS}]\n' % (m.group(1), n, n)
    if add:
        k = t.index('TIP_BY_CAT')
        open('tips.py', 'w', encoding='utf-8').write(t[:k] + add + t[k:])
    s = open('tools2.py', encoding='utf-8').read(); a2 = ''
    for f in sorted(os.listdir(L)):
        if re.fullmatch(r'tools_\w+\.py', f) and f not in s:
            a2 += "\nexec(open('overlay/live/%s', encoding='utf-8').read())\n" % f
    if a2: open('tools2.py', 'a', encoding='utf-8').write(a2)
    p = open('pages.py', encoding='utf-8').read()
    o = 'for cc in ORDER_C:\n'
    if o in p:  # 새 분류(소방·건설 등)가 글 목록에서 빠지지 않게
        open('pages.py', 'w', encoding='utf-8').write(p.replace(o, 'for cc in ORDER_C + [c for c in dict.fromkeys(x[3] for x in ALLP) if c not in ORDER_C]:\n'))
    for pf in sorted(os.path.join(L, f) for f in os.listdir(L) if re.fullmatch(r'patches(_\w+)?\.py', f)):  # patches.py 다음 patches_날짜.py
        ns = {}; exec(open(pf, encoding='utf-8').read(), ns)
        for fn, old, new in ns.get('P', []):
            if not os.path.exists(fn): print('patch: no file', fn); continue
            x = open(fn, encoding='utf-8').read()
            if new in x: continue
            if old not in x: print('patch: not found', fn); continue
            open(fn, 'w', encoding='utf-8').write(x.replace(old, new, 1))
print('live ok')
