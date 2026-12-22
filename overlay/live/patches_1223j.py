# 12-23 흰 단추 글자가 안 보이던 것: 화면 효과가 style 표기를 바꾸면 [style*=] 규칙이 풀린다 → 글자색·테두리를 단추에 직접 적는다
P = [('build.py', "    if _y != _x: open(_f, 'w'", "    _y = _re.sub('(<(?:button|a)[^>]*class=\"btn[^>]*)background:#fff(?!;color)', lambda m: m.group(1) + 'background:#fff;color:#1a0d08;border:2px solid #1a0d08', _y)\n    if _y != _x: open(_f, 'w'")]
