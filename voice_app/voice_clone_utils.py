import sys
import os
from pathlib import Path
import soundfile as sf

RTVC_REPO = r"C:/Path/To/Real-Time-Voice-Cloning"
if RTVC_REPO not in sys.path:
    sys.path.insert(0, RTVC_REPO)

from encoder import inference as encoder
from synthesizer.inference import Synthesizer
from vocoder import inference as vocoder

encoder.load_model(Path(os.path.join(RTVC_REPO, "encoder/saved_models/pretrained.pt")))
synthesizer = Synthesizer(Path(os.path.join(RTVC_REPO, "synthesizer/saved_models/pretrained/pretrained.pt")))
vocoder.load_model(Path(os.path.join(RTVC_REPO, "vocoder/saved_models/pretrained/pretrained.pt")))

def clone_voice(user_voice_path, input_text, output_path):
    wav = encoder.preprocess_wav(Path(user_voice_path))
    embed = encoder.embed_utterance(wav)
    specs = synthesizer.synthesize_spectrograms([input_text], [embed])
    generated_wav = vocoder.infer_waveform(specs[0])
    sf.write(output_path, generated_wav, 22050)
