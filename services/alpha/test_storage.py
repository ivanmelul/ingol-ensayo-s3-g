import unittest
from storage import save

class T(unittest.TestCase):
    def test_save(self):
        self.assertEqual(save({}, "a", 1), {"a": 1})

if __name__ == "__main__":
    unittest.main()
