"""Render the actual timed console transcript to reviewable MP4 artifacts."""
import json
from pathlib import Path
import subprocess
import textwrap
from PIL import Image,ImageDraw,ImageFont
import imageio_ffmpeg

ROOT=Path(__file__).resolve().parents[1]
def main():
    captured=json.loads((ROOT/'media/demo-events.json').read_text(encoding='utf-8'))
    events=captured['events'];end=events[-1]['t']
    font=ImageFont.truetype('C:/Windows/Fonts/consola.ttf',22)
    title=ImageFont.truetype('C:/Windows/Fonts/arialbd.ttf',30)
    small=ImageFont.truetype('C:/Windows/Fonts/arial.ttf',18)
    for name,duration in [('demo-30s.mp4',30),('demo-backup.mp4',60)]:
        proc=subprocess.Popen([imageio_ffmpeg.get_ffmpeg_exe(),'-y','-f','rawvideo','-vcodec','rawvideo','-pix_fmt','rgb24',
              '-s','1280x720','-r','5','-i','-','-an','-c:v','libx264','-pix_fmt','yuv420p','-crf','22',
              '-movflags','+faststart',str(ROOT/'media'/name)],stdin=subprocess.PIPE,stdout=subprocess.DEVNULL,stderr=subprocess.PIPE)
        for frame in range(duration*5):
            t=(frame/5)/max(1,duration-6)*end
            visible=[e for e in events if e['t']<=t]
            im=Image.new('RGB',(1280,720),'#102C3B');d=ImageDraw.Draw(im)
            d.text((36,23),'MEO / AI thật chạy cục bộ',font=title,fill='#F6F4EF')
            d.text((36,68),'Video từ transcript lời gọi thật có timestamp; không phải quay màn hình desktop.',font=small,fill='#A9D8D9')
            lines=[]
            for e in visible:
                for i,line in enumerate(textwrap.wrap(e['text'],width=92,replace_whitespace=True)):
                    lines.append((f'[{e["t"]:05.1f}] ' if i==0 else '        ')+line)
            for i,line in enumerate(lines[-18:]):
                d.text((36,113+i*28),line,font=font,fill='#60D3D3' if '> ' in line else '#EBEFEF')
            d.text((36,667),captured['recorded_at']+'  |  '+f'{frame/5:.1f}/{duration}s',font=small,fill='#A9D8D9')
            proc.stdin.write(im.tobytes())
        proc.stdin.close();err=proc.stderr.read();proc.wait()
        if proc.returncode:raise RuntimeError(err.decode(errors='replace'))
        print('Created media/'+name)
if __name__=='__main__':main()
