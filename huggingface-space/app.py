"""VoiceStudio voice generator on a free Hugging Face Space (Gradio SDK).

Runs VoiceStudio's default engine, OmniVoice (k2-fsa/OmniVoice), with the
Gradio demo that ships in the VoiceStudio repo (omnivoice/cli/demo.py):
voice cloning from a reference clip, voice design from a text description,
and 600+ languages.

Works on both kinds of Space hardware:
  * ZeroGPU  - the model sits on the GPU and each request borrows a GPU slot
               through @spaces.GPU (a few seconds per sentence).
  * CPU basic - no GPU; slower (roughly 30-60 s per sentence).
"""
import logging
import os
from typing import Any, Dict

# Hugging Face sets SPACES_ZERO_GPU on ZeroGPU hardware. `spaces` must be
# imported before torch touches CUDA.
ZERO_GPU = bool(os.environ.get("SPACES_ZERO_GPU"))
if ZERO_GPU:
    import spaces

import numpy as np
import torch

from omnivoice import OmniVoice, OmniVoiceGenerationConfig
from omnivoice.cli.demo import build_demo
from omnivoice.utils.dtype import tts_dtype_name

logging.basicConfig(level=logging.INFO, format="%(asctime)s %(name)s %(levelname)s: %(message)s")

CHECKPOINT = os.environ.get("OMNIVOICE_MODEL", "k2-fsa/OmniVoice")
# Whisper auto-transcribes your reference clip for voice cloning. Set the
# Space variable NO_ASR=1 to skip it (you then type the reference text yourself).
LOAD_ASR = os.environ.get("NO_ASR") != "1"

ASR_MODEL = "openai/whisper-large-v3-turbo"

if ZERO_GPU:
    # ZeroGPU has no GPU at start-up, so newer transformers cannot place
    # weights straight onto "cuda". Load on the CPU, then move the module:
    # `spaces` defers that move until a request gets a GPU.
    print(f"Loading {CHECKPOINT} for ZeroGPU ...", flush=True)
    model = OmniVoice.from_pretrained(
        CHECKPOINT, device_map="cpu", dtype=torch.float16,
        allow_tokenizer_fallback=True, load_asr=False,
    )
    model.to("cuda")
    if LOAD_ASR:
        # Whisper (reference-clip transcription) stays on the CPU.
        from transformers import pipeline as hf_pipeline

        model._asr_pipe = hf_pipeline(
            "automatic-speech-recognition", model=ASR_MODEL, dtype=torch.float32, device="cpu"
        )
else:
    device = "cuda" if torch.cuda.is_available() else "cpu"
    dtype = torch.float16 if device == "cuda" else getattr(torch, tts_dtype_name("cpu"))
    print(f"Loading {CHECKPOINT} on {device} ...", flush=True)
    model = OmniVoice.from_pretrained(
        CHECKPOINT, device_map=device, dtype=dtype,
        allow_tokenizer_fallback=True, load_asr=LOAD_ASR,
    )
sampling_rate = model.sampling_rate
print("Model loaded.", flush=True)


def _gen_core(
    text,
    language,
    ref_audio,
    instruct,
    num_step,
    guidance_scale,
    denoise,
    speed,
    duration,
    preprocess_prompt,
    postprocess_output,
    mode,
    ref_text=None,
):
    if not text or not text.strip():
        return None, "Please enter the text to synthesize."

    gen_config = OmniVoiceGenerationConfig(
        num_step=int(num_step or 32),
        guidance_scale=float(guidance_scale) if guidance_scale is not None else 2.0,
        denoise=bool(denoise) if denoise is not None else True,
        preprocess_prompt=bool(preprocess_prompt),
        postprocess_output=bool(postprocess_output),
    )
    lang = language if (language and language != "Auto") else None
    kw: Dict[str, Any] = dict(text=text.strip(), language=lang, generation_config=gen_config)
    if speed is not None and float(speed) != 1.0:
        kw["speed"] = float(speed)
    if duration is not None and float(duration) > 0:
        kw["duration"] = float(duration)

    try:
        if mode == "clone":
            if not ref_audio:
                return None, "Please upload a reference audio."
            kw["voice_clone_prompt"] = model.create_voice_clone_prompt(
                ref_audio=ref_audio, ref_text=ref_text
            )
        if instruct and instruct.strip():
            kw["instruct"] = instruct.strip()
        audio = model.generate(**kw)
    except Exception as e:  # show the error in the UI instead of crashing
        return None, f"Error: {type(e).__name__}: {e}"

    wav = audio[0]
    if isinstance(wav, torch.Tensor):
        wav = wav.detach().float().cpu().numpy()
    wav = np.asarray(wav, dtype=np.float32).squeeze()
    return (sampling_rate, (np.clip(wav, -1.0, 1.0) * 32767).astype(np.int16)), "Done."


if ZERO_GPU:
    generate_fn = spaces.GPU(duration=120)(_gen_core)
else:
    generate_fn = _gen_core

demo = build_demo(model, CHECKPOINT, generate_fn=generate_fn)

if __name__ == "__main__":
    demo.queue().launch(server_name="0.0.0.0", server_port=int(os.environ.get("PORT", "7860")))
