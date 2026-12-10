"""Decode generated tones with the actual commercial VLC candidate on Windows."""
import base64
import ctypes
import pathlib
import sys
import tempfile
import threading

TESTS = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(TESTS.parent / "app"))
from engine import VLC


def check():
    play_callback = ctypes.CFUNCTYPE(
        None, ctypes.c_void_p, ctypes.c_void_p, ctypes.c_uint, ctypes.c_int64
    )
    with tempfile.TemporaryDirectory() as directory:
        for name in ("tone.mp3", "tone.m4a"):
            fixture = TESTS / "fixtures" / (name + ".b64")
            source = pathlib.Path(directory) / name
            source.write_bytes(base64.b64decode(fixture.read_bytes()))

            backend = VLC(options=("--quiet",))
            decoded = threading.Event()

            @play_callback
            def play(_opaque, samples, count, _pts):
                if count and any(ctypes.string_at(samples, count * 2)):
                    decoded.set()

            try:
                library = backend.lib
                library.libvlc_audio_set_callbacks.argtypes = [
                    ctypes.c_void_p, play_callback, ctypes.c_void_p, ctypes.c_void_p,
                    ctypes.c_void_p, ctypes.c_void_p, ctypes.c_void_p,
                ]
                library.libvlc_audio_set_callbacks.restype = None
                library.libvlc_audio_set_format.argtypes = [
                    ctypes.c_void_p, ctypes.c_char_p, ctypes.c_uint, ctypes.c_uint,
                ]
                library.libvlc_audio_set_format.restype = None
                library.libvlc_audio_set_callbacks(
                    backend.player, play, None, None, None, None, None
                )
                library.libvlc_audio_set_format(backend.player, b"S16N", 24000, 1)
                backend.load(source)
                backend.play()
                if not decoded.wait(10):
                    raise AssertionError(f"No decoded PCM from {name}")
            finally:
                backend.close()
            print(f"Decoded audible PCM from {name} with commercial candidate VLC.", flush=True)


if __name__ == "__main__":
    check()
