import json
import os
import re
from pathlib import Path
import tempfile
import unittest


ROOT = Path(__file__).resolve().parents[2]


class BlogBuildTest(unittest.TestCase):
    def test_build_site_produces_a_real_jekyll_artifact(self) -> None:
        from P_Process.build.build_site import build_site

        os.environ.setdefault("BUNDLE_PATH", r"C:\tmp\blog-jekyll-bundle")
        with tempfile.TemporaryDirectory() as raw:
            destination = Path(raw) / "site"
            report = build_site(ROOT, destination)
            self.assertTrue(report.ok)
            self.assertGreater(report.staged_files, 100)
            self.assertTrue((destination / "index.html").is_file())
            self.assertTrue((destination / "writing/index.html").is_file())
            self.assertTrue((destination / "writing/khoang-cach/index.html").is_file())
            media = (destination / "media/index.html").read_text(encoding="utf-8")
            catalog = json.loads((ROOT / "D_Data/platform/media/videos.json").read_text(encoding="utf-8"))
            published = sorted(
                (video for video in catalog["videos"] if video["catalog_status"] == "published"),
                key=lambda video: video["observed_order"],
            )
            self.assertEqual(len(published), media.count('class="video-card"'))
            self.assertEqual(
                [video["youtube_id"] for video in published],
                re.findall(r'<article class="video-card" data-video-id="([A-Za-z0-9_-]+)"', media),
            )
            self.assertEqual(sum(bool(video.get("article_slug")) for video in published), media.count('class="read-link"'))
            self.assertNotIn('http-equiv="refresh"', media)
            self.assertNotIn('<iframe', media)
            bilingual = (destination / 'writing/llm-quan-nuoc/index.html').read_text(encoding='utf-8')
            self.assertIn('IF AN LLM RAN A COFFEE SHOP', bilingual)
            self.assertIn('NẾU MỘT LLM MỞ QUÁN NƯỚC', bilingual)
            for index in range(1, 5):
                self.assertTrue((destination / f"canvas/D_Data/media/assets/images/youtube-playlists/playlist-{index:02}.jpg").is_file())
            writing_home = (destination / "writing/index.html").read_text(encoding="utf-8")
            self.assertNotIn("home-listening-room", writing_home)
            self.assertNotIn("playlist-link", writing_home)
            from P_Process.validation.writing_artifact import validate_writing_images
            self.assertEqual([], validate_writing_images(destination))
            registry = (destination / "writing/assets/js/post-registry.js").read_text(encoding="utf-8")
            self.assertIn(
                "/writing/assets/images/doi-song-de-danh/doi-song-de-danh-hero.png",
                registry,
            )


if __name__ == "__main__":
    unittest.main()
