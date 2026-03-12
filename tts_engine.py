import os
import torch
from TTS.api import TTS

class AuraVoiceEngine:
    def __init__(self, model_name="tts_models/multilingual/multi-dataset/xtts_v2"):
        """
        Initialize the AuraVoice Engine.
        Uses XTTS v2 by default for high-quality voice cloning.
        """
        self.device = "cuda" if torch.cuda.is_available() else "cpu"
        print(f"[*] Initializing AuraVoice-TTS on {self.device}...")
        self.tts = TTS(model_name).to(self.device)

    def generate_tts(self, text, speaker_wav=None, output_path="output.wav", language="en"):
        """
        Generate audio from text.
        :param text: Text to synthesize
        :param speaker_wav: Path to a reference audio file for cloning (optional)
        :param output_path: Where to save the result
        :param language: Language code (default 'en')
        """
        print(f"[*] Generating audio for: \"{text[:50]}...\"")
        
        if speaker_wav and os.path.exists(speaker_wav):
            # Voice Cloning mode
            self.tts.tts_to_file(
                text=text,
                speaker_wav=speaker_wav,
                language=language,
                file_path=output_path
            )
        else:
            # Standard TTS mode (using a default speaker if available in the model)
            # For XTTS v2, a speaker_wav or speaker name is usually required.
            # We'll use a built-in speaker if none provided for simplicity in this script.
            speakers = self.tts.speakers
            default_speaker = speakers[0] if speakers else None
            
            self.tts.tts_to_file(
                text=text,
                speaker=default_speaker,
                language=language,
                file_path=output_path
            )
        
        print(f"[+] Audio saved to: {output_path}")
        return output_path
