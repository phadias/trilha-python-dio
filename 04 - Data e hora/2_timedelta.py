from datetime import date, datetime, timedelta

tipo_carro = "M"  # P, M, G
tempo_pequeno = 30
tempo_medio = 45
tempo_grande = 60
data_atual = datetime.now()

if tipo_carro == "P":
    data_estimada = data_atual + timedelta(minutes=tempo_pequeno)
    print(f"O carro chegou: {datetime.strftime(data_atual, '%d/%m/%Y, %H:%M:%S')} e ficará pronto às {datetime.strftime(data_estimada, '%d/%m/%Y, %H:%M:%S')}")
elif tipo_carro == "M":
    data_estimada = data_atual + timedelta(minutes=tempo_medio)
    print(f"O carro chegou: {datetime.strftime(data_atual, '%d/%m/%Y, %H:%M:%S')} e ficará pronto às {datetime.strftime(data_estimada, '%d/%m/%Y, %H:%M:%S')}")
else:
    data_estimada = data_atual + timedelta(minutes=tempo_grande)
    print(f"O carro chegou: {datetime.strftime(data_atual, '%d/%m/%Y, %H:%M:%S')} e ficará pronto às {datetime.strftime(data_estimada, '%d/%m/%Y, %H:%M:%S')}")


print(date.today() - timedelta(days=1))

resultado = datetime(2023, 7, 25, 10, 19, 20) - timedelta(hours=1)
print(resultado.time())

print(datetime.now().date())
