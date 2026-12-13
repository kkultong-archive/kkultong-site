# 운세·심리테스트 도구 설치 (빌드 직전)
import shutil, os
for f in os.listdir('overlay/src'):
    shutil.copy('overlay/src/' + f, 'src/' + f)
s = open('tools2.py').read()
if 'tools3.py' not in s:
    open('tools2.py', 'a').write("\nexec(open('overlay/tools3.py').read())\n")
