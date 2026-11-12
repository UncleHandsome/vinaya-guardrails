# -*- coding: utf-8 -*-
import io
import os
import sys

sys.stdout.reconfigure(encoding="utf-8")
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
F2 = os.path.join(ROOT, u"如法推尋：僧伽憲政、法權審理與修復正義.txt")
NL = chr(13) + chr(10)
L = io.open(F2, encoding="utf-8", newline="").read().replace(NL, u"\n").split(u"\n")
i = next(k for k, l in enumerate(L) if l.startswith(u"8. **子案與新增案之號**："))
assert L[i + 1] == u"" and L[i + 2] == u"", (L[i + 1], L[i + 2])
del L[i + 2]
out = u"\n".join(L).replace(u"\n", NL).encode("utf-8")
assert out.count(b"\n") == out.count(b"\r\n")
io.open(F2, "wb").write(out)
print(u"已除重空行：%s・%d 行" % (os.path.basename(F2), len(L)))
