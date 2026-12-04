import unittest


def lucky_number(n):
    while n >= 10:
        n = sum(int(d) for d in str(n))
    return n


class TestSid(unittest.TestCase):
    def test_digit_sum(self):
        self.assertEqual(sum(int(d) for d in str(1234)), 10)

    def test_lucky_number(self):
        self.assertEqual(lucky_number(1234), 1)

    def test_my_sid(self):
        MY_SID4 = 1297
        self.assertEqual(lucky_number(MY_SID4), 1)


if __name__ == "__main__":
    unittest.main()
