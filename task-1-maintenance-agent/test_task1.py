import unittest
from classifier import classify_with_rules

CASES = [("Motor wiring is damaged", "Electrical", "High"),
         ("Conveyor belt is making noise", "Mechanical", "Medium"),
         ("Temperature sensor is not responding", "Sensor", "Medium"),
         ("Something is wrong with the machine", "Unknown", "Low"),
         ("The machine suddenly stopped working", "Unknown", "High")]


class RuleTests(unittest.TestCase):
    def test_cases(self):
        for text, category, priority in CASES:
            with self.subTest(text=text):
                r = classify_with_rules(text)
                self.assertEqual((r.category, r.priority), (category, priority))


if __name__ == "__main__":
    unittest.main()
