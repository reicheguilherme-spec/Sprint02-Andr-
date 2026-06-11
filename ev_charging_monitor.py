import matplotlib.pyplot as plt

# Listas para armazenar dados
sessoes = []
energias_solar = []
energias_rede = []
consumos_veiculos = []

print("=" * 55)
print("⚡ EV SMART CHARGE MONITOR")
print("Sistema Inteligente de Carregamento de Veículos Elétricos")
print("=" * 55)

quantidade_sessoes = int(input("\nQuantas sessões de carregamento deseja analisar? "))

for i in range(quantidade_sessoes):
    print(f"\n--- SESSÃO {i + 1} ---")
    nome_sessao = input("Identificação da sessão (ex: Manhã, Tarde, Vaga 1): ")
    radiacao = float(input("Radiação solar disponível (W/m²): "))
    area_painel = float(input("Área dos painéis solares no posto (m²): "))
    eficiencia_painel = float(input("Eficiência dos painéis (%): "))
    consumo_veiculo = float(input("Energia consumida pelo veículo (Wh): "))

    # Energia gerada pelos painéis solares
    energia_solar = radiacao * area_painel * (eficiencia_painel / 100)

    # Se a solar não cobrir tudo, o restante vem da rede elétrica
    if energia_solar >= consumo_veiculo:
        energia_rede = 0
    else:
        energia_rede = consumo_veiculo - energia_solar

    sessoes.append(nome_sessao)
    energias_solar.append(energia_solar)
    energias_rede.append(energia_rede)
    consumos_veiculos.append(consumo_veiculo)

# Totais
total_solar = sum(energias_solar)
total_rede = sum(energias_rede)
total_consumido = sum(consumos_veiculos)

# Percentual atendido pela energia solar
percentual_solar = (total_solar / total_consumido) * 100 if total_consumido > 0 else 0

# Economia de CO2: média de 0,09 kg de CO2 por Wh evitado da rede
CO2_EVITADO_POR_WH = 0.09 / 1000  # kg por Wh
co2_evitado = total_solar * CO2_EVITADO_POR_WH

# Economia financeira estimada: R$ 0,90 por kWh evitado da rede
CUSTO_KWH = 0.90
economia_reais = (total_solar / 1000) * CUSTO_KWH

print("\n" + "=" * 55)
print("📊 RELATÓRIO FINAL — CARREGAMENTO INTELIGENTE")
print("=" * 55)
print(f"Energia Total Consumida pelos Veículos : {total_consumido:.2f} Wh")
print(f"Energia Fornecida por Energia Solar    : {total_solar:.2f} Wh")
print(f"Energia Complementada pela Rede        : {total_rede:.2f} Wh")
print(f"Cobertura Solar                        : {percentual_solar:.1f}%")
print(f"CO₂ Evitado (estimado)                 : {co2_evitado:.4f} kg")
print(f"Economia Financeira Estimada           : R$ {economia_reais:.2f}")

# Classificação de sustentabilidade
if percentual_solar >= 80:
    classificacao = "Excelente ♻️"
elif percentual_solar >= 60:
    classificacao = "Boa 🌱"
elif percentual_solar >= 40:
    classificacao = "Regular ⚠️"
else:
    classificacao = "Crítica ❌"

print(f"Classificação de Sustentabilidade      : {classificacao}")

# Análise do saldo
if total_rede == 0:
    print("\n✅ O sistema solar cobriu 100% da demanda de carregamento!")
elif percentual_solar >= 50:
    print("\n🌤️ Mais da metade da energia veio de fonte solar — bom desempenho!")
else:
    print("\n⚠️ A rede elétrica foi o principal fornecedor neste período.")

# Melhor sessão solar
maior_solar = max(energias_solar)
indice_maior = energias_solar.index(maior_solar)
print(f"\n🏆 Sessão com maior geração solar : {sessoes[indice_maior]}")
print(f"   Energia solar gerada           : {maior_solar:.2f} Wh")

# Gráfico comparativo
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 5))

# Gráfico 1 — Energia solar vs rede por sessão
ax1.bar(sessoes, energias_solar, label="Energia Solar ☀️", color="#f5a623")
ax1.bar(sessoes, energias_rede, bottom=energias_solar, label="Complemento da Rede ⚡", color="#4a90d9")
ax1.set_title("Origem da Energia por Sessão de Carregamento")
ax1.set_xlabel("Sessão")
ax1.set_ylabel("Energia (Wh)")
ax1.legend()
ax1.grid(axis="y", linestyle="--", alpha=0.6)

# Gráfico 2 — Pizza da cobertura total
labels_pizza = ["Solar ☀️", "Rede Elétrica ⚡"]
valores_pizza = [total_solar, total_rede]
cores_pizza = ["#f5a623", "#4a90d9"]

# Evita pizza com valor zero
valores_pizza_filtrados = []
labels_filtrados = []
cores_filtradas = []
for v, l, c in zip(valores_pizza, labels_pizza, cores_pizza):
    if v > 0:
        valores_pizza_filtrados.append(v)
        labels_filtrados.append(l)
        cores_filtradas.append(c)

ax2.pie(
    valores_pizza_filtrados,
    labels=labels_filtrados,
    colors=cores_filtradas,
    autopct="%1.1f%%",
    startangle=90
)
ax2.set_title("Proporção Total: Solar vs Rede Elétrica")

plt.suptitle("⚡ EV Smart Charge Monitor — Análise de Sustentabilidade", fontsize=13, fontweight="bold")
plt.tight_layout()
plt.show()

print("\nSistema encerrado. Obrigado por usar o EV Smart Charge Monitor!")