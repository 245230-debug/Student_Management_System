import unittest
from grading import calculate_grade


class TestCalculateGrade(unittest.TestCase):
    # Thresholds: A>=90, B>=80, C>=70, D>=60, F<60

    def test_normal_values(self):
        self.assertEqual(calculate_grade(95), "A")
        self.assertEqual(calculate_grade(85), "B")
        self.assertEqual(calculate_grade(75), "C")
        self.assertEqual(calculate_grade(65), "D")
        self.assertEqual(calculate_grade(40), "F")

    def test_boundary_values(self):
        self.assertEqual(calculate_grade(100), "A")
        self.assertEqual(calculate_grade(90), "A")
        self.assertEqual(calculate_grade(89), "B")
        self.assertEqual(calculate_grade(80), "B")
        self.assertEqual(calculate_grade(79), "C")
        self.assertEqual(calculate_grade(70), "C")
        self.assertEqual(calculate_grade(69), "D")
        self.assertEqual(calculate_grade(60), "D")
        self.assertEqual(calculate_grade(59), "F")
        self.assertEqual(calculate_grade(0), "F")

    def test_invalid_range(self):
        with self.assertRaises(ValueError):
            calculate_grade(-1)
        with self.assertRaises(ValueError):
            calculate_grade(101)

    def test_invalid_type(self):
        with self.assertRaises(TypeError):
            calculate_grade("85")
        with self.assertRaises(TypeError):
            calculate_grade(None)


if __name__ == "__main__":
    unittest.main()