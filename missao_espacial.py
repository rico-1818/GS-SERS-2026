"""
==========================================================================
 GLOBAL SOLUTION - Soluções em Energias Renováveis e Sustentáveis
 Sistema de Monitoramento Energético de Missão Espacial Experimental
 Disciplina: Computational Thinking with Python - FIAP (1CC)
==========================================================================

O sistema recebe, interpreta e exibe dados SIMULADOS de telemetria de uma
missão espacial, aplicando conceitos de energia, potência, energias
renováveis e sustentabilidade. Gera alertas automáticos, toma decisões
básicas diante de situações críticas e usa uma "IA introdutória"
(análise de tendência por média móvel) para prever risco no próximo ciclo.
"""

import random
import time
from datetime import datetime, timedelta

# ==========================================================================
# 1. CONFIGURAÇÃO / CONSTANTES (limites operacionais da missão)
# ==========================================================================

LIMITES = {
    "temperatura_max": 60.0,    # °C - acima disso há risco de superaquecimento
    "temperatura_min": -20.0,   # °C - abaixo disso há risco de congelamento
    "energia_min": 30.0,        # %  - nível mínimo seguro de bateria
    "comunicacao_min": 40.0,    # %  - sinal mínimo para telemetria confiável
    "potencia_max": 500.0,      # W  - consumo máximo recomendado
}

# Módulos da operação monitorados
MODULOS = ["Painel Solar", "Bateria", "Comunicacao", "Suporte de Vida", "Propulsao"]

# Histórico global de leituras (usado pela análise de tendência / IA)
HISTORICO = []


# ==========================================================================
# 2. GERAÇÃO DE DADOS SIMULADOS (telemetria)
# ==========================================================================

def gerar_dados(ciclo):
    """Simula uma leitura de telemetria de um ciclo da missão.

    A potência GERADA representa a fonte renovável (painéis solares).
    A potência CONSUMIDA representa o gasto dos módulos. O balanço entre
    elas indica a sustentabilidade energética da missão.
    """
    horario = (datetime.now() + timedelta(minutes=ciclo)).strftime("%H:%M:%S")
    return {
        "ciclo": ciclo,
        "horario": horario,
        "temperatura": round(random.uniform(-30, 80), 1),     # °C
        "energia": round(random.uniform(10, 100), 1),         # % bateria
        "potencia_gerada": round(random.uniform(150, 600), 1),    # W (solar)
        "potencia_consumida": round(random.uniform(150, 560), 1),  # W
        "comunicacao": round(random.uniform(20, 100), 1),     # % sinal
    }


# ==========================================================================
# 3. CONCEITOS DE ENERGIA / POTÊNCIA / SUSTENTABILIDADE
# ==========================================================================

def calcular_energia(dados):
    """Calcula balanço de potência e eficiência energética renovável.

    - balanco  : potência gerada - consumida (W). Positivo = excedente solar.
    - eficiencia: razão geração/consumo em % (>100% = sistema sustentável).
    - status_fonte: classificação da sustentabilidade energética.
    """
    gerada = dados["potencia_gerada"]
    consumida = dados["potencia_consumida"]
    balanco = round(gerada - consumida, 1)
    eficiencia = round((gerada / consumida) * 100, 1) if consumida else 0.0

    if balanco >= 50:
        status_fonte = "SUSTENTAVEL (excedente renovavel)"
    elif balanco >= 0:
        status_fonte = "EQUILIBRADO"
    else:
        status_fonte = "DEFICIT (consumindo reservas)"

    return {"balanco": balanco, "eficiencia": eficiencia, "status_fonte": status_fonte}


# ==========================================================================
# 4. GERAÇÃO AUTOMÁTICA DE ALERTAS
# ==========================================================================

