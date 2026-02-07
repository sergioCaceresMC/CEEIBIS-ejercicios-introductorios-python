import unittest

from src.ejercicios.ejercicio_01 import ejercicio_1
from src.ejercicios.ejercicio_02 import ejercicio_2
from src.ejercicios.ejercicio_03 import ejercicio_3
from src.ejercicios.ejercicio_04 import ejercicio_4
from src.ejercicios.ejercicio_05 import ejercicio_5
from src.ejercicios.ejercicio_06 import evaluar_intento
from src.ejercicios.ejercicio_07 import ejercicio_7
from src.ejercicios.ejercicio_08 import ejercicio_8
from src.ejercicios.ejercicio_09 import ejercicio_9
from src.ejercicios.ejercicio_10 import ejercicio_10
from src.ejercicios.ejercicio_11 import ejercicio_11

class TestEjercicios(unittest.TestCase):

    # ---------- ejercicio_2 ----------
    def test_01_ejercicio_2_basico(self):
        nums = [2, 7, 11, 15]
        objetivo = 9
        resultado = ejercicio_2(nums, objetivo)
        self.assertEqual(sorted(resultado), [0, 1])

    def test_02_ejercicio_2_otro_caso(self):
        nums = [3, 2, 4]
        objetivo = 6
        self.assertEqual(sorted(ejercicio_2(nums, objetivo)), [1, 2])

    # ---------- ejercicio_3 ----------
    def test_03_ejercicio_3_palindromo(self):
        self.assertTrue(ejercicio_3(121))

    def test_04_ejercicio_3_no_palindromo(self):
        self.assertFalse(ejercicio_3(123))

    def test_05_ejercicio_3_negativo(self):
        self.assertFalse(ejercicio_3(-121))

    # ---------- ejercicio_4 ----------
    def test_06_ejercicio_4_resumen_ventas(self):
        ventas = [
            {"equipo": "Monitor", "categoria": "UCI", "precio": 1000},
            {"equipo": "Bomba", "categoria": "UCI", "precio": 500},
            {"equipo": "Monitor", "categoria": "UCI", "precio": 1000},
            {"equipo": "ECG", "categoria": "Diagnóstico", "precio": 800}
        ]

        resultado = ejercicio_4(ventas)

        self.assertEqual(resultado["UCI"]["dinero_total_categoria"], 2500)
        self.assertCountEqual(resultado["UCI"]["productos"], ["Monitor", "Bomba"])
        self.assertEqual(resultado["Diagnóstico"]["productos"], ["ECG"])

    # ---------- ejercicio_5 ----------
    def test_07_ejercicio_5_lecturas_validas(self):
        lecturas = [60, 80, 120, 250, -5, 90]
        resultado = ejercicio_5(lecturas)

        self.assertAlmostEqual(resultado["promedio"], (60 + 80 + 120 + 90) / 4)
        self.assertEqual(resultado["max_bpm"], 120)
        self.assertEqual(resultado["conteo_taquicardia"], 1)

    def test_08_ejercicio_5_sin_lecturas_validas(self):
        lecturas = [-10, 0, 20, 250]
        resultado = ejercicio_5(lecturas)

        self.assertEqual(resultado["promedio"], 0)
        self.assertEqual(resultado["max_bpm"], 0)
        self.assertEqual(resultado["conteo_taquicardia"], 0)

    # ---------- ejercicio_6 ----------
    def test_09_ejercicio_6_acierto(self):
        self.assertEqual(evaluar_intento(10, 10), "felicidades")

    def test_10_ejercicio_6_numero_mayor(self):
        self.assertEqual(evaluar_intento(15, 10), "el número es mayor")

    def test_11_ejercicio_6_numero_menor(self):
        self.assertEqual(evaluar_intento(5, 10), "el número es menor")

    # ---------- ejercicio_7 ----------
    def test_12_ejercicio_7_calcificaciones(self):
        imagen = [
            [10, 20, 30, 40, 50],
            [15, 85, 20, 10, 5],
            [20, 30, 90, 10, 20],
            [10, 10, 10, 10, 10],
            [50, 50, 82, 10, 10]
        ]

        resultado = ejercicio_7(imagen)
        esperado = [(1, 1), (2, 2), (4, 2)]

        self.assertCountEqual(resultado, esperado)

    # ---------- ejercicio_8 ----------
    def test_13_ejercicio_8_presiones_anormales(self):
        presiones = [120, 145, 118, 85, 92, 150]
        resultado = ejercicio_8(presiones)

        self.assertEqual(resultado, [145, 85, 150])

    def test_14_ejercicio_8_todas_normales(self):
        presiones = [100, 120, 130]
        self.assertEqual(ejercicio_8(presiones), [])

    # ---------- ejercicio_9 ----------
    def test_15_ejercicio_9_mutaciones(self):
        s1 = ["A", "T", "C", "G", "T"]
        s2 = ["A", "G", "C", "G", "A"]
        self.assertEqual(ejercicio_9(s1, s2), 2)

    def test_16_ejercicio_9_sin_mutaciones(self):
        s = ["A", "C", "G"]
        self.assertEqual(ejercicio_9(s, s), 0)

    # ---------- ejercicio_10 ----------
    def test_17_ejercicio_10_reactivos_caducados(self):
        inventario = {
            "Reactivo A": 2024,
            "Reactivo B": 2028,
            "Reactivo C": 2022
        }
        año_actual = 2026

        resultado = ejercicio_10(inventario, año_actual)

        self.assertCountEqual(resultado, ["Reactivo A", "Reactivo C"])
    
    # ---------- ejercicio_11 ----------
    def test_18_ejercicio_11_donantes(self):
        donantes = [
            {"nombre": "Ana", "sangre": "A+"},
            {"nombre": "Luis", "sangre": "O-"},
            {"nombre": "Bea", "sangre": "A+"}
        ]

        resultado = ejercicio_11(donantes)

        self.assertEqual(resultado["A+"], ["Ana", "Bea"])
        self.assertEqual(resultado["O-"], ["Luis"])


if __name__ == "__main__":
    unittest.main()
