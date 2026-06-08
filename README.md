[README (2).md](https://github.com/user-attachments/files/28723391/README.2.md)
# 🚀 Sistema de Monitoramento Energético de Missão Espacial

**Global Solution — Soluções em Energias Renováveis e Sustentáveis**
Disciplina: *Computational Thinking with Python* — FIAP (Turmas 1CC)

---

## 📌 Sobre o projeto

Solução computacional em **Python** que monitora os sistemas energéticos de uma
missão espacial experimental a partir de **dados simulados de telemetria**.
O sistema aplica conceitos de **energia, potência, energias renováveis e
sustentabilidade** para interpretar as condições operacionais dos módulos,
gerar alertas automáticos e tomar decisões básicas diante de situações críticas.

O projeto roda inteiramente no **terminal**, sem bibliotecas externas (apenas a
biblioteca padrão do Python), o que o torna leve, portátil e fácil de demonstrar.

---

## 🎯 Requisitos técnicos atendidos

| Requisito | Como foi atendido |
|-----------|-------------------|
| **Monitoramento de dados simulados** | Função `gerar_dados()` simula temperatura, energia, comunicação e potência a cada ciclo. |
| **Geração de alertas** | `avaliar_alertas()` classifica condições em `CRITICO`, `ALERTA` ou `OK`. |
| **Tomada de decisão básica** | `tomar_decisao()` define respostas automatizadas (modo de emergência, economia de energia, etc.). |
| **Visualização dos dados** | `exibir_painel()` organiza a telemetria em um painel com barras de progresso ASCII. |

---

## ⚡ Diferencial — Energia renovável e sustentabilidade

O sistema modela a **potência gerada** pelos painéis solares (fonte renovável)
contra a **potência consumida** pelos módulos. O **balanço energético** indica se
a missão está consumindo as reservas ou operando com excedente sustentável.
Ao final, o **relatório** avalia se a missão foi *energeticamente sustentável*.

## 🤖 Diferencial — IA introdutória (análise preditiva)

A função `prever_tendencia()` aplica uma **média móvel** sobre o histórico de
leituras para estimar se um parâmetro está **subindo, caindo ou estável** e
projetar seu próximo valor. Com isso, `alerta_preditivo()` **antecipa riscos**
do próximo ciclo (ex.: prever que a bateria cairá abaixo do nível seguro),
caracterizando uma forma introdutória de inteligência preditiva sem dependências.

---

## 🛠️ Como executar

Pré-requisito: **Python 3.8+** instalado.

```bash
python3 missao_espacial.py
```

No menu, escolha:
- `1` — Missão completa (6 ciclos com pausa de 1s, ideal para o vídeo)
- `2` — Missão rápida (3 ciclos, sem pausa)
- `3` — Sair

---

## 📂 Estrutura do código

```
missao-espacial/
├── missao_espacial.py   # Código-fonte completo e comentado
└── README.md            # Este arquivo
```

O código está dividido em 10 seções comentadas: configuração, geração de dados,
cálculos de energia, alertas, decisão, IA preditiva, visualização, relatório,
loop principal e menu.

---

## 🌍 Impacto potencial

Monitoramento inteligente de energia é essencial em missões espaciais, onde a
**autonomia energética** é crítica. A lógica aqui demonstrada — priorizar fontes
renováveis, antecipar falhas e automatizar decisões — é diretamente aplicável a
**satélites, estações remotas e microrredes sustentáveis** na Terra.

---

## 👥 Integrantes

- *(Ricardo Algazi dos Santos — 569600)*
- *(Nathan Guilherme werner — 572925)*
