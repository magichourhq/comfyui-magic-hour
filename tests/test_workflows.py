"""Validate shipped graphs without loading ComfyUI, making requests, or spending credits."""
import json
import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT.parent))
NODES = __import__(ROOT.name, fromlist=['NODE_CLASS_MAPPINGS']).NODE_CLASS_MAPPINGS


class WorkflowExamples(unittest.TestCase):
    def test_reciprocal_typed_links_and_disabled_paid_nodes(self):
        for path in sorted((ROOT / 'examples').glob('*.json')):
            with self.subTest(workflow=path.name):
                graph = json.loads(path.read_text())
                nodes = {n['id']: n for n in graph['nodes']}
                self.assertEqual(len(nodes), len(graph['nodes']))
                self.assertEqual(graph['version'], 1)
                for link in graph['links']:
                    link_id, src, src_slot, dst, dst_slot, kind = (
                        link[k] for k in ('id', 'origin_id', 'origin_slot', 'target_id', 'target_slot', 'type')
                    )
                    output = nodes[src]['outputs'][src_slot]
                    target = nodes[dst]['inputs'][dst_slot]
                    self.assertIn(link_id, output['links'])
                    self.assertEqual(target['link'], link_id)
                    self.assertEqual(output['type'], kind)
                    self.assertEqual(target['type'], kind)
                paid = [n for n in nodes.values() if n['type'].startswith('MagicHour')]
                self.assertEqual(len(paid), 0 if path.stem == 'no-cost-preview' else 1)
                for node in paid:
                    self.assertEqual(node['mode'], 2, 'Never: opening/queuing cannot spend credits')
                    cls = NODES[node['type']]
                    required = cls.INPUT_TYPES()['required']
                    connected = {i['name']: i for i in node['inputs']}
                    widgets = []
                    for name, decl in required.items():
                        kind = decl[0]
                        if isinstance(kind, str) and kind in ('IMAGE', 'VIDEO', 'AUDIO'):
                            self.assertEqual(connected[name]['type'], kind)
                            self.assertIsNotNone(connected[name]['link'])
                        else:
                            widgets.append(decl)
                    self.assertEqual(len(widgets), len(node['widgets_values']))
                    for decl, value in zip(widgets, node['widgets_values']):
                        kind = decl[0]
                        if isinstance(kind, list):
                            self.assertIn(value, kind)
                        elif kind in ('FLOAT', 'INT'):
                            self.assertGreaterEqual(value, decl[1]['min'])
                            self.assertLessEqual(value, decl[1]['max'])
                    self.assertEqual([o['type'] for o in node['outputs']], list(cls.RETURN_TYPES))

    def test_sample_artwork_and_preview_are_local(self):
        from PIL import Image
        with Image.open(ROOT / 'examples/inputs/product-card.png') as image:
            self.assertEqual(image.size, (960, 640))
        graph = json.loads((ROOT / 'examples/no-cost-preview.json').read_text())
        self.assertEqual({n['type'] for n in graph['nodes']}, {'LoadImage', 'PreviewImage'})
        self.assertEqual(graph['nodes'][0]['widgets_values'], ['product-card.png'])
        self.assertEqual(graph['nodes'][1]['inputs'][0]['link'], 1)


if __name__ == '__main__':
    unittest.main()