def avaliar_alertas(dados):
    """Verifica condições críticas e retorna lista de alertas (nivel, msg)."""
    alertas = []

    if dados["temperatura"] > LIMITES["temperatura_max"]:
        alertas.append(("CRITICO", "Superaquecimento: temperatura acima do limite"))
    elif dados["temperatura"] < LIMITES["temperatura_min"]:
        alertas.append(("CRITICO", "Congelamento: temperatura abaixo do limite"))

    if dados["energia"] < LIMITES["energia_min"]:
        alertas.append(("ALERTA", "Bateria em nivel baixo"))

    if dados["comunicacao"] < LIMITES["comunicacao_min"]:
        alertas.append(("ALERTA", "Sinal de comunicacao fraco"))

    if dados["potencia_consumida"] > LIMITES["potencia_max"]:
        alertas.append(("ALERTA", "Consumo de potencia acima do recomendado"))

    if not alertas:
        alertas.append(("OK", "Todos os parametros dentro do esperado"))

    return alertas


# ==========================================================================
# 5. TOMADA DE DECISÃO BÁSICA (respostas automatizadas)
# ==========================================================================

def tomar_decisao(dados, alertas, energia):
    """Estruturas lógicas que definem a ação automática da missão."""
    niveis = [nivel for nivel, _ in alertas]

    if "CRITICO" in niveis:
        return "MODO DE EMERGENCIA -> desligando modulos nao essenciais."
    if dados["energia"] < LIMITES["energia_min"]:
        return "ECONOMIA DE ENERGIA -> priorizando Suporte de Vida."
    if energia["balanco"] < 0:
        return "AJUSTE DE CARGA -> reduzir consumo (geracao renovavel insuficiente)."
    if dados["comunicacao"] < LIMITES["comunicacao_min"]:
        return "REORIENTAR ANTENA -> tentando restabelecer comunicacao."
    return "OPERACAO NOMINAL -> todos os sistemas estaveis."


# ==========================================================================
# 6. IA INTRODUTÓRIA: ANÁLISE DE TENDÊNCIA (média móvel)
# ==========================================================================

def prever_tendencia(chave, janela=3):
    """Previsão simples baseada em média móvel das últimas leituras.

    Compara a média recente com a leitura anterior para estimar se o
    parâmetro está SUBINDO, CAINDO ou ESTAVEL, e projeta o próximo valor.
    É uma forma introdutória de IA preditiva (sem bibliotecas externas).
    """
    valores = [h[chave] for h in HISTORICO]
    if len(valores) < 2:
        return None

    janela = min(janela, len(valores))
    recentes = valores[-janela:]
    media = sum(recentes) / janela
    # Estimativa do próximo valor: extrapola a variação média entre pontos
    variacao = (recentes[-1] - recentes[0]) / (janela - 1) if janela > 1 else 0
    previsto = round(recentes[-1] + variacao, 1)

    if variacao > 1:
        tendencia = "SUBINDO"
    elif variacao < -1:
        tendencia = "CAINDO"
    else:
        tendencia = "ESTAVEL"

    return {"media": round(media, 1), "previsto": previsto, "tendencia": tendencia}


def alerta_preditivo():
    """Usa a tendência para antecipar riscos no PRÓXIMO ciclo."""
    avisos = []
    energia = prever_tendencia("energia")
    if energia and energia["tendencia"] == "CAINDO" and energia["previsto"] < LIMITES["energia_min"]:
        avisos.append(f"Previsao: bateria pode cair para ~{energia['previsto']}% (abaixo do seguro).")

    temp = prever_tendencia("temperatura")
    if temp and temp["tendencia"] == "SUBINDO" and temp["previsto"] > LIMITES["temperatura_max"]:
        avisos.append(f"Previsao: temperatura subindo, pode atingir ~{temp['previsto']}°C.")

    return avisos


# ==========================================================================
# 7. VISUALIZAÇÃO DOS DADOS (painel organizado no terminal)
# ==========================================================================

def barra(valor, maximo=100, largura=20):
    """Desenha uma barra de progresso simples em ASCII."""
    preenchido = int((min(valor, maximo) / maximo) * largura)
    return "[" + "#" * preenchido + "-" * (largura - preenchido) + "]"


