from datetime import datetime, timedelta, timezone

data_oslo = datetime.now(timezone(timedelta(hours=2))
                         ).strftime('DATA: %d/%m%Y')
hora_oslo = datetime.now(timezone(timedelta(hours=2))
                         ).strftime('HORÁRIO: %H:%M:%S')
data_sao_paulo = datetime.now(
    timezone(timedelta(hours=3))).strftime(f'DATA: %d/%m/%Y')
hora_sao_paulo = datetime.now(
    timezone(timedelta(hours=3))).strftime(f'HORÁRIO: %H:%M:%S')

print('\n', '-'*50, '\n')
print('OSLO'.center(50))
print(data_oslo.center(50))
print(hora_oslo.center(50))
print('\n', '-'*50, '\n')
print('SÃO PAULO'.center(50))
print(data_sao_paulo.center(50))
print(hora_sao_paulo.center(50))
print('\n', '-'*50, '\n')

