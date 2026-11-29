"""Nhan giong noi tieng Viet bang Whisper (faster-whisper, tuy chon).

Khong tai model khi import. Model chi tai ve lan dau goi transcribe()
(faster-whisper tu tai tu Hugging Face). Neu chua cai faster-whisper thi
ham transcribe() bao loi ro rang kem lenh cai dat.

Cai dat:  pip install faster-whisper
"""

import argparse


def transcribe(audio_path, model_name="small", language="vi",
               device="cpu", compute_type="int8"):
    """Chuyen file am thanh thanh chu tieng Viet. Tra ve chuoi text."""
    try:
        from faster_whisper import WhisperModel
    except ImportError as exc:
        raise RuntimeError(
            "Chua cai faster-whisper. Cai bang: pip install faster-whisper"
        ) from exc
    model = WhisperModel(model_name, device=device, compute_type=compute_type)
    segments, _info = model.transcribe(audio_path, language=language)
    return " ".join(seg.text.strip() for seg in segments).strip()


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Nhan giong noi tieng Viet (Whisper).")
    parser.add_argument("audio", help="Duong dan file am thanh (wav/mp3/...)")
    parser.add_argument("--model", default="small",
                        help="Ten model faster-whisper (mac dinh: small)")
    parser.add_argument("--language", default="vi", help="Ngon ngu (mac dinh: vi)")
    parser.add_argument("--device", default="cpu", help="cpu hoac cuda")
    parser.add_argument("--compute-type", default="int8",
                        help="Kieu tinh toan (mac dinh: int8)")
    args = parser.parse_args()
    print(transcribe(args.audio, model_name=args.model,
                     language=args.language, device=args.device,
                     compute_type=args.compute_type))
