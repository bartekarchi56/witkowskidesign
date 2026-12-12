# Puts The Invisible Regular together: Blender frames + type overlay + voice + music bed.
#   python3 encode.py FRAMES_DIR OVERLAY_DIR OUT.mp4 [BED.wav]
# Levels follow marketing/animation/voice.js: voice about -15 dB, music about -19 dB, ducking under the voice.
import os, re, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__))
frames, overlay, out = sys.argv[1:4]
bed = sys.argv[4] if len(sys.argv) > 4 else None
voice = os.path.join(HERE, 'voice-en.mp3')
CLEAN = 'highpass=f=80,acompressor=threshold=0.063:ratio=4:attack=5:release=100'

def mean(file, af):
    e = subprocess.run(['ffmpeg', '-hide_banner', '-i', file, '-af', af + ',volumedetect', '-vn', '-f', 'null', '-'],
                       capture_output=True, text=True).stderr
    return float(re.search(r'mean_volume: (-?[\d.]+) dB', e).group(1))

vg = -15 - mean(voice, CLEAN + ',silenceremove=stop_periods=-1:stop_duration=0.2:stop_threshold=-40dB')
cmd = ['ffmpeg', '-y', '-loglevel', 'error', '-framerate', '30', '-i', os.path.join(frames, '%04d.png'),
       '-framerate', '30', '-i', os.path.join(overlay, '%04d.png'), '-i', voice]
v = '[0:v]scale=1080:1920:flags=lanczos[bg];[bg][1:v]overlay=0:0:format=auto,format=yuv420p[v]'
if bed:
    bg = -19 - mean(bed, 'anull')
    cmd += ['-i', bed]
    a = (f'[2:a]{CLEAN},volume={vg:.2f}dB,aformat=channel_layouts=stereo,asplit[vo1][vo2];'
         f'[3:a]volume={bg:.2f}dB,afade=t=out:st=29.3:d=1.2[bed0];[bed0][vo1]sidechaincompress=threshold=0.06:ratio=3:attack=25:release=450[bed];'
         f'[bed][vo2]amix=inputs=2:normalize=0:duration=first,alimiter=limit=0.89:level=false,apad[a]')
else:
    a = f'[2:a]{CLEAN},volume={vg:.2f}dB,aformat=channel_layouts=stereo,apad[a]'
cmd += ['-filter_complex', v + ';' + a, '-map', '[v]', '-map', '[a]', '-t', '30.5',
        '-c:v', 'libx264', '-preset', 'slow', '-crf', '17', '-pix_fmt', 'yuv420p', '-profile:v', 'high', '-level', '4.0',
        '-c:a', 'aac', '-b:a', '192k', '-ar', '48000', '-movflags', '+faststart', out]
subprocess.run(cmd, check=True)
print('✓', out)
