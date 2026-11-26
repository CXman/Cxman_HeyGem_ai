import av, numpy as np, os
from scipy.io import wavfile
import soundfile as sf
from faster_whisper import WhisperModel

src = r'C:/geek softwares/ComfyUI/ComfyUI/input/口播视频男.mp4'
dst = r'C:/geek softwares/ComfyUI/ComfyUI/models/gpt_sovits/口播男声/参考音频'
os.makedirs(dst, exist_ok=True)

with av.open(src) as c:
    a = c.streams.audio[0]
    resampler = av.AudioResampler(format='s16', layout='mono', rate=16000)
    chunks = []
    for frame in c.decode(a):
        for r in resampler.resample(frame):
            chunks.append(r.to_ndarray().reshape(-1))
audio = np.concatenate(chunks)
print('原始时长 %.2fs' % (len(audio) / 16000))

cut = audio[:int(8 * 16000)]
wavfile.write(os.path.join(dst, 'ref.wav'), 16000, cut.astype(np.int16))

data, sr = sf.read(os.path.join(dst, 'ref.wav'), dtype='float32')
model = WhisperModel('small', device='cpu', compute_type='int8')
segments, info = model.transcribe(data, language='zh', beam_size=5)
text = ''.join(s.text for s in segments)

with open(os.path.join(dst, 'ref.txt'), 'w', encoding='utf-8') as f:
    f.write(text)
with open(r'C:/MyDocuments/Projects/Cxman_HeyGem_ai/transcript_result.txt', 'w', encoding='utf-8') as f:
    f.write(text)
print('DONE 参考音频 %.2fs' % (len(cut) / 16000))
