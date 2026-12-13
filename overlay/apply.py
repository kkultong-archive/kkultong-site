# 사이트 디자인 덧씌우기 — 드라이브 원본 동기화와 무관하게 적용 (빌드 직전 실행)
import shutil
t=open('build.py').read()
if 'def PCARD' in t:
    raise SystemExit(0)  # 원본에 이미 반영됨
o='# 첫 화면'
n='# 첫 화면\nPHOTOHERO = {\'employment-contract-checklist\',\'first-year-dog-care-checklist\',\'freelancer-income-tax-filing-guide\',\'health-insurance-after-quitting\',\'jeonse-contract-checklist\',\'year-end-tax-settlement-guide\'}\ndef PCARD(s, t, d, c, pre):\n    cl = \'\' if s in PHOTOHERO else \' gfx\'\n    th = f\'<img class="{cl.strip()}" src="{pre}{s}/hero.webp" alt="" loading="lazy" width="400" height="225">\' if os.path.exists(f\'src/blogimg/{s}.webp\') else f\'<span class="noimg">{html.escape(c)}</span>\'\n    return f\'<a class="pc" href="{pre}{s}/index.html"><span class="th2">{th}</span><span class="tx"><em>{html.escape(c)}</em><b>{html.escape(t)}</b><span class="ds">{html.escape(d)}</span></span></a>\''
assert o in t,'build.py 패치 위치 없음'
t=t.replace(o,n,1)
o='        + \'<h2 class="hcat">꿀팁 글</h2><div class="card txt"><p>돈·일·집·반려동물처럼 생활에서 자주 막히는 주제를 공식 자료로 확인해 정리한 글입니다. 글마다 계산기가 연결되어 있고 최종 검토일과 근거를 적어 둡니다.</p>\' + \'\'.join(f\'<a class="pcard" href="blog/{x[0]}/index.html"><span class="pi">{CATICON.get(x[3],"🍯")}</span><span><b>{html.escape(x[1])}</b><span class="note">{html.escape(x[2])}</span></span></a>\' for x in list(reversed(TIPS))[:12]) + \'<p><a href="blog/index.html">꿀팁 글 전체 보기 →</a></p></div>\''
n='        + \'<h2 class="hcat">꿀팁 글</h2><div class="card txt"><p>돈·일·집·반려동물처럼 생활에서 자주 막히는 주제를 공식 자료로 확인해 정리한 글입니다. 글마다 계산기가 연결되어 있고 최종 검토일과 근거를 적어 둡니다.</p>\' + \'<div class="pgrid">\' + \'\'.join(PCARD(x[0], x[1], x[2], x[3], \'blog/\') for x in list(reversed(TIPS))[:12]) + \'</div>\' + \'<p><a href="blog/index.html">꿀팁 글 전체 보기 →</a></p></div>\''
assert o in t,'build.py 패치 위치 없음'
t=t.replace(o,n,1)
open('build.py','w').write(t)
t=open('pages.py').read()
o="os.makedirs('blog', exist_ok=True)"
n="os.makedirs('blog', exist_ok=True)\n"
assert o in t,'pages.py 패치 위치 없음'
t=t.replace(o,n,1)
o='    if ps: lst += f\'<h2 class="hcat">{cc}</h2><div class="more" style="grid-template-columns:1fr">\' + \'\'.join(f\'<a href="{s}/index.html"><b>{html.escape(t)}</b><br><span class="note" style="font-weight:400">{html.escape(d)}</span></a>\' for s, t, d, c in ps) + \'</div>\''
n='    if ps: lst += f\'<h2 class="hcat">{cc}</h2><div class="pgrid">\' + \'\'.join(PCARD(s, t, d, cc, \'\') for s, t, d, c in ps) + \'</div>\''
assert o in t,'pages.py 패치 위치 없음'
t=t.replace(o,n,1)
open('pages.py','w').write(t)
shutil.copy('overlay/design.css','design.css')
