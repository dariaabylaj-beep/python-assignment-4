import unittest
from analytics.analyser import GpaAnalyser

class TestAnalyser(unittest.TestCase):
    def setUp(self):
        self.sample = [
            {"GPA": "3.8", "country": "USA"},
            {"GPA": "2.5", "country": "India"},
            {"GPA": "3.9", "country": "USA"},
            {"GPA": "1.8", "country": "Canada"},
            {"GPA": "3.5", "country": "India"}
        ]

    def test_result_is_not_empty(self):
        a = GpaAnalyser(self.sample)
        a.analyse()
        self.assertNotEqual(a.result, {})

    def test_total_students(self):
        a = GpaAnalyser(self.sample)
        a.analyse()
        self.assertEqual(a.result["total_students"], 5)

    def test_result_has_required_keys(self):
        a = GpaAnalyser(self.sample)
        a.analyse()
        self.assertIn("average_gpa", a.result)
        self.assertIn("max_gpa", a.result)
        self.assertIn("min_gpa", a.result)
        self.assertIn("high_performers", a.result)

    def test_analyse_twice(self):
        a = GpaAnalyser(self.sample)
        a.analyse()
        result1 = a.result.copy()
        a.analyse()
        self.assertEqual(a.result, result1)

if __name__ == "__main__":
    unittest.main()