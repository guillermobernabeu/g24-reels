import sys,subprocess,numpy as np
from faster_whisper import WhisperModel
m=WhisperModel(sys.argv[2] if len(sys.argv)>2 else "small",compute_type="int8",cpu_threads=2)
s,_=m.transcribe(np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',sys.argv[1],'-ac','1','-ar','16000','-f','f32le','-'],capture_output=True).stdout,np.float32),language="es")
for x in s: print(round(x.start,1),round(x.end,1),x.text)
