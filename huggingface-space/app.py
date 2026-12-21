"""VoiceStudio voice generator on a free Hugging Face Space (Gradio SDK, CPU).

Runs VoiceStudio's default engine, OmniVoice (k2-fsa/OmniVoice), with the
Gradio demo that ships in the VoiceStudio repo (omnivoice/cli/demo.py):
voice cloning from a reference clip, voice design from a text description,
and 600+ languages.
"""
import os
import sys

from omnivoice.cli.demo import main

if __name__ == "__main__":
    args = ["--model", "k2-fsa/OmniVoice", "--device", "cpu", "--port", os.environ.get("PORT", "7860")]
    # Whisper auto-transcribes your reference clip for voice cloning. Set the
    # Space variable NO_ASR=1 to skip it (faster start, less memory; you then
    # type the reference text yourself).
    if os.environ.get("NO_ASR") == "1":
        args.append("--no-asr")
    sys.exit(main(args))
