import unittest

def soma(n1: int, n2: int) -> int:
    return n1 + n2

class SomaTest(unittest.TestCase):

    def test_soma_simples(self):
        resultado = soma(5, 5)
        self.assertEqual(resultado, 10)