def exibir_painel(dados, energia, alertas, decisao, avisos):
    print("\n" + "=" * 60)
    print(f"  CICLO {dados['ciclo']:02d}  |  HORARIO {dados['horario']}")
    print("=" * 60)

    print("  TELEMETRIA DOS MODULOS")
    print(f"   Temperatura : {dados['temperatura']:>6.1f} C")
    print(f"   Bateria     : {dados['energia']:>6.1f} % {barra(dados['energia'])}")
    print(f"   Comunicacao : {dados['comunicacao']:>6.1f} % {barra(dados['comunicacao'])}")

    print("\n  ENERGIA / SUSTENTABILIDADE")
    print(f"   Potencia gerada (solar) : {dados['potencia_gerada']:>6.1f} W")
    print(f"   Potencia consumida      : {dados['potencia_consumida']:>6.1f} W")
    print(f"   Balanco                 : {energia['balanco']:>6.1f} W")
    print(f"   Eficiencia              : {energia['eficiencia']:>6.1f} %")
    print(f"   Status da fonte         : {energia['status_fonte']}")

    print("\n  ALERTAS")
    for nivel, msg in alertas:
        marcador = {"CRITICO": "[X]", "ALERTA": "[!]", "OK": "[ok]"}.get(nivel, "[-]")
        print(f"   {marcador} {nivel}: {msg}")

    if avisos:
        print("\n  ANALISE PREDITIVA (IA)")
        for aviso in avisos:
            print(f"   >> {aviso}")

    print("\n  DECISAO AUTOMATICA")
    print(f"   -> {decisao}")
    print("=" * 60)


# ==========================================================================
# 8. RELATÓRIO FINAL (estatísticas da missão)
# ==========================================================================

def relatorio_final():
    if not HISTORICO:
        return
    n = len(HISTORICO)
    temp_media = sum(h["temperatura"] for h in HISTORICO) / n
    energia_media = sum(h["energia"] for h in HISTORICO) / n
    ciclos_deficit = sum(
        1 for h in HISTORICO
        if h["potencia_gerada"] - h["potencia_consumida"] < 0
    )

    print("\n" + "#" * 60)
    print("  RELATORIO FINAL DA MISSAO")
    print("#" * 60)
    print(f"   Ciclos monitorados        : {n}")
    print(f"   Temperatura media         : {temp_media:.1f} C")
    print(f"   Bateria media             : {energia_media:.1f} %")
    print(f"   Ciclos com deficit energia: {ciclos_deficit}")
    sustentavel = "SIM" if ciclos_deficit <= n / 2 else "NAO"
    print(f"   Missao energeticamente sustentavel? {sustentavel}")
    print("#" * 60 + "\n")


# ==========================================================================
# 9. LOOP PRINCIPAL DA MISSÃO
# ==========================================================================

def executar_missao(total_ciclos=6, intervalo=1.0):
    print("\n*** INICIANDO MONITORAMENTO DA MISSAO ESPACIAL ***")
    print(f"*** {total_ciclos} ciclos de telemetria simulada ***")

    for ciclo in range(1, total_ciclos + 1):
        dados = gerar_dados(ciclo)
        HISTORICO.append(dados)

        energia = calcular_energia(dados)
        alertas = avaliar_alertas(dados)
        decisao = tomar_decisao(dados, alertas, energia)
        avisos = alerta_preditivo()

        exibir_painel(dados, energia, alertas, decisao, avisos)
        time.sleep(intervalo)

    relatorio_final()
    print("*** MONITORAMENTO ENCERRADO ***")


# ==========================================================================
# 10. MENU INTERATIVO
# ==========================================================================

def main():
    print("=" * 60)
    print(" SISTEMA DE MONITORAMENTO ENERGETICO - MISSAO ESPACIAL")
    print(" Global Solution - Energias Renovaveis e Sustentaveis")
    print("=" * 60)

    while True:
        print("\nMENU:")
        print("  1 - Iniciar missao (6 ciclos automaticos)")
        print("  2 - Missao rapida (3 ciclos, sem pausa)")
        print("  3 - Sair")
        opcao = input("Escolha uma opcao: ").strip()

        if opcao == "1":
            HISTORICO.clear()
            executar_missao(total_ciclos=6, intervalo=1.0)
        elif opcao == "2":
            HISTORICO.clear()
            executar_missao(total_ciclos=3, intervalo=0.0)
        elif opcao == "3":
            print("Encerrando o sistema. Boa missao!")
            break
        else:
            print("Opcao invalida. Tente novamente.")


if __name__ == "__main__":
    main()
