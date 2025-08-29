
import pandas as pd


# Исходные данные
data_transactions = {
    'transaction_id': [1, 2, 3, 4, 5, 6, 7, 8],
    'client_id': [101, 102, 101, 103, 102, 101, 103, 102],
    'transaction_date': ['2024-01-15', '2024-02-20', '2024-03-10', '2024-04-05', '2024-05-12', '2023-12-25', '2024-06-01', '2024-07-18'],
    'amount': ['1000.50', '200.75', '150.00', '500.25', '300.50', '1200.00', '700.00', '400.00'],
    'currency': ['USD', 'EUR', 'USD', 'USD', 'EUR', 'USD', 'USD', 'EUR'],
    'transaction_type': ['deposit', 'withdrawal', 'deposit', 'withdrawal', 'deposit', 'deposit', 'withdrawal', 'withdrawal']
}

data_clients = {
    'client_id': [101, 102, 103],
    'client_name': ['Иван Иванов', 'Петр Петров', 'Сидор Сидоров'],
    'registration_date': ['2023-12-01', '2024-01-10', '2024-02-15'],
    'client_status': ['active', 'active', 'inactive']
}

# Создание DataFrame
transactions = pd.DataFrame(data_transactions)
clients = pd.DataFrame(data_clients)

# Преобразование типов данных
transactions['transaction_date'] = pd.to_datetime(transactions['transaction_date'])
transactions['amount'] = transactions['amount'].astype(float)
clients['registration_date'] = pd.to_datetime(clients['registration_date'])

# Фильтрация данных за 2024 год и активных клиентов
transactions_2024 = transactions[transactions['transaction_date'].dt.year == 2024]
active_clients = clients[clients['client_status'] == 'active']

# Объединение с информацией о клиентах
merged_data = transactions_2024.merge(active_clients[['client_id', 'client_name']], on='client_id', how='inner')

# Агрегация данных
report = merged_data.groupby(['client_id', 'client_name', 'transaction_type']).agg(
    total_amount=('amount', 'sum'),
    average_amount=('amount', 'mean'),
    transaction_count=('amount', 'count'),
    last_transaction_date=('transaction_date', 'max')
).reset_index()
#
# Сортировка по убыванию общей суммы транзакций
report = report.sort_values('total_amount', ascending=False)

# Форматирование числовых колонок
report['total_amount'] = report['total_amount'].round(2)
report['average_amount'] = report['average_amount'].round(2)

print("Итоговый отчет:")
print(report.to_string(index=False))