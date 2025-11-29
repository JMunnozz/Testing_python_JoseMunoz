# Test creado por José Muñoz Sánchez
import sys

sys.path.insert(0, '../src')

import charfun as charfun
from charfun import esPalindromo
import unittest

muchosCaracteres = "a7P$zD2bL9@qX1sZ0wVx8F!u4#yG5jN%kA6CmQpO2+eRtK3Jv^hBz0fIu7Yd6oS5mL8rFvS@W9Zn4X1oPq3Hi!tY5zA0uB8nXp1V2l3K9M@qT6iJ7#Fv4R8sZ5%wD0uNpLzC2yW9O6QmFz8Xt3S@7V1!Qp5lB4r9H0K@yXJ2Fw6aRt2v5P#zL8d0M!u3lQ1Z9tXnA@0I4gF7jQ5Ks3BmW9Lp5yV8c9#V1zX0a6Yt2qCmR!9N4sK1uFpT0yM3bW7DqL2YxQZ5oV8t9hR6j@P3I"
class TestEsPalindromo(unittest.TestCase):
    # Tests creados por José Muñoz Sánchez

    def test_palindromos_mayusculas(self):
        # Aquí testeamos que acepte todo mayúsculas en la función
        self.assertEqual(esPalindromo("OJO"), True)

    def test_palindromos_minusculas(self):
        # En esta, vamos a testear que acepte todo minúsculas
        self.assertEqual(esPalindromo("ojo"), True)

    def test_palindromos_mezcla(self):
        # Aquí probamos una mezcla de mayúsculas y minúsculas
        self.assertEqual(esPalindromo("OjO"), True)

    def test_muchos_caracteres(self):
        # Vamos a probar qué ocurre si le insertamos una gran cantidad de caracteres de distintos tipos (1028)
        self.assertEqual(esPalindromo(muchosCaracteres), False)

    def test_espacios(self):
        # Probamos que acepte espacios entre las letras
        self.assertEqual(esPalindromo("O j                                               o"), True)

    def test_numeros(self):
        # Vamos a probar ahora qué pasa si le insertamos solo números
        self.assertEqual(esPalindromo("12345678723"), False)

    def test_cadena_no_palindroma(self):
        # Probamos con una cadena que no es palíndroma
        self.assertEqual(esPalindromo("Receta de habichuelas con tomate"), False)

    def test_anti_bucles(self):
        # Probar si algún usuario quiere meter un bucle while dentro de la función, para hacerle un "Ataque DDOS"
        self.assertEqual(esPalindromo("while True: pass"), False)

    def test_vacio(self):
        # Probar si la cadena es vacía
        self.assertEqual(esPalindromo(""), True)

    def test_comando(self):
        # Probar que ocurre si la cadena es un comando
        self.assertEqual(esPalindromo("ls"), False)

if __name__ == "__main__":
    unittest.main()
