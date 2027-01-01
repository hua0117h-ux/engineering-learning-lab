"""Inspect an authorized local video; no downloads, no edits, no uploads, no audio decoding.
A successful result validates container/decoder/basic constraints, not visual realism.
Requires ffmpeg and ffprobe on PATH; Python standard library only.
"""
import argparse, hashlib, json, math, pathlib, subprocess, sys
from fractions import Fraction

def call(args):
    return subprocess.run(args, capture_output=True, text=True, timeout=180)

def sha256(path):
    h=hashlib.sha256()
    with path.open('rb') as f:
        for b in iter(lambda:f.read(1024*1024),b''): h.update(b)
    return h.hexdigest()

def review(path, expected_duration=None, duration_tolerance=.12, ratio=None, silent=True):
    if expected_duration is not None and (not math.isfinite(expected_duration) or expected_duration <= 0): raise ValueError('Expected duration must be positive and finite')
    if not math.isfinite(duration_tolerance) or duration_tolerance < 0: raise ValueError('Duration tolerance must be finite and nonnegative')
    if ratio is not None and Fraction(ratio) <= 0: raise ValueError('Aspect ratio must be positive')
    path=path.resolve(strict=True)
    if not path.is_file(): raise ValueError('Local regular file required')
    # Do not decode audio streams: use stream metadata for audio and a separate video count.
    # ffprobe -count_frames counts all selected streams, so select video here.
    meta=call(['ffprobe','-v','error','-show_streams','-show_format','-of','json',str(path)])
    if meta.returncode: raise RuntimeError('Metadata probe failed: '+meta.stderr[:300])
    d=json.loads(meta.stdout)
    videos=[s for s in d.get('streams',[]) if s.get('codec_type')=='video' and not s.get('disposition',{}).get('attached_pic')]
    audio=[s for s in d.get('streams',[]) if s.get('codec_type')=='audio']
    issues=[]
    if len(videos)!=1: issues.append('expected exactly one non-cover video stream')
    if silent and audio: issues.append('audio stream present: silent delivery not verified')
    if not videos: return {'file':path.name,'status':'HOLD','issues':issues}
    v=videos[0]
    w,h=v.get('width'),v.get('height')
    duration=d.get('format',{}).get('duration')
    vd=v.get('duration')
    try: dur=float(duration)
    except (ValueError,TypeError): dur=None
    if dur is None or not math.isfinite(dur) or dur<=0: issues.append('duration unavailable/invalid')
    if expected_duration is not None and (dur is None or not math.isfinite(dur) or abs(dur-expected_duration)>duration_tolerance):
        issues.append('duration differs from requested tolerance')
    if ratio and (not w or not h or abs(float(Fraction(w,h)/Fraction(ratio))-1)>.005): issues.append('stored frame aspect mismatch (display rotation/pixel aspect need separate check)')
    if v.get('sample_aspect_ratio') not in (None,'N/A','0:1','1:1'): issues.append('non-square pixel aspect: inspect display orientation')
    if any('rotation' in x for x in v.get('side_data_list',[])) or v.get('tags',{}).get('rotate'): issues.append('rotation metadata: inspect actual display orientation')
    count=call(['ffprobe','-v','error','-select_streams',str(v['index']),'-count_frames','-show_entries','stream=nb_read_frames','-of','json',str(path)])
    frames=None
    if count.returncode==0:
        frames=json.loads(count.stdout).get('streams',[{}])[0].get('nb_read_frames')
    if count.returncode or count.stderr.strip() or frames is None or not str(frames).isdigit() or int(frames)<=0: issues.append('decoded frame count missing or probe reported errors')
    decode=call(['ffmpeg','-nostdin','-v','error','-xerror','-i',str(path),'-map',f'0:{v["index"]}','-an','-sn','-dn','-f','null','-'])
    if decode.returncode or decode.stderr.strip(): issues.append('video decoding reported errors')
    return {'file':path.name,'sha256':sha256(path),'duration_s':dur,'video_duration_s':vd,'width':w,'height':h,
            'avg_frame_rate':v.get('avg_frame_rate'),'r_frame_rate':v.get('r_frame_rate'),
            'declared_frames':v.get('nb_frames'),'decoded_frames':frames,'audio_streams':len(audio),
            'video_decode_ok':decode.returncode==0 and not decode.stderr.strip(),
            'status':'HOLD' if issues else 'METADATA_AND_DECODE_PASS','issues':issues,
            'visual_review':'NOT_PERFORMED','note':'Frame-rate metadata is not proof of constant cadence. No judgment of physical realism, identity, aesthetics or prompt adherence.'}

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('path',type=pathlib.Path)
    p.add_argument('--duration',type=float)
    p.add_argument('--ratio',help='Stored width/height, e.g. 9/16')
    p.add_argument('--allow-audio-metadata',action='store_true',help='Do not flag presence of audio stream; never decodes sound')
    a=p.parse_args()
    try: r=review(a.path,a.duration,ratio=a.ratio,silent=not a.allow_audio_metadata)
    except (OSError,ValueError,ZeroDivisionError,RuntimeError,subprocess.TimeoutExpired,json.JSONDecodeError) as e:
        r={'status':'HOLD','issues':[str(e)],'visual_review':'NOT_PERFORMED'}
    print(json.dumps(r,indent=2,ensure_ascii=False))
    return 0 if r['status']=='METADATA_AND_DECODE_PASS' else 1
if __name__=='__main__': sys.exit(main())
