import sys, subprocess, pathlib
from playwright.sync_api import sync_playwright
D=pathlib.Path(__file__).parent.resolve()
FPS=30; DUR=30
import os, glob
CHROME=os.environ.get("CHROME") or (glob.glob("/opt/pw-browsers/chromium_headless_shell-*/chrome-headless-shell-linux64/chrome-headless-shell") or [None])[-1]
def main(out, only=None):
    with sync_playwright() as p:
        b=p.chromium.launch(executable_path=CHROME); pg=b.new_page(viewport={"width":1080,"height":1920},device_scale_factor=1)
        pg.goto((D/"reel.html").as_uri()); pg.wait_for_timeout(500)
        if only is not None:
            for t in only:
                pg.evaluate(f"render({t})"); pg.screenshot(path=str(D/f"frame_{t}.png"))
            b.close(); return
        ff=subprocess.Popen(["ffmpeg","-y","-loglevel","error","-f","image2pipe","-framerate",str(FPS),"-c:v","mjpeg","-i","-","-vf","format=yuv420p","-c:v","libx264","-crf","23","-preset","veryfast","-pix_fmt","yuv420p","-movflags","+faststart",out+".tmp.mp4"],stdin=subprocess.PIPE)
        for f in range(FPS*DUR):
            pg.evaluate(f"render({f/FPS})")
            ff.stdin.write(pg.screenshot(type="jpeg",quality=92))
        ff.stdin.close(); ff.wait(); b.close()
        pathlib.Path(out+".tmp.mp4").rename(out)
if __name__=="__main__":
    if sys.argv[1]=="frames": main(None,[float(x) for x in sys.argv[2:]])
    else: main(sys.argv[1])
