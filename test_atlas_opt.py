import unittest
from atlas_opt import combined_capability

class TestCombined(unittest.TestCase):
    def test_capability(self):
        self.assertEqual(combined_capability(), 'ok')
