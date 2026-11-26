import soundfile as sf
from faster_whisper import WhisperModel

audio, sr = sf.read(r'C:/geek softwares/ComfyUI/ComfyUI/models/gpt_sovits/口播女声/参考音频/ref.wav', dtype='float32')
model = WhisperModel('small', device='cpu', compute_type='int8')
segments, info = model.transcribe(audio, language='zh', beam_size=5)
text = ''.join(s.text for s in segments)

with open(r'C:/geek softwares/ComfyUI/ComfyUI/models/gpt_sovits/口播女声/参考音频/ref.txt', 'w', encoding='utf-8') as f:
    f.write(text)
with open(r'C:/MyDocuments/Projects/Cxman_HeyGem_ai/transcript_result.txt', 'w', encoding='utf-8') as f:
    f.write(text)
print('DONE')
