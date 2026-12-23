import unittest
from pid import PID


class TestPID(unittest.TestCase):
    def test_proporsional(self):
        self.assertAlmostEqual(PID(kp=2.0).compute(10.0, 4.0, 0.1), 12.0)

    def test_output_dibatasi(self):
        self.assertEqual(PID(kp=100.0).compute(10.0, 0.0, 0.1), 100.0)


if __name__ == "__main__":
    unittest.main()
