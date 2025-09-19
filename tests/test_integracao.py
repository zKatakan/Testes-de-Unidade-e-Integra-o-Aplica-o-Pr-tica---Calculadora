
import unittest
from src.calculadora import Calculadora

class TestCalculadoraIntegracao(unittest.TestCase):
    # 4.1 Operacoes Sequenciais
    def test_operacoes_sequenciais(self):
        calc = Calculadora()
        calc.somar(2, 3)
        resultado1 = calc.obter_ultimo_resultado()
        calc.multiplicar(resultado1, 4)
        resultado2 = calc.obter_ultimo_resultado()
        calc.dividir(resultado2, 2)
        resultado_final = calc.obter_ultimo_resultado()
        self.assertEqual(resultado_final, 10)
        self.assertEqual(len(calc.historico), 3)

    # 4.2 Interface entre Metodos
    def test_integracao_historico_resultado(self):
        calc = Calculadora()
        calc.potencia(2, 3)
        calc.somar(calc.obter_ultimo_resultado(), 2)
        self.assertEqual(calc.obter_ultimo_resultado(), 10)
        self.assertEqual(len(calc.historico), 2)
        self.assertIn("2 ^ 3 = 8", calc.historico)
        self.assertIn("8 + 2 = 10", calc.historico)

    # Extra: corrente de operacoes com limpeza parcial do historico
    def test_integracao_limpeza_historico_no_meio(self):
        calc = Calculadora()
        calc.somar(10, 5)           # 15
        calc.multiplicar( calc.obter_ultimo_resultado(), 2 )  # 30
        calc.limpar_historico()     # limpa mas mantém resultado
        calc.subtrair( calc.obter_ultimo_resultado(), 10 )    # 20
        self.assertEqual(calc.obter_ultimo_resultado(), 20)
        self.assertEqual(len(calc.historico), 1)  # apenas a última operação após limpeza

if __name__ == '__main__':
    unittest.main(verbosity=2)
