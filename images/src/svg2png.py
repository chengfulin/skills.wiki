"""把 images/src/*.svg 以 headless Chrome 轉成 images/*.png（寬 1600px、白底）。

用法：python3 images/src/svg2png.py [名稱 ...]   # 不給名稱就全部重轉
需要 macOS 的 Google Chrome；中文字型用系統的 PingFang TC。
"""
import re, subprocess, sys, tempfile, pathlib

SRC = pathlib.Path(__file__).resolve().parent
OUT = SRC.parent
CHROME = '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome'
W, PAD = 1600, 32

names = sys.argv[1:] or sorted(p.stem for p in SRC.glob('*.svg'))
profile = tempfile.mkdtemp()
with tempfile.TemporaryDirectory() as tmp:
    for n in names:
        svg = (SRC / f'{n}.svg').read_text().split('\n', 1)[1]
        vw, vh = map(float, re.search(r'viewBox="0 0 ([\d.]+) ([\d.]+)"', svg).groups())
        h = round(vh * (W - 2 * PAD) / vw) + 2 * PAD
        html = pathlib.Path(tmp) / f'{n}.html'
        html.write_text(
            '<!DOCTYPE html><meta charset=utf-8><style>'
            f'html,body{{margin:0;background:#fff;color:#0c0d0e}}body{{padding:{PAD}px}}'
            f'svg{{display:block;width:{W - 2 * PAD}px;height:auto}}'
            'svg,svg g{font-family:-apple-system,"PingFang TC",sans-serif}'
            f'</style>{svg}')
        subprocess.run([CHROME, '--headless=new', '--hide-scrollbars', f'--user-data-dir={profile}',
                        '--force-device-scale-factor=1', f'--window-size={W},{h}',
                        f'--screenshot={OUT / (n + ".png")}', html.as_uri()],
                       check=True, capture_output=True, timeout=60)
        print(f'{n}.png {W}x{h}')
