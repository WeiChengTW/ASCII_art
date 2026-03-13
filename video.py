import cv2
import sys
import shutil
import time

chars = " .:-=+*#%@"

cols, rows = shutil.get_terminal_size()
cols = cols
rows = rows - 2

cap = cv2.VideoCapture("video.mp4")
fps = cap.get(cv2.CAP_PROP_FPS)
frame_delay = 1 / fps

print("\033[2J")  # 清空畫面
prev_time = time.time()

while True:
    ret, frame = cap.read()
    if not ret:
        break

    frame = cv2.resize(frame, (cols, rows))
    frame_rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    frame_gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

    output = []
    for y in range(rows):
        line = "".join(
            f"\033[38;2;{r};{g};{b}m{chars[int(gray_val) * len(chars) // 256]}"
            for gray_val, (r,g,b) in zip(frame_gray[y], frame_rgb[y])
        )
        output.append(line)

    sys.stdout.write("\033[H")
    print("\n".join(output))

    elapsed = time.time() - prev_time
    sleep_time = max(0, frame_delay - elapsed)
    time.sleep(sleep_time)
    prev_time = time.time()

cap.release()
print("\033[0m")