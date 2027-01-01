import os, sys, sysconfig
print("YaDG 数据生成器（Yet another Data Generator）patch.py Copyright (c) 2027 jensonljs.")
if sys.version_info < (3, 15):
    print("Python 版本为 3.15 以下，无需修改 xeger.py。")
    exit()
p = os.path.join(sysconfig.get_paths()["purelib"], "xeger", "xeger.py")
print("正在检查", p + "……")
try:
    s = open(p, encoding="utf-8").read()
    if not "re._parser" in s:
        s = s.replace("sre_parse = re.sre_parse", "sre_parse = re._parser")
        open(p, "w", encoding="utf-8", newline="\n").write(s)
        print("修改成功。")
except:
    print("修改失败，请检查 Python 环境或手动修改。")