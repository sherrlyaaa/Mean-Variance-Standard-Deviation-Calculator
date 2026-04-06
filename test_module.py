import unittest
from mean_var_std import calculate

class TestCalculate(unittest.TestCase):

    def test_mean(self):
        result = calculate([0,1,2,3,4,5,6,7,8])
        self.assertEqual(result['mean'], [[3.0, 4.0, 5.0], [1.0, 4.0, 7.0], 4.0])

    def test_variance(self):
        result = calculate([0,1,2,3,4,5,6,7,8])
        self.assertEqual(result['variance'], [[6.0, 6.0, 6.0],
            [0.6666666666666666, 0.6666666666666666, 0.6666666666666666],
            6.666666666666667])

    def test_std(self):
        result = calculate([0,1,2,3,4,5,6,7,8])
        self.assertAlmostEqual(result['standard deviation'][2], 2.581988897471611)

    def test_max(self):
        result = calculate([0,1,2,3,4,5,6,7,8])
        self.assertEqual(result['max'], [[6,7,8], [2,5,8], 8])

    def test_min(self):
        result = calculate([0,1,2,3,4,5,6,7,8])
        self.assertEqual(result['min'], [[0,1,2], [0,3,6], 0])

    def test_sum(self):
        result = calculate([0,1,2,3,4,5,6,7,8])
        self.assertEqual(result['sum'], [[9,12,15], [3,12,21], 36])

    def test_error_kurang_dari_9(self):
        with self.assertRaises(ValueError) as ctx:
            calculate([1, 2, 3])
        self.assertEqual(str(ctx.exception), "Must contain nine numbers.")

if __name__ == '__main__':
    unittest.main()