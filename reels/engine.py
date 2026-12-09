"""Reels render engine: PIL frames -> ffmpeg, one file per scene, concat, add music."""
import math, os, subprocess, functools, random, wave
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W, H, FPS = 1080, 1920, 30
FD = os.environ.get('FONT_DIR', os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'fonts'))
ANTON = os.path.join(FD, 'Anton-Regular.ttf')
POPB = os.path.join(FD, 'Poppins-Bold.ttf')
POPM = os.path.join(FD, 'Poppins-Medium.ttf')
EMOJI = os.path.join(FD, 'NotoColorEmoji.ttf')
HANDLE = os.environ.get('HESAP', '@hertelden.60snbilgi')


@functools.lru_cache(None)
def font(path, size):
    return ImageFont.truetype(path, size)


def hexc(h, a=255):
    h = h.lstrip('#')
    return (int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16), a)


def clamp(x, a=0.0, b=1.0):
    return max(a, min(b, x))


def eo3(p):
    p = clamp(p)
    return 1 - (1 - p) ** 3


def eback(p, s=1.8):
    p = clamp(p) - 1
    return 1 + (s + 1) * p ** 3 + s * p ** 2


LUTS = {}


def with_alpha(img, a):
    if a >= 0.995:
        return img
    k = int(a * 100)
    if k not in LUTS:
        LUTS[k] = [int(v * k / 100) for v in range(256)]
    im = img.copy()
    im.putalpha(img.getchannel('A').point(LUTS[k]))
    return im


def comp(base, img, x, y):
    x, y = int(round(x)), int(round(y))
    bw, bh = base.size
    w, h = img.size
    x0, y0, x1, y1 = max(0, x), max(0, y), min(bw, x + w), min(bh, y + h)
    if x1 <= x0 or y1 <= y0:
        return
    if (x0, y0, x1, y1) != (x, y, x + w, y + h):
        img = img.crop((x0 - x, y0 - y, x1 - x, y1 - y))
    if base.mode == 'RGB':
        base.paste(img, (x0, y0), img)
    else:
        base.alpha_composite(img, (x0, y0))


def add_shadow(im, blur=12, off=6, op=0.55):
    pad = blur * 2
    out = Image.new('RGBA', (im.width + pad * 2, im.height + pad * 2), (0, 0, 0, 0))
    a = Image.new('L', out.size, 0)
    a.paste(im.getchannel('A'), (pad, pad + off))
    a = a.filter(ImageFilter.GaussianBlur(blur)).point(lambda v: int(v * op))
    sh = Image.new('RGBA', out.size, (0, 0, 0, 255))
    sh.putalpha(a)
    out.alpha_composite(sh)
    out.alpha_composite(im, (pad, pad))
    return out


def parse(line):
    parts = line.split('*')
    return [(p, i % 2 == 1) for i, p in enumerate(parts) if p]


