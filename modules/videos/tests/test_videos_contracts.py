"""Check declared acceptance boundaries; host behavior requires separate validation."""
import sys
from pathlib import Path
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "catalogs/tests"))
from contract_support import declaration, contains, ordered


class ContractTest(unittest.TestCase):
    def test_transcript_evidence_is_scoped(self):
        body = declaration(self, "videos/youtube/youtube.zoat", "rag", "youtube_transcripts")
        contains(self, body, ":timestamp", ":language", ":caption_type", "require :authorized_access")
        body = declaration(self, "videos/youtube/youtube.zoat", "agent", "transcript_researcher")
        contains(self, body, "require :authorized_host_access, :observed_tool_result",
                 "prohibit :invented_transcripts, :unsupported_attribution")

if __name__ == "__main__":
    unittest.main()
