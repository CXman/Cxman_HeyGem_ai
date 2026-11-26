import soundfile as sf
from faster_whisper import WhisperModel

ref = r'C:/geek softwares/ComfyUI/ComfyUI/models/gpt_sovits/口播女声/参考音频/ref.wav'
audio, sr = sf.read(ref, dtype='float32')
cut = audio[:int(8 * sr)]  # 截取前 8 秒
sf.write(ref, cut, sr)

model = WhisperModel('small', device='cpu', compute_type='int8')
segments, info = model.transcribe(cut, language='zh', beam_size=5)
text = ''.join(s.text for s in segments)

with open(r'C:/geek softwares/ComfyUI/ComfyUI/models/gpt_sovits/口播女声/参考音频/ref.txt', 'w', encoding='utf-8') as f:
    f.write(text)
with open(r'C:/MyDocuments/Projects/Cxman_HeyGem_ai/transcript_result.txt', 'w', encoding='utf-8') as f:
    f.write(text)
print('DONE dur=%.2fs' % (len(cut) / sr))
