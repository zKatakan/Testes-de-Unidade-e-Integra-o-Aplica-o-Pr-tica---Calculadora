
import unittest
from src.calculadora import Calculadora
import math

class TestCalculadoraUnidade(unittest.TestCase):
    # 3.1 Entrada e Saida
    def test_entrada_saida_soma(self):
        calc = Calculadora()
        resultado = calc.somar(5, 3)
        self.assertEqual(resultado, 8)
        self.assertEqual(calc.obter_ultimo_resultado(), 8)

    def test_entrada_saida_subtrair_multiplicar_dividir(self):
        calc = Calculadora()
        self.assertEqual(calc.subtrair(10, 7), 3)
        self.assertEqual(calc.multiplicar(6, 7), 42)
        self.assertAlmostEqual(calc.dividir(22, 7), 22/7)

    # Extra: potencia
    def test_entrada_saida_potencia(self):
        calc = Calculadora()
        self.assertEqual(calc.potencia(2, 3), 8)
        self.assertEqual(calc.obter_ultimo_resultado(), 8)

    # 3.2 Tipagem
    def test_tipagem_invalida(self):
        calc = Calculadora()
        with self.assertRaises(TypeError):
            calc.somar("5", 3)
        with self.assertRaises(TypeError):
            calc.dividir(10, None)

    # Extra tipagem: potencia e multiplicar
    def test_tipagem_invalida_todas_operacoes(self):
        calc = Calculadora()
        for fn in (calc.subtrair, calc.multiplicar, calc.potencia):
            with self.assertRaises(TypeError):
                fn(1, "x")

    # 3.3 Consistencia
    def test_consistencia_historico(self):
        calc = Calculadora()
        calc.somar(2, 3)
        calc.multiplicar(4, 5)
        self.assertEqual(len(calc.historico), 2)
        self.assertIn("2 + 3 = 5", calc.historico)
        self.assertIn("4 * 5 = 20", calc.historico)

    # Extra: ultimo resultado sempre atualizado
    def test_consistencia_ultimo_resultado(self):
        calc = Calculadora()
        calc.somar(1, 1)
        self.assertEqual(calc.obter_ultimo_resultado(), 2)
        calc.subtrair(10, 3)
        self.assertEqual(calc.obter_ultimo_resultado(), 7)

    # 3.4 Inicializacao
    def test_inicializacao(self):
        calc = Calculadora()
        self.assertEqual(calc.resultado, 0)
        self.assertEqual(len(calc.historico), 0)

    # Extra: limpar historico não altera resultado atual
    def test_inicializacao_limpar_nao_reseta_resultado(self):
        calc = Calculadora()
        calc.somar(3, 4)
        calc.limpar_historico()
        self.assertEqual(calc.obter_ultimo_resultado(), 7)

    # 3.5 Modificacao de Dados
    def test_modificacao_historico(self):
        calc = Calculadora()
        calc.somar(1, 1)
        self.assertEqual(len(calc.historico), 1)
        calc.limpar_historico()
        self.assertEqual(len(calc.historico), 0)

    # Extra: historico guarda strings legiveis
    def test_modificacao_historico_formatacao(self):
        calc = Calculadora()
        calc.dividir(9, 3)
        self.assertTrue(any("9 / 3 = 3.0" in h for h in calc.historico))

    # 3.6 Limite Inferior
    def test_limite_inferior(self):
        calc = Calculadora()
        resultado = calc.somar(0, 5)
        self.assertEqual(resultado, 5)
        resultado = calc.multiplicar(-1e-10, 2)
        self.assertEqual(resultado, -2e-10)

    # Extra: numeros negativos grandes
    def test_limite_inferior_negativos(self):
        calc = Calculadora()
        self.assertEqual(calc.subtrair(-1_000_000, -1), -999_999)

    # 3.7 Limite Superior
    def test_limite_superior(self):
        calc = Calculadora()
        self.assertEqual(calc.somar(1e10, 1e10), 2e10)

    # Extra: perto do limite de float (usar inf e isfinite)
    def test_limite_superior_float(self):
        calc = Calculadora()
        grande = 1e308
        r = calc.multiplicar(grande, 10.0)
        self.assertTrue(math.isinf(r) or r > 0)

    # 3.8 Fora do Intervalo
    def test_divisao_por_zero(self):
        calc = Calculadora()
        with self.assertRaises(ValueError):
            calc.dividir(10, 0)

    # Extra: expoente nao numerico
    def test_potencia_valor_invalido(self):
        calc = Calculadora()
        with self.assertRaises(TypeError):
            calc.potencia(2, "3")

    # 3.9 Fluxos de Controle
    def test_fluxos_divisao(self):
        calc = Calculadora()
        self.assertEqual(calc.dividir(10, 2), 5)
        with self.assertRaises(ValueError):
            calc.dividir(10, 0)

    # Extra: fluxo combinando caminhos de sucesso e erro
    def test_fluxos_operacoes_mistas(self):
        calc = Calculadora()
        self.assertEqual(calc.somar(1, 2), 3)
        with self.assertRaises(TypeError):
            calc.multiplicar(3, None)
        self.assertEqual(calc.subtrair(10, 5), 5)

    # 3.10 Mensagens de Erro
    def test_mensagens_erro(self):
        calc = Calculadora()
        try:
            calc.dividir(5, 0)
        except ValueError as e:
            self.assertEqual(str(e), "Divisao por zero nao permitida")

    # Extra: mensagem de tipagem
    def test_mensagens_erro_tipagem(self):
        calc = Calculadora()
        for fn in (calc.somar, calc.subtrair, calc.multiplicar, calc.dividir, calc.potencia):
            with self.assertRaises(TypeError) as cm:
                fn("a", 1)
            self.assertEqual(str(cm.exception), "Argumentos devem ser numeros")

if __name__ == '__main__':
    unittest.main(verbosity=2)
