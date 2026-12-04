"""Crop a phone screen recording to the video area, blur every face but the largest, encode H.264 + AAC for the web.
  python3 webclip.py IN OUT x0 y0 x1 y1 [maxwidth] [start] [duration]"""
import cv2, os, subprocess, sys
RIGHT = float(os.environ.get('BLUR_RIGHT', '0'))  # blur everything right of this fraction of the width
FACES = os.environ.get('FACES', '1') == '1'
FOLLOW = os.environ.get('FOLLOW', '0') == '1'  # blur everything right of the coach's face, tracked per frame
edge = None
src, out, x0, y0, x1, y1 = sys.argv[1], sys.argv[2], *map(int, sys.argv[3:7])
maxw = int(sys.argv[7]) if len(sys.argv) > 7 else 720
ss = sys.argv[8] if len(sys.argv) > 8 else '0'; dur = sys.argv[9] if len(sys.argv) > 9 else None
edge = None
cap = cv2.VideoCapture(src); fps = cap.get(cv2.CAP_PROP_FPS) or 30
cap.set(cv2.CAP_PROP_POS_MSEC, float(ss) * 1000)
w, h = x1 - x0, y1 - y0; scale = min(1.0, maxw / w); W, H = int(w * scale) // 2 * 2, int(h * scale) // 2 * 2
cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')
cmd = ['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{W}x{H}', '-r', str(fps), '-i', '-',
       '-ss', ss, *(['-t', dur] if dur else []), '-i', src, '-map', '0:v', '-map', '1:a?', '-c:v', 'libx264', '-preset', 'slow', '-crf', '28',
       '-pix_fmt', 'yuv420p', '-movflags', '+faststart', '-c:a', 'aac', '-b:a', '96k', '-shortest', '-map_metadata', '-1', out]
p = subprocess.Popen(cmd, stdin=subprocess.PIPE)
n = 0; blurred = 0; limit = int(float(dur) * fps) if dur else None
while True:
    ok, f = cap.read()
    if not ok or (limit is not None and n >= limit): break
    f = cv2.resize(f[y0:y1, x0:x1], (W, H))
    g = cv2.cvtColor(f, cv2.COLOR_BGR2GRAY)
    faces = sorted(cascade.detectMultiScale(g, 1.1, 5, minSize=(18, 18)), key=lambda r: r[2] * r[3]) if FACES else []
    if FOLLOW:
        big = [r for r in cascade.detectMultiScale(g, 1.1, 5, minSize=(60, 60)) if r[0] < W * .62]
        if len(big):
            x_, y_, fw_, fh_ = max(big, key=lambda r: r[2] * r[3]); e = int(x_ + fw_ * 1.25)
            edge = e if edge is None else int(edge * .8 + e * .2)
        if edge is not None:
            f[:, edge:] = cv2.GaussianBlur(f[:, edge:], (0, 0), 22); blurred += 1
    if RIGHT:
        xr = int(W * RIGHT); f[:, xr:] = cv2.GaussianBlur(f[:, xr:], (0, 0), 22); blurred += 1
    for (x, y, fw, fh) in faces[:-1]:  # keep the largest face (the coach), blur the rest
        pad = int(fw * .35); xa, ya = max(0, x - pad), max(0, y - pad); xb, yb = min(W, x + fw + pad), min(H, y + fh + pad)
        f[ya:yb, xa:xb] = cv2.GaussianBlur(f[ya:yb, xa:xb], (0, 0), 18); blurred += 1
    p.stdin.write(f.tobytes()); n += 1
p.stdin.close(); p.wait(); print(out, n, 'frames', blurred, 'face boxes blurred', f'{W}x{H}')
