# 홈 화면 아이콘 만들기: 그림(노란 뒷카드 + 흰 바코드 카드)을 코드로 크게 그린 뒤 크기별 PNG로 줄여 저장
# 그림 모양은 index.html의 SVG 파비콘과 같은 좌표(64칸 기준)를 씀
# 실행: python3 scripts/build-icons.py  (저장소 맨 위 폴더에서, Pillow·numpy 필요)
import numpy as np
from PIL import Image, ImageDraw

BG = (13, 14, 17)          # #0d0e11
YELLOW = (255, 201, 60)    # #ffc93c
WHITE = (255, 255, 255)
S = 2048                   # 크게 그린 뒤 줄여서 가장자리를 매끈하게

# 그림 테두리(64칸 기준): 앞카드 x14~46, y12~48 / 뒷카드 x17~49, y15~51 → 가로 35, 세로 39
ART_X0, ART_Y0, ART_W, ART_H = 14, 12, 35, 39

def art(height_px):
    """투명 배경에 그림만 그려서 돌려줌 (세로 height_px)"""
    u = height_px / ART_H
    W, H = round(ART_W * u), round(ART_H * u)
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    def box(x, y, w, h):
        return ((x - ART_X0) * u, (y - ART_Y0) * u, (x - ART_X0 + w) * u, (y - ART_Y0 + h) * u)
    d.rounded_rectangle(box(17, 15, 32, 36), radius=4 * u, fill=YELLOW)
    d.rounded_rectangle(box(14, 12, 32, 36), radius=4 * u, fill=WHITE)
    for x, w in ((19, 2), (23, 4), (29, 2), (33, 3), (38, 2)):
        d.rectangle(box(x, 19, w, 16), fill=BG)
    d.rounded_rectangle(box(19, 39, 14, 3), radius=1.5 * u, fill=BG)
    return im

def place(frac_h=None, max_r=None):
    """어두운 정사각 배경 가운데에 그림을 얹음.
    frac_h: 캔버스 대비 그림 세로 비율 / max_r: 그림이 중심에서 이 반지름(캔버스 대비) 원 밖으로 안 나가게"""
    c = Image.new("RGBA", (S, S), BG + (255,))
    if frac_h:
        a = art(int(S * frac_h))
    else:
        probe = art(1000)
        ys, xs = np.nonzero(np.asarray(probe)[..., 3] > 8)
        far = np.sqrt((xs - probe.width / 2) ** 2 + (ys - probe.height / 2) ** 2).max()
        a = art(int(1000 * (max_r * S) / far))
    c.alpha_composite(a, ((S - a.width) // 2, (S - a.height) // 2))
    return c

def save(img, size, name):
    img.resize((size, size), Image.LANCZOS).convert("RGB").save(name, optimize=True)

any_icon = place(frac_h=0.64)   # 일반 아이콘: 그림 세로 64%
maskable = place(frac_h=0.56)   # 갤럭시 등 모양 자르기용: 그림 세로 56% — 네 모서리까지 안전 영역(가운데 원 지름 80%) 안, 다른 자작 앱과 비슷한 크기
apple = place(frac_h=0.64)      # 아이폰: 모서리는 iOS가 깎음

save(any_icon, 512, "icons/icon-512.png")
save(any_icon, 192, "icons/icon-192.png")
save(place(frac_h=0.66), 32, "icons/favicon-32.png")
save(maskable, 512, "icons/maskable-512.png")
save(apple, 180, "icons/apple-touch-icon.png")
print("done")
