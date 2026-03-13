import cv2
import shutil
import sys

chars = " .:-=+*#%@"

# 圖片路徑
image_path = "image.jpg"  # 替換成你的圖片檔名

# 讀取圖片
img = cv2.imread(image_path)
if img is None:
    print("找不到圖片或路徑錯誤")
    sys.exit()

# 取得終端寬度
term_cols, term_rows = shutil.get_terminal_size()
term_cols = term_cols
term_rows = term_rows - 2  # 留行避免閃動

# 原圖尺寸
h, w, _ = img.shape

# 計算縮放比例，使寬度符合終端，保持長寬比
scale = term_cols / w
new_w = term_cols
new_h = max(1, int(h * scale * 0.5))  # 乘 0.5 修正字元高度比

if new_h > term_rows:
    # 如果高度超過終端，按高度縮放
    scale = term_rows / new_h
    new_h = term_rows
    new_w = max(1, int(new_w * scale))

# 縮放圖片
img = cv2.resize(img, (new_w, new_h))
img_rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
img_gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

# 生成彩色 ASCII
for y in range(new_h):
    line = ""
    for x in range(new_w):
        gray_val = img_gray[y, x]
        char = chars[int(gray_val) * len(chars) // 256]
        r, g, b = img_rgb[y, x]
        line += f"\033[38;2;{r};{g};{b}m{char}"
    print(line)

print("\033[0m")  # 重置顏色