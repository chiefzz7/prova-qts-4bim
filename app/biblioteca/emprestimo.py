LIMITE_ATRASO_LEVE = 7
VALOR_DIARIA_LEVE = 1.50
VALOR_DIARIA_GRAVE = 3.0
TAXA_FIXA_GRAVE = 5.0

def calcular_multa_atraso(dias_atraso: int, perfil_leitor: str = "aluno") -> float:
    if dias_atraso <= 0:
        return 0.0

    if dias_atraso <= LIMITE_ATRASO_LEVE:
        return dias_atraso * VALOR_DIARIA_LEVE

    return (dias_atraso * VALOR_DIARIA_GRAVE) + TAXA_FIXA_GRAVE

    