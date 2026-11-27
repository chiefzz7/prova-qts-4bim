# ==============================================================================
# PROVA PRATICA DE QTS (4 BIMESTRE): DESENVOLVIMENTO GUIADO POR TESTES (TDD)
#
# Ciclo 1: Escreva primeiro os testes para as regras base de dias de atraso
#          (Fase Red), implemente a funcao em app/biblioteca/emprestimo.py
#          (Fase Green) e refatore com constantes (Fase Refactor).
#
# Ciclo 2: Adicione os novos testes para os descontos por perfil_leitor e
#          teto maximo de 60.0 reais (Fase Novo Red), implemente a regra
#          (Fase Novo Green) e refatore com dicionario (Fase Novo Refactor).
# ==============================================================================

from app.biblioteca.emprestimo import calcular_multa_atraso

def test_devolucao_em_dia_ou_entrada_invalida():
    resultado = calcular_multa_atraso(dias_atraso=0)
    assert resultado == 0

def test_atraso_leve():
    resultado = calcular_multa_atraso(dias_atraso=1)
    assert resultado == 1.50

def test_atraso_sete_dias():
    resultado = calcular_multa_atraso(dias_atraso=7)
    assert resultado == 10.5

def test_atraso_prolongado():
    resultado = calcular_multa_atraso(dias_atraso=8)
    assert resultado == 29.0

def test_desconto_cinquenta_professor():
    resultado = calcular_multa_atraso(dias_atraso=8, perfil_leitor="professor")
    assert resultado == 14.5

def test_desconto_vinte_funcionario():
    resultado = calcular_multa_atraso(dias_atraso=8, perfil_leitor="funcionario")
    assert resultado == 23.200000000000003

