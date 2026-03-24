# -*- coding: utf-8 -*-
"""
Created on Sun Oct  8 20:58:36 2023

@author: natan


# Informações sobre o veículo e deslocamento
quilometragem_por_litro = float(input("Informe a quilometragem por litro do seu carro: "))
distancia_ida_km = float(input("Informe a distância de ida para o trabalho (em quilômetros): "))
distancia_volta_km = float(input("Informe a distância de volta do trabalho para casa (em quilômetros): "))
quantos_dias_trabalha_no_mes = int(input("Informe quantos dias vc trabalha no mês: "))
preco_gasolina_litro = float(input("Informe o preço da gasolina por litro: "))
troca_oleo_por_km = float(input("Informe com quantos km vc troca óleo: "))
preco_do_oleo = float(input("informe o preço do oleo: "))

# calcular custo com gasolina
def kmRodadosNoMes(ida, volta, diasNoMes):
    kmTotal = (ida + volta) * diasNoMes
    litrosDegasolina = kmTotal / quilometragem_por_litro
    custoComGasolina = litrosDegasolina * preco_gasolina_litro
    custoComOleo(kmTotal, troca_oleo_por_km, preco_do_oleo)
    print(custoComGasolina + oleo)
    
#calcular custo com óleo
def custoComOleo(kmrodados, kmtrocaoleo, precodooleo):
    oleo = kmrodados / kmtrocaoleo * precodooleo
    return oleo


kmRodadosNoMes(distancia_ida_km, distancia_volta_km, quantos_dias_trabalha_no_mes)

"""

# Informações sobre o veículo e deslocamento
quilometragem_por_litro = float(input("Informe a quilometragem por litro do seu carro: "))
distancia_ida_km = float(input("Informe a distância de ida para o trabalho (em quilômetros): "))
distancia_volta_km = float(input("Informe a distância de volta do trabalho para casa (em quilômetros): "))
quantos_dias_trabalha_no_mes = int(input("Informe quantos dias você trabalha no mês: "))
preco_gasolina_litro = float(input("Informe o preço da gasolina por litro: "))
troca_oleo_por_km = float(input("Informe com quantos km você troca o óleo: "))
preco_do_oleo = float(input("Informe o preço do óleo: "))

# Calcular custo com gasolina
def kmRodadosNoMes(ida, volta, diasNoMes):
    kmTotal = (ida + volta) * diasNoMes
    litrosDeGasolina = kmTotal / quilometragem_por_litro
    custoComGasolina = litrosDeGasolina * preco_gasolina_litro
    custoComOleo = calcularCustoComOleo(kmTotal, troca_oleo_por_km, preco_do_oleo)
    return custoComGasolina + custoComOleo

# Calcular custo com óleo
def calcularCustoComOleo(kmRodados, kmTrocaOleo, precoOleo):
    trocasDeOleo = kmRodados / kmTrocaOleo
    custoComOleo = trocasDeOleo * precoOleo
    return custoComOleo

custo_total = kmRodadosNoMes(distancia_ida_km, distancia_volta_km, quantos_dias_trabalha_no_mes)

# Exibição do resultado
print(f"Seu custo total mensal é de R${custo_total:.2f}.")
