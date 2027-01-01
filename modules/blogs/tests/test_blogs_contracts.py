"""Check declared acceptance boundaries; host behavior requires separate validation."""
import sys
from pathlib import Path
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "catalogs/tests"))
from contract_support import declaration, contains, ordered


class ContractTest(unittest.TestCase):
    def test_publication_requires_approval(self):
        body = declaration(self, "blogs/enogrob/enogrob.zoat", "workflow", "blog_post_creation")
        ordered(self, body, "phase :discovery", "phase :planning", "phase :drafting",
                "phase :review", "phase :publication", "require :author_approval, :host_authorization, before: :publish")
        contains(self, body, "prohibit :unapproved_publication", "report :findings, :unverified_checks")

    def test_bound_blog_requires_source(self):
        body = declaration(self, "blogs/zoatworks/zoatworks.zoat", "workflow", "blogs_zoatworks")
        contains(self, body, "request :zoatworks_blog_source", "require :zoatworks_blog_source",
                 "before: :publish")

if __name__ == "__main__":
    unittest.main()
