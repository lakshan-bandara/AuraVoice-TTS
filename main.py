import argparse
import sys
from tts_engine import AuraVoiceEngine

def main():
    parser = argparse.ArgumentParser(description="AuraVoice-TTS: Professional Offline Text-to-Speech & Voice Cloning")
    
    parser.add_argument("--text", type=str, required=True, help="The text to convert to speech")
    parser.add_argument("--output", type=str, default="aura_output.wav", help="Output audio file path")
    parser.add_argument("--clone", type=str, help="Path to reference audio file for voice cloning")
    parser.add_argument("--lang", type=str, default="en", help="Language code (e.g., en, es, fr, etc.)")
    
    args = parser.parse_args()

    try:
        engine = AuraVoiceEngine()
        engine.generate_tts(
            text=args.text,
            speaker_wav=args.clone,
            output_path=args.output,
            language=args.lang
        )
    except Exception as e:
        print(f"[!] Error: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()
