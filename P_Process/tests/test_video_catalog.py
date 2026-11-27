from pathlib import Path
import json,shutil,tempfile,unittest
from P_Process.validation.video_catalog import validate_video_catalog
ROOT=Path(__file__).resolve().parents[2]
class VideoCatalogTest(unittest.TestCase):
    def test_canonical_catalog_and_bilingual_targets(self):
        self.assertEqual([],validate_video_catalog(ROOT))
    def test_rejects_duplicate_id_unsafe_asset_and_missing_translation(self):
        with tempfile.TemporaryDirectory() as temp:
            root=Path(temp);(root/'D_Data/platform/media').mkdir(parents=True)
            data=json.loads((ROOT/'D_Data/platform/media/videos.json').read_text(encoding='utf-8'))
            data['videos']=data['videos'][:1]*2
            data['videos'][0]['thumbnail_local']='../../outside.jpg'
            (root/'D_Data/platform/media/videos.json').write_text(json.dumps(data),encoding='utf-8')
            errors=validate_video_catalog(root)
            self.assertTrue(any('duplicate' in e for e in errors))
            self.assertTrue(any('thumbnail' in e for e in errors))
            self.assertTrue(any('article target' in e for e in errors))
    def test_imported_scripts_are_complete(self):
        mapping=json.loads((ROOT/'D_Data/knowledge/specs/2026-11-27-video-catalog/script-map.json').read_text(encoding='utf-8'))
        for m in mapping['matches']:
            for lang in ('vi','en'):
                # Source can be unavailable on CI; all canonical pairs are checked by the gate.
                source=Path(m['scripts'][lang]['path'])
                if not source.is_file():continue
                body=source.read_text(encoding='utf-8-sig').strip().split('\n',1)[1].strip()
                target=ROOT/(f'D_Data/content/posts/2026-11-27-{m["episode_slug"]}.md' if lang=='vi' else f'D_Data/content/english/{m["episode_slug"]}.md')
                self.assertTrue(target.read_text(encoding='utf-8').endswith(body+'\n'))
if __name__=='__main__':unittest.main()
