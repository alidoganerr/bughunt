import unittest

from solution import sort_words


class SortWordsTest(unittest.TestCase):
    def test_plain(self):
        self.assertEqual(sort_words(["masa", "kalem", "defter"]), ["defter", "kalem", "masa"])

    def test_turkish_letters(self):
        self.assertEqual(sort_words(["zeytin", "çay", "cam"]), ["cam", "çay", "zeytin"])
        self.assertEqual(sort_words(["şeker", "su", "tuz"]), ["su", "şeker", "tuz"])
        self.assertEqual(sort_words(["ılık", "iyi"]), ["ılık", "iyi"])

    def test_ignores_case(self):
        self.assertEqual(sort_words(["Elma", "armut", "Çilek"]), ["armut", "Çilek", "Elma"])

    def test_outside_the_alphabet(self):
        self.assertEqual(sort_words(["x", "z", "1", "a"]), ["a", "z", "1", "x"])
        self.assertEqual(sort_words(["ab", "a"]), ["a", "ab"])

    def test_does_not_change_input(self):
        words = ["b", "a"]
        sort_words(words)
        self.assertEqual(words, ["b", "a"])

    def test_capital_dotless_i(self):
        self.assertEqual(sort_words(["iğne", "Irmak", "ılık"]), ["ılık", "Irmak", "iğne"])

    def test_capital_dotted_i(self):
        self.assertEqual(sort_words(["izmir", "İstanbul"]), ["İstanbul", "izmir"])

    def test_stable(self):
        self.assertEqual(sort_words(["İnci", "inci"]), ["İnci", "inci"])


if __name__ == "__main__":
    unittest.main()
