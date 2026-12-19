import unittest

from solution import sign_text


class SignTextTest(unittest.TestCase):
    def test_no_i(self):
        self.assertEqual(sign_text("Ankara"), "ANKARA")

    def test_dotless_i(self):
        self.assertEqual(sign_text("Kadıköy"), "KADIKÖY")
        self.assertEqual(sign_text("ılgaz"), "ILGAZ")

    def test_strips_whitespace(self):
        self.assertEqual(sign_text("  Muğla\n"), "MUĞLA")

    def test_distance(self):
        self.assertEqual(sign_text("Bolu", 45), "BOLU 45")
        self.assertEqual(sign_text("Bolu", 0), "BOLU 0")

    def test_already_capitals(self):
        self.assertEqual(sign_text("ÇORUM"), "ÇORUM")
        self.assertEqual(sign_text("İZMİR"), "İZMİR")

    def test_dotted_i(self):
        self.assertEqual(sign_text("istanbul"), "İSTANBUL")
        self.assertEqual(sign_text("Şişli"), "ŞİŞLİ")

    def test_both_kinds(self):
        self.assertEqual(sign_text("Diyarbakır"), "DİYARBAKIR")


if __name__ == "__main__":
    unittest.main()