def text_img(lines, fpath, size, color='#FFFFFF', accent='#FFD23F', lh=1.12,
             align='center', shadow=True, maxw=920, box=False, alpha=255):
    if isinstance(lines, str):
        lines = [lines]
    while True:
        f = font(fpath, size)
        widths = [sum(f.getlength(t) for t, _ in parse(l)) for l in lines]
        if max(widths) <= maxw or size < 20:
            break
        size = int(size * 0.95)
    lineh = int(size * lh)
    asc, desc = f.getmetrics()
    padx = 24 if box else 6
    w = int(max(widths)) + padx * 2 + 4
    h = lineh * (len(lines) - 1) + asc + desc + 16
    im = Image.new('RGBA', (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    y = 6
    for l, lw in zip(lines, widths):
        x = (w - lw) / 2 if align == 'center' else padx
        for t, acc in parse(l):
            tw = f.getlength(t)
            if acc and box:
                bb = d.textbbox((x, y), t, font=f)
                d.rounded_rectangle((x - 14, bb[1] - 10, x + tw + 14, bb[3] + 12), radius=14,
                                    fill=hexc(accent))
                d.text((x, y), t, font=f, fill=hexc('#111111'))
            else:
                c = accent if acc else color
                d.text((x, y), t, font=f, fill=hexc(c, alpha if not acc else 255))
            x += tw
        y += lineh
    return add_shadow(im) if shadow else im


@functools.lru_cache(None)
def emoji_img(ch, size):
    f = font(EMOJI, 109)
    im = Image.new('RGBA', (180, 180), (0, 0, 0, 0))
    ImageDraw.Draw(im).text((20, 20), ch, font=f, embedded_color=True)
    im = im.crop(im.getbbox())
    s = size / max(im.size)
    im = im.resize((int(im.width * s), int(im.height * s)), Image.LANCZOS)
    return add_shadow(im, blur=14, off=10, op=0.45)


def pill(text, bg, fg='#FFFFFF', size=34, padx=30, pady=16, fpath=POPB):
    f = font(fpath, size)
    tw = f.getlength(text)
    asc, desc = f.getmetrics()
    w, h = int(tw + padx * 2), int(asc + desc * 0.3 + pady * 2)
    im = Image.new('RGBA', (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle((0, 0, w - 1, h - 1), radius=h // 2, fill=hexc(bg) if isinstance(bg, str) else bg)
    d.text((padx, pady - 2), text, font=f, fill=hexc(fg))
    return im


def grad_box(w, h, c1, c2, radius):
    g = np.linspace(0, 1, w)[None, :, None]
    a, b = np.array(hexc(c1)[:3]), np.array(hexc(c2)[:3])
    arr = (a * (1 - g) + b * g).repeat(h, 0).astype(np.uint8)
    im = Image.fromarray(arr, 'RGB').convert('RGBA')
    m = Image.new('L', (w, h), 0)
    ImageDraw.Draw(m).rounded_rectangle((0, 0, w - 1, h - 1), radius=radius, fill=255)
    im.putalpha(m)
    return im


@functools.lru_cache(None)
def logo(size):
    big = size * 4
    im = grad_box(big, big, '#FF3D6E', '#FFB300', 0)
    m = Image.new('L', (big, big), 0)
    ImageDraw.Draw(m).ellipse((0, 0, big - 1, big - 1), fill=255)
    im.putalpha(m)
    d = ImageDraw.Draw(im)
    f = font(POPB, int(big * 0.5))
    tw = f.getlength('ht')
    bb = d.textbbox((0, 0), 'ht', font=f)
    d.text(((big - tw) / 2, (big - (bb[3] - bb[1])) / 2 - bb[1]), 'ht', font=f, fill=(255, 255, 255, 255))
    return im.resize((size, size), Image.LANCZOS)


def follow_btn():
    im = grad_box(560, 128, '#FF3D6E', '#FFB300', 64)
    d = ImageDraw.Draw(im)
    f = font(POPB, 54)
    t = '+  Takip et'
    tw = f.getlength(t)
    d.text(((560 - tw) / 2, 22), t, font=f, fill=(255, 255, 255, 255))
    return add_shadow(im, blur=16, off=10, op=0.5)


# ---------------------------------------------------------------- scene model
class El:
    """Positioned image with an entrance animation."""

    def __init__(self, img, cx, cy, t0=0.0, anim='up', d=0.45, idle=None, sfx=None):
        self.img, self.cx, self.cy, self.t0, self.anim, self.d = img, cx, cy, t0, anim, d
        self.idle, self.sfx = idle, sfx

    def draw(self, fr, tl, dur):
        u = tl - self.t0
        if u < 0:
            return
        p = u / self.d
        a, s, dy = 1.0, 1.0, 0.0
        if self.anim == 'up':
            a, dy = clamp(p * 1.6), 60 * (1 - eo3(p))
        elif self.anim == 'pop':
            a, s = clamp(p * 2.5), 0.55 + 0.45 * eback(p)
        elif self.anim == 'stamp':
            a, s = clamp(p * 3), 1.9 - 0.9 * eo3(p)
        elif self.anim == 'fade':
            a = clamp(p)
        elif self.anim == 'left':
            a, dy = clamp(p * 1.6), 0
            self._dx = -80 * (1 - eo3(p))
        if self.idle == 'float':
            dy += 10 * math.sin(tl * 2.4 + self.cx * 0.01)
        elif self.idle == 'pulse':
            s *= 1 + 0.045 * math.sin(tl * 6.0)
        out = clamp((dur - tl) / 0.2)
        a *= out
        s *= 1 - 0.06 * (1 - out)
        if a <= 0.01:
            return
        im = self.img
        if abs(s - 1) > 0.004:
            im = im.resize((max(1, int(im.width * s)), max(1, int(im.height * s))), Image.BILINEAR)
        im = with_alpha(im, a)
        dx = getattr(self, '_dx', 0) if self.anim == 'left' else 0
        comp(fr, im, self.cx - im.width / 2 + dx, self.cy - im.height / 2 + dy)


class Dyn:
    """Custom per-frame drawing: fn(frame, tl, dur)."""

    def __init__(self, fn, sfx=None, t0=0.0):
        self.fn, self.sfx, self.t0 = fn, sfx, t0

    def draw(self, fr, tl, dur):
        self.fn(fr, tl, dur)


class Scene:
    def __init__(self, dur, items):
        self.dur, self.items = dur, items


def out_alpha(tl, dur):
    return clamp((dur - tl) / 0.2)


# ---------------------------------------------------------------- background
def make_bg(top, bottom):
    y = np.linspace(0, 1, H)[:, None, None]
    x = np.linspace(-1, 1, W)[None, :, None]
    a, b = np.array(hexc(top)[:3], float), np.array(hexc(bottom)[:3], float)
    arr = a * (1 - y) + b * y
    r = np.sqrt(x ** 2 * 0.8 + ((y - 0.5) * 2) ** 2 * 0.55)
    arr = arr * (1 - 0.35 * np.clip(r - 0.55, 0, 1))
    rng = np.random.default_rng(3)
    arr += rng.normal(0, 3.0, (H, W, 1))
    im = Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8), 'RGB')
    d = ImageDraw.Draw(im, 'RGBA')
    for gy in range(40, H, 54):
        for gx in range(27, W, 54):
            d.ellipse((gx - 2, gy - 2, gx + 2, gy + 2), fill=(255, 255, 255, 34))
    return im


@functools.lru_cache(None)
def blob(color, size=1100, op=0.42):
    yy, xx = np.mgrid[0:size, 0:size]
    r = np.sqrt((xx - size / 2) ** 2 + (yy - size / 2) ** 2) / (size / 2)
    a = np.clip(1 - r, 0, 1) ** 2.2 * 255 * op
    c = hexc(color)
    arr = np.zeros((size, size, 4), np.uint8)
    arr[..., 0], arr[..., 1], arr[..., 2] = c[0], c[1], c[2]
    arr[..., 3] = a.astype(np.uint8)
    return Image.fromarray(arr, 'RGBA')


class Video:
    def __init__(self, key, title, bg, blobs, accent, scenes, music):
        self.key, self.title, self.bg, self.blobs, self.accent = key, title, bg, blobs, accent
        self.scenes, self.music = scenes, music
        self.total = sum(s.dur for s in scenes)
        self._base = None
        rng = random.Random(7)
        self.parts = [(rng.uniform(0, W), rng.uniform(0, H), rng.uniform(20, 70), rng.uniform(2, 5),
                       rng.randint(30, 110)) for _ in range(46)]

    def base(self):
        if self._base is None:
            self._base = make_bg(*self.bg)
            self._brand = brand_row()
        return self._base

    def frame(self, si, tl):
        tg = sum(s.dur for s in self.scenes[:si]) + tl
        fr = self.base().copy()
        for i, c in enumerate(self.blobs):
            b = blob(c)
            x = W / 2 + 330 * math.sin(tg * (0.21 + 0.07 * i) + i * 2.1) - b.width / 2
            y = H * (0.25 + 0.27 * i) + 220 * math.cos(tg * (0.17 + 0.05 * i) + i) - b.height / 2
            comp(fr, b, x, y)
        sc = self.scenes[si]
        for it in sc.items:
            if getattr(it, 'under', False):
                it.draw(fr, tl, sc.dur)
        d = ImageDraw.Draw(fr, 'RGBA')
        for (x, y, sp, r, a) in self.parts:
            yy = (y - sp * tg) % H
            d.ellipse((x - r, yy - r, x + r, yy + r), fill=(255, 255, 255, a))
        # progress bar
        d.rounded_rectangle((60, 200, 1020, 208), radius=4, fill=(255, 255, 255, 60))
        d.rounded_rectangle((60, 200, 60 + max(8, 960 * tg / self.total), 208), radius=4, fill=(255, 255, 255, 235))
        comp(fr, self._brand, 60, 236)
        for it in sc.items:
            if not getattr(it, 'under', False):
                it.draw(fr, tl, sc.dur)
        return fr


def brand_row():
    lg = logo(76)
    f = font(POPB, 36)
    tw = int(f.getlength(HANDLE))
    im = Image.new('RGBA', (76 + 20 + tw + 10, 80), (0, 0, 0, 0))
    im.alpha_composite(lg, (0, 2))
    ImageDraw.Draw(im).text((96, 14), HANDLE, font=f, fill=(255, 255, 255, 240))
    return add_shadow(im, blur=8, off=3, op=0.5)


# ---------------------------------------------------------------- rendering
def render_scene(video, si, outdir):
    sc = video.scenes[si]
    n = int(round(sc.dur * FPS))
    final = os.path.join(outdir, f'{video.key}_s{si:02d}.mp4')
    tmp = os.path.join(outdir, f'{video.key}_s{si:02d}.tmp.mp4')
    cmd = ['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}',
           '-r', str(FPS), '-i', '-', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '20',
           '-pix_fmt', 'yuv420p', '-r', str(FPS), tmp]
    p = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    for k in range(n):
        p.stdin.write(video.frame(si, k / FPS).convert('RGB').tobytes())
    p.stdin.close()
    if p.wait() == 0:
        os.replace(tmp, final)
    return final


# ---------------------------------------------------------------- audio
SR = 44100


def midi(n):
    return 440 * 2 ** ((n - 69) / 12)


def sfx_events(video):
    ev, t0 = [], 0.0
    for i, sc in enumerate(video.scenes):
        # Not: eskiden her sahne geçişine otomatik "whoosh" eklenirdi; ucuz durduğu için kaldırıldı.
        for it in sc.items:
            if it.sfx:
                ev.append((t0 + it.t0, it.sfx))
        t0 += sc.dur
    return ev


def make_audio(video, path, voice=None):
    m = video.music
    total = video.total
    n = int(total * SR)
    t = np.arange(n) / SR
    out = np.zeros(n)
    rng = np.random.default_rng(11)
    beat = 60 / m['bpm']
    bar = beat * 4
    # pad chords
    for i in range(int(total / bar) + 1):
        ch = m['chords'][i % len(m['chords'])]
        s = i * bar
        i0, i1 = int(s * SR), min(n, int((s + bar + 0.6) * SR))
        if i0 >= n:
            break
        tt = t[i0:i1] - s
        env = np.minimum(1, tt / 0.35) * np.clip((bar + 0.6 - tt) / 0.6, 0, 1)
        sig = np.zeros_like(tt)
        for note in ch:
            f = midi(note)
            sig += np.sin(2 * np.pi * f * tt) + 0.5 * np.sin(2 * np.pi * f * 1.004 * tt + 1) \
                + 0.18 * np.sin(2 * np.pi * 2 * f * tt)
        out[i0:i1] += 0.035 * env * sig
        # bass on each beat
        for b in range(4):
            bs = s + b * beat
            j0, j1 = int(bs * SR), min(n, int((bs + beat) * SR))
            if j0 >= n:
                break
            u = t[j0:j1] - bs
            out[j0:j1] += 0.16 * np.sin(2 * np.pi * midi(ch[0] - 12) * u) * np.exp(-u * 3.2) * np.minimum(1, u / 0.01)
        # arpeggio 8ths
        for k in range(8):
            as_ = s + k * beat / 2
            j0, j1 = int(as_ * SR), min(n, int((as_ + 0.5) * SR))
            if j0 >= n:
                break
            u = t[j0:j1] - as_
            f = midi(ch[k % len(ch)] + 12 + (12 if k in (3, 7) else 0))
            out[j0:j1] += 0.045 * np.sin(2 * np.pi * f * u) * np.exp(-u * 9) * np.minimum(1, u / 0.004)
    # drums
    nb = int(total / beat) + 1
    for b in range(nb):
        bs = b * beat
        if b % 4 in (0, 2):
            j0, j1 = int(bs * SR), min(n, int((bs + 0.35) * SR))
            u = t[j0:j1] - bs
            ph = 2 * np.pi * (45 * u + (110 - 45) / 18 * (1 - np.exp(-18 * u)))
            out[j0:j1] += 0.42 * np.sin(ph) * np.exp(-u * 9)
        if b % 4 in (1, 3):
            j0, j1 = int(bs * SR), min(n, int((bs + 0.25) * SR))
            u = t[j0:j1] - bs
            nz = rng.normal(0, 1, len(u))
            nz = nz - np.convolve(nz, np.ones(6) / 6, 'same')
            out[j0:j1] += 0.16 * nz * np.exp(-u * 22)
        for hh in (0, 0.5):
            hs = bs + hh * beat
            j0, j1 = int(hs * SR), min(n, int((hs + 0.06) * SR))
            if j0 >= n:
                continue
            u = t[j0:j1] - hs
            nz = rng.normal(0, 1, len(u))
            nz = np.diff(np.concatenate([[0], nz]))
            out[j0:j1] += 0.035 * nz * np.exp(-u * 70)
    out *= 0.55
    # sfx
    for (ts, kind) in sfx_events(video):
        ts = max(0, ts)
        j0 = int(ts * SR)
        if kind == 'whoosh':
            L = int(0.45 * SR)
            u = np.arange(L) / SR
            nz = rng.normal(0, 1, L)
            nz = np.convolve(nz, np.ones(14) / 14, 'same')
            env = np.sin(np.pi * np.clip(u / 0.45, 0, 1)) ** 2
            sig = 0.55 * nz * env
        elif kind == 'pop':
            L = int(0.12 * SR)
            u = np.arange(L) / SR
            sig = 0.22 * np.sin(2 * np.pi * (620 * u + 900 * u * u)) * np.exp(-u * 38)
        elif kind == 'ding':
            L = int(0.9 * SR)
            u = np.arange(L) / SR
            sig = 0.16 * (np.sin(2 * np.pi * 1318.5 * u) + 0.6 * np.sin(2 * np.pi * 1975.5 * u)) * np.exp(-u * 5)
        elif kind == 'thump':
            L = int(0.3 * SR)
            u = np.arange(L) / SR
            sig = 0.5 * np.sin(2 * np.pi * (60 * u + 4 * (1 - np.exp(-20 * u)))) * np.exp(-u * 12)
        elif kind == 'tick':
            L = int(0.05 * SR)
            u = np.arange(L) / SR
            sig = 0.12 * np.sin(2 * np.pi * 2200 * u) * np.exp(-u * 90)
        else:
            continue
        j1 = min(n, j0 + len(sig))
        out[j0:j1] += sig[:j1 - j0] * (0.45 if voice is not None else 1.0)
    if voice is not None:
        v = np.zeros(n)
        L = min(n, len(voice))
        v[:L] = voice[:L]
        win = int(0.05 * SR)
        env = np.sqrt(np.convolve(v ** 2, np.ones(win) / win, 'same'))
        g = np.clip(env / (np.max(env) * 0.25 + 1e-9), 0, 1)
        k = int(0.25 * SR)
        g = np.convolve(g, np.ones(k) / k, 'same')
        g = np.maximum.accumulate(g[::-1])[::-1] * 0 + g
        out = out * (1 - 0.72 * np.clip(g * 1.6, 0, 1)) * 0.75 + v * (0.9 / (np.max(np.abs(v)) + 1e-9))
    # fades + normalise
    fo = int(1.2 * SR)
    out[-fo:] *= np.linspace(1, 0, fo)
    out[:400] *= np.linspace(0, 1, 400)
    out = np.tanh(out * 1.1)
    out = out / np.max(np.abs(out)) * 0.86
    st = np.stack([out, np.roll(out, 90) * 0.97], 1)
    data = (st * 32767).astype(np.int16)
    with wave.open(path, 'wb') as w:
        w.setnchannels(2)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes(data.tobytes())


def finish(video, outdir, final_path, voice=None):
    files = [os.path.join(outdir, f'{video.key}_s{i:02d}.mp4') for i in range(len(video.scenes))]
    lst = os.path.join(outdir, f'{video.key}_list.txt')
    with open(lst, 'w') as f:
        f.writelines(f"file '{p}'\n" for p in files)
    silent = os.path.join(outdir, f'{video.key}_silent.mp4')
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'concat', '-safe', '0', '-i', lst,
                    '-c', 'copy', silent], check=True)
    wav = os.path.join(outdir, f'{video.key}.wav')
    make_audio(video, wav, voice)
    tmp = final_path[:-4] + '.tmp.mp4'
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', silent, '-i', wav, '-map', '0:v', '-map', '1:a',
                    '-c:v', 'copy', '-af', 'loudnorm=I=-15:TP=-1.5:LRA=9', '-ar', '44100', '-c:a', 'aac', '-b:a', '192k', '-shortest', '-movflags', '+faststart', tmp],
                   check=True)
    os.replace(tmp, final_path)
