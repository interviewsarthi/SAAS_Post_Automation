"""14 Dec 2026: gemini-3.1-flash-tts-preview shuts down 18 Dec. The GA gemini-3.8-flash-tts reads every word of the
text aloud (a direction written in front of the text was spoken in tests), so the direction must go in its own
style field and the text must be only the narration."""
import base64
import os
import pathlib
import struct
import tempfile
import unittest
from unittest.mock import patch

from agent.render import tts


def wav_bytes(seconds=1.0, rate=24000):
    frames = b"".join(struct.pack("<h", int(8000 * ((i // 40) % 2 * 2 - 1))) for i in range(int(rate * seconds)))
    header = b"RIFF" + struct.pack("<I", 36 + len(frames)) + b"WAVEfmt " + struct.pack("<IHHIIHH", 16, 1, 1, rate, rate * 2, 2, 16)
    return header + b"data" + struct.pack("<I", len(frames)) + frames


class FakeResponse:
    status_code = 200
    text = ""

    def __init__(self, data):
        self._data = data

    def json(self):
        return {"status": "completed", "steps": [{"type": "model_output", "content": [
            {"type": "audio", "mime_type": "audio/wav", "data": base64.b64encode(self._data).decode()}]}]}


class GaVoiceTest(unittest.TestCase):
    def test_style_is_sent_apart_from_the_spoken_text(self):
        sent = {}

        def fake_post(url, json=None, **kw):
            sent.update(url=url, body=json, headers=kw.get("headers"))
            return FakeResponse(wav_bytes())

        ga = {"voices": {"gemini_model": "gemini-3.8-flash-tts", "gemini_voice": "Achird"}}
        with tempfile.TemporaryDirectory() as tmp, patch.dict(os.environ, {"GEMINI_API_KEY": "test-key"}), \
                patch.object(tts, "brand", lambda: ga), patch.object(tts, "PACE", 0), \
                patch.object(tts.requests, "post", fake_post):
            out = tts._gemini_once("Practise tonight, walk in ready.", pathlib.Path(tmp) / "v.mp3", "english")
            self.assertTrue(out.exists() and out.stat().st_size > 1000)
        self.assertTrue(sent["url"].endswith("/v1beta/interactions"))
        part = sent["body"]["input"][0]["content"][0]
        self.assertEqual(part["text"], "Practise tonight, walk in ready.")
        style = part["annotations"][0]["style"]
        self.assertEqual(part["annotations"][0]["type"], "speech_metadata")
        self.assertNotIn("Read the following", style)
        self.assertNotIn("Text:", style)
        self.assertIn("warm", style)
        self.assertEqual(sent["body"]["generation_config"]["speech_config"][0]["voice"], "Achird")
        self.assertEqual(sent["headers"]["x-goog-api-key"], "test-key")

    def test_every_direction_becomes_a_style(self):
        for language in tts.DIRECTIONS:
            style = tts.speech_style(language)
            self.assertTrue(style and not style.startswith("Read") and not style.endswith("Text:"), (language, style))

    def test_an_error_reply_raises_so_the_next_engine_is_tried(self):
        class Bad:
            status_code = 404
            text = '{"error": {"message": "model not found"}}'

        ga = {"voices": {"gemini_model": "gemini-3.8-flash-tts", "gemini_voice": "Achird"}}
        with patch.dict(os.environ, {"GEMINI_API_KEY": "test-key"}), patch.object(tts, "brand", lambda: ga), \
                patch.object(tts, "PACE", 0), patch.object(tts.requests, "post", lambda *a, **k: Bad()):
            with self.assertRaises(tts.TTSError):
                tts._gemini_once("Hello.", pathlib.Path("/tmp/never-written.mp3"), "english")


if __name__ == "__main__":
    unittest.main()
