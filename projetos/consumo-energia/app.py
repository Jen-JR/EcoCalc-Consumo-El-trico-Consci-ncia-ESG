

import os

# CONSTANTES (E escala ESG)
VALOR_KWH_BR = 0.75  # Preço médio por kWh no Brasil
CO2_POR_KWH = 0.089  # kg de CO2 (Matriz Brasileira)
AGUA_LITROS_KWH = 15 # Estimativa de evaporação/uso em hidrelétricas
DIAS_MES = 30

def limpar_tela():
    os.system('cls' if os.name == 'nt' else 'clear')

def obter_potencia():
    """Tratamento de exceções."""
    aparelhos_comuns = {
        "1": ("Geladeira", 150),
        "2": ("Ar-condicionado", 1500),
        "3": ("Chuveiro Elétrico", 5500),
        "4": ("Notebook", 65),
        "5": ("Lâmpada LED", 10)
    }
    
    while True:
        print("\n SELECIONE OU DIGITE O APARELHO ")
        for k, v in aparelhos_comuns.items():
            print(f"{k}. {v[0]} (Média: {v[1]}W)")
        print("0. Outro (Digitar manualmente)")
        
        opcao = input("\nEscolha: ")
        
        if opcao in aparelhos_comuns:
            return aparelhos_comuns[opcao]
        elif opcao == "0":
            nome = input("Nome do aparelho: ")
            while True:
                try:
                    p = float(input(f"Potência de '{nome}' em Watts: "))
                    if 0 < p <= 10000: # Validação de valor absurdo
                        return nome, p
                    print("Valor fora do comum (0-10000W). Verifique a etiqueta do aparelho.")
                except ValueError:
                    print("Erro: Digite apenas números para a potência.")
        else:
            print("Opção inválida.")

def calcular_impacto(kwh):
    """Calcula a pegada ambiental baseada no consumo buscando conscientização."""
    co2 = kwh * CO2_POR_KWH
    agua = kwh * AGUA_LITROS_KWH
    arvores_equiv = co2 / 0.2  # Estimativa: uma árvore absorve ~0.2kg CO2/mês
    return co2, agua, arvores_equiv

def main():
    limpar_tela()
    print("🌿 EcoCalc: Consumo Elétrico & Consciência 🌿")
    
    nome, potencia = obter_potencia()
    
    try:
        horas = float(input(f"Tempo médio de uso diário de '{nome}' (horas): "))
        if horas > 24: raise ValueError
    except ValueError:
        print("❌ Valor de horas inválido. Usando padrão de 1h.")
        horas = 1.0

    # Lógica Principal da tarefa
    consumo_mensal = (potencia * horas * DIAS_MES) / 1000
    custo_mensal = consumo_mensal * VALOR_KWH_BR
    co2, agua, arvores = calcular_impacto(consumo_mensal)

    # Output Formatado
    print(f"\n{'='*40}")
    print(f"RESULTADO: {nome.upper()}")
    print(f"Consumo Estimado: {consumo_mensal:.2f} kWh/mês")
    print(f"Custo Estimado: R$ {custo_mensal:.2f}")
    print(f"{'='*40}")
    print(f"🌍 PEGADA AMBIENTAL (ESG)")
    print(f"💧 Água 'gasta' na geração: {agua:.1f} litros")
    print(f"☁️ Emissão de CO2: {co2:.3f} kg")
    print(f"🌳 Compensação: {arvores:.1f} dias de uma árvore adulta")
    print(f"{'='*40}")
    print("\n💡 Dica: Pequenas mudanças geram grandes impactos.")

if __name__ == "__main__":
    main()