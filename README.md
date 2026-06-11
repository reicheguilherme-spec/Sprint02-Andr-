# ⚡ EV Smart Charge Monitor

## 📌 Sobre o Projeto

O **EV Smart Charge Monitor** é um sistema em Python que simula o monitoramento de um posto inteligente de carregamento de veículos elétricos (EVs) abastecido por energia solar fotovoltaica.

Desenvolvido como **Prova de Conceito (PoC)** da Sprint 2, o projeto comprova a viabilidade técnica da solução proposta na Sprint 1: usar energia solar para abastecer postos de carregamento de EVs, reduzindo emissões de CO₂ e custos energéticos.

---

## 🎯 Objetivos

- Simular sessões de carregamento de veículos elétricos com energia solar
- Calcular a proporção da demanda coberta pela fonte renovável
- Estimar CO₂ evitado e economia financeira
- Demonstrar na prática os conceitos de eficiência energética e sustentabilidade

---

## 🌱 Sustentabilidade e Energias Renováveis

A combinação de veículos elétricos com energia solar elimina emissões tanto no transporte quanto na geração de energia. O sistema monitora essa integração, fornecendo dados para maximizar o uso da fonte renovável e minimizar a dependência da rede elétrica convencional.

---

## ⚙️ Funcionalidades

- Cadastro de sessões de carregamento (radiação solar, área e eficiência dos painéis, consumo do veículo)
- Cálculo da energia solar gerada e do complemento da rede elétrica
- Relatório com cobertura solar, CO₂ evitado, economia financeira e classificação de sustentabilidade
- Gráfico de barras (solar vs rede por sessão) e gráfico de pizza (proporção total)

---

## 🏗️ Arquitetura da Solução

```
Painéis Solares (simulados)
        ↓
Coleta de Dados (entrada manual)
        ↓
Processamento em Python
        ↓
Cálculo de Indicadores
        ↓
Relatório Final + Visualização Gráfica
```

---

## 🧮 Fórmulas Utilizadas

| Indicador | Fórmula |
|---|---|
| Energia Solar (Wh) | Radiação × Área × (Eficiência / 100) |
| Energia da Rede (Wh) | max(0, Consumo − Energia Solar) |
| Cobertura Solar (%) | (Total Solar / Total Consumido) × 100 |
| CO₂ Evitado (kg) | Energia Solar Total × 0,00009 |
| Economia (R$) | (Energia Solar Total / 1000) × 0,90 |

> Fator de emissão baseado na média da rede elétrica brasileira (MCTIC, ~0,09 kg CO₂/kWh).

---

## 📊 Classificação de Sustentabilidade

| Cobertura Solar | Classificação |
|---|---|
| ≥ 80% | Excelente ♻️ |
| ≥ 60% | Boa 🌱 |
| ≥ 40% | Regular ⚠️ |
| < 40% | Crítica ❌ |

---

## 💻 Tecnologias Utilizadas

- Python 3
- Matplotlib
- GitHub

---

## 🚀 Como Executar

```bash
pip install matplotlib
python ev_charging_monitor.py
```

---

## 📊 Exemplo de Uso

**Entrada:**
```
Sessões: 2
Sessão 1 → Manhã | Radiação: 850 | Área: 12 | Eficiência: 20% | Consumo: 1800 Wh
Sessão 2 → Tarde | Radiação: 600 | Área: 12 | Eficiência: 20% | Consumo: 2200 Wh
```

**Saída:**
```
Energia Total Consumida : 4000.00 Wh
Energia Solar           : 3480.00 Wh
Complemento da Rede     : 520.00 Wh
Cobertura Solar         : 87.0%
CO₂ Evitado             : 0.3132 kg
Economia Estimada       : R$ 3.13
Classificação           : Excelente ♻️
```