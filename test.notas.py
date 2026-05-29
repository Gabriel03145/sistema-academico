import unittest
#importa as funções para testar
from gerenciador_notas import calcular_media, verificar_aprovacao

class TestNotasAcademicas(unittest.TestCase):
     #TESTS PARA A FUNÇÃO: calcular_media

    def test_calcular_media_cenario_normal(self):
        '''testa o calculo da média com notas padrão de um estudante'''
        notas = [8.5, 7.0, 9.0]
        # o resultado esperado de (8.5 + 7.0 + 9.0) / 3 = 8.17
        self.assertEqual(calcular_media(notas), 8.17)

    def test_calcular_media_caso_extremo_lista_vazia(self):
        #testa caso extremo ao não há nenhuma nota cadastrada do aluno
        notas_vazia = []
        #o sistema deve retornar 0.0 de forma segura sem travar com divisão por zero
        self.assertEqual(calcular_media(notas_vazia), 0.0)

    def test_calcular_media_todas_notas_zero(self):
        #testar quando todas as notas são 0.0
        notas_zero = [0.0, 0.0, 0.0]
        self.assertEqual(calcular_media(notas_zero), 0.0)

    #TESTS PARA FUNÇÃO: verificar_aprovacao

    def test_verificar_aprovacao_nota_alta(self):
        #testa se aluno com nota média acima de 7.0 é aprovado
        self.assertEqual(verificar_aprovacao(8.5), 'aprovado')

    def test_verificar_aprovacao_caso_extremo_exatamente_na_media(self):
        #o aluno deve ser aprovado, pois requisito é maior ou igual a 7.0
        self.assertEqual(verificar_aprovacao(7.0), 'aprovado')

    def test_verificar_reprovacao(self):
        #testa se aluno abaixo da média é reprovado
        self.assertEqual(verificar_aprovacao(6.9), 'reprovado')

    def test_estabilidade_aprovacao_corte_zero(self):
        #testa a estabilidade ao configurar a váriavel de média mínima com o valor absoluto 0
        #se a nota de corte for 0.0, qualquer aluno com nota >= 0 deve ser aprovado
        self.assertEqual(verificar_aprovacao(5.0, media_minima=0.0), 'aprovado')
        self.assertEqual(verificar_aprovacao(0.0, media_minima=0.0), 'aprovado')

if __name__ == '__main__':
    unittest.main()