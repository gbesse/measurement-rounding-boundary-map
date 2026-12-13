import unittest
from measurement_rounding_boundary_map import run
fixture = {'lower': '0', 'upper': '1', 'display_unit': '0.1', 'samples': ['1.04', '0.23']}
class DomainTests(unittest.TestCase):
    def test_domain_result(self):
        self.assertEqual(run(fixture), {'changes': [{'index': 0, 'rounded': '1.0', 'raw_accepts': False, 'display_accepts': True}]})
    def test_boundary(self):
        self.assertEqual(run({'lower': '0', 'upper': '1', 'display_unit': '0.1', 'samples': []}), {'changes': []})
