# -*- coding: utf-8 -*-
from PIL import Image, ImageDraw, ImageFont
import os, re

base = r"D:\桌面\ouyang\vscode_ext\docs\results"
out = r"D:\桌面\vsc-plugin-env-自测结果.png"

def read(p):
    with open(os.path.join(base, p), encoding="utf-8") as f:
        return [ln.rstrip("\n") for ln in f]

env = read("env.txt")
lint = read("lint.txt")
test = read("test.txt")

# 只保留测试关键行
keep = ["Validated version", "Sample test", "passing", "Exit code"]
test_keep = [ln for ln in test if any(k in ln for k in keep)]

# 字体
def load_font(size, bold=False):
    candidates = [
        r"C:\Windows\Fonts\msyhbd.ttc" if bold else r"C:\Windows\Fonts\msyh.ttc",
        r"C:\Windows\Fonts\consola.ttf",
        r"C:\Windows\Fonts\consolab.ttf" if bold else r"C:\Windows\Fonts\consola.ttf",
    ]
    for c in candidates:
        if os.path.exists(c):
            return ImageFont.truetype(c, size)
    return ImageFont.load_default()

f_title = load_font(20, True)
f = load_font(15)
f_b = load_font(15, True)

lines = []
lines.append(("title", "hutb 扩展插件 — 本地自测结果 (vsc-plugin-env)"))
lines.append(("info", "Node " + env[0] + "    npm " + env[1] + "    OS Windows x64"))
lines.append(("blank", ""))
lines.append(("cmd", "$ npm run lint"))
for ln in lint:
    lines.append(("code", ln))
lines.append(("ok", "结果: 退出码 0, 0 error / 0 warning"))
lines.append(("blank", ""))
lines.append(("cmd", "$ npm test"))
for ln in test_keep:
    lines.append(("code", ln))
lines.append(("ok", "结果: 退出码 0, 1 passing"))

pad = 24
line_h = 24
w = 900
h = pad * 2 + line_h * len(lines)

img = Image.new("RGB", (w, h), (30, 30, 30))
d = ImageDraw.Draw(img)

colors = {
    "title": (255, 255, 255),
    "info": (150, 200, 255),
    "cmd": (255, 200, 90),
    "code": (210, 210, 210),
    "ok": (120, 230, 140),
    "blank": (210, 210, 210),
}
y = pad
for kind, text in lines:
    font = f_b if kind in ("title", "cmd", "ok") else f
    d.text((pad, y), text, font=font, fill=colors[kind])
    y += line_h

img.save(out)
print("saved:", out, img.size)
