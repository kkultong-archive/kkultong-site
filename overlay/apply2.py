# 운세·심리테스트 도구 설치 (빌드 직전)
import shutil, os
for f in os.listdir('overlay/src'):
    shutil.copy('overlay/src/' + f, 'src/' + f)
s = open('tools2.py').read()
if 'tools3.py' not in s:
    open('tools2.py', 'a').write("\nexec(open('overlay/tools3.py').read())\n")

# 첫 화면 즐겨찾기 안내(CTA)
b = open('build.py').read()
o = '위 검색창에 찾는 도구를 쳐 보세요.</p><div class="stats">'
if o in b and 'bmBtn' not in b:
    cta = ('위 검색창에 찾는 도구를 쳐 보세요.</p>'
      '<div class="cta"><a class="btn" href="#c0" style="text-decoration:none">도구 둘러보기</a> '
      '<button class="btn" type="button" id="bmBtn" style="background:#fff">⭐ 즐겨찾기 해두기</button></div>'
      '<p class="note" id="bmTip" style="display:none;margin:0 0 16px"></p>'
      '<p class="note" style="margin:0 0 16px">자주 쓰는 계산기를 매번 검색하지 마세요. 즐겨찾기에 넣어 두면 필요할 때 바로 열립니다.</p>'
      '<script>(function(){var b=document.getElementById("bmBtn");if(!b)return;b.onclick=function(){var u=navigator.userAgent,t=document.getElementById("bmTip"),m;'
      'if(/iPhone|iPad|iPod/i.test(u))m="아래쪽 공유 버튼(네모에 화살표)을 누르고 「홈 화면에 추가」를 선택하세요.";'
      'else if(/Android/i.test(u))m="브라우저 오른쪽 위 메뉴(⋮)에서 「홈 화면에 추가」 또는 별표(즐겨찾기)를 누르세요.";'
      'else m=(/Mac/i.test(navigator.platform)?"⌘ + D":"Ctrl + D")+" 를 누르면 이 사이트가 즐겨찾기에 추가됩니다.";'
      't.style.display="block";t.textContent=m}})()</script>'
      '<div class="stats">')
    b = b.replace(o, cta, 1)
    open('build.py', 'w').write(b)
