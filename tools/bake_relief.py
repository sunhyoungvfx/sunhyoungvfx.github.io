"""moon_disp.png(8비트 높낮이) -> assets/moon_relief.jpg
R = 동쪽 경사, G = 북쪽 경사, B = 높이. 8비트 계단을 먼저 매끈하게 편다."""
import numpy as np
from pathlib import Path
from PIL import Image
from scipy.ndimage import gaussian_filter
Image.MAX_IMAGE_PIXELS = None
here = Path(__file__).parent
q = np.asarray(Image.open(here/'moon_disp.png').convert('L')).astype(np.float32)
h = q.copy()
for i in range(40):                      # 원래 값의 반올림 범위 안에서만 부드럽게
    h = np.clip(gaussian_filter(h, 1.6, mode=('nearest', 'wrap')), q-.5, q+.5)
h = gaussian_filter(h, .6, mode=('nearest', 'wrap'))
H, W = h.shape
R = 19.87/1737.4/255                     # 한 단계의 높이(달 반지름 = 1)
lat = (0.5-(np.arange(H)+.5)/H)*np.pi
c = np.maximum(np.cos(lat), .03)[:, None]
e = (np.roll(h, -1, 1)-np.roll(h, 1, 1))*R/(2*2*np.pi/W)/c
p = np.pad(h, ((1, 1), (0, 0)), 'edge')
n = (p[:-2]-p[2:])*R/(2*np.pi/H)
print('slope p99.9', np.percentile(abs(e), 99.9), np.percentile(abs(n), 99.9))
f = lambda s: np.clip(s/.4*.5+.5, 0, 1)*255
out = np.dstack([f(e), f(n), h]).round().clip(0, 255).astype(np.uint8)
Image.fromarray(out).save(here.parent/'assets/moon_relief.jpg', quality=88, subsampling=0, optimize=True)
