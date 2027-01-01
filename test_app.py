import unittest
from app import calculer_total


class TestTotal(unittest.TestCase):
    def test_remise(self):
        self.assertEqual(calculer_total(100, 10), 80.0)

    def test_sans_remise(self):
        self.assertEqual(calculer_total(100, 0), 100.0)

    def test_remise_totale(self):
        self.assertEqual(calculer_total(100, 100), 0.0)

    def test_remise_invalide(self):
        with self.assertRaises(ValueError):
            calculer_total(100, 120)

    def test_autre_montant(self):
        self.assertEqual(calculer_total(250, 10), 225.0)


if __name__ == "__main__":
    unittest.main()
