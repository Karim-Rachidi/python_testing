from unittest import TestCase, main
import unittest
import dice

class DieTest(TestCase):
    def setUp(self):
        self.d6 = dice.Die(6)
        self.d8 = dice.Die(8)

    def test_creations(self):
        self.assertEqual(self.d6.sides, 6)
        self.assertIn(self.d6.value, range(1, 7))

    def test_add(self):
        self.assertIsInstance(self.d6+self.d8, int)

    def test_one_side(self):
        with self.assertRaises(ValueError):
            dice.Die(1)

    def test_repr_dice(self):
        self.assertIn(repr(dice.Die(3)), [str(num) for num in range(1, 4)])

class RollTest(TestCase):
    def setUp(self):
        self.hand1 = dice.Roll('1d2')
        self.hand3 = dice.Roll('3d6')

    def test_lower(self):
        self.assertGreaterEqual(int(self.hand3), 3)

    def test_upper(self):
        self.assertLessEqual(int(self.hand3), 18)

    def test_membership(self):
        test_die = dice.Die(2)
        test_die.value = self.hand1.results[0].value
        self.assertIn(test_die, self.hand1)

    def test_bad_description(self):
        with self.assertRaises(ValueError):
            dice.Roll('2b4')

    @unittest.expectedFailure
    def test_good_description(self):
        with self.assertRaises(ValueError):
            dice.Roll('2d4')
        
    def test_logging(self):
        with self.assertNoLogs():
            dice.Roll('2d4')

    def test_repr_roll(self):
        self.assertIn(repr(self.hand3), [str(num) for num in range(3, 19)])

    def test_add(self):
        self.assertIn(self.hand1 + self.hand3, [num for num in range(4, 21)])

    def test_radd(self):
        self.assertIn(4 + self.hand3, [num for num in range(7, 23)])

    def test_getitem(self):
        self.assertEqual(int(self.hand3), sum([self.hand3[num] for num in range(len(self.hand3.results))]))
        
    def test_bad_index(self):
        with self.assertRaises(IndexError):
            self.hand3[len(self.hand3.results)+ 1]


if __name__ == '__main__':
    main()