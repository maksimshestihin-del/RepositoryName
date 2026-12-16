salary = 5000  # Ежемесячная зарплата
spend = 6000  # Траты за первый месяц
months = 10  # Количество месяцев, которое планируется протянуть без долгов
increase = 0.03  # Ежемесячный рост цен

total_spend = 0
current_spend = spend

for step in range(months):
    total_spend += current_spend
    current_spend = current_spend * (1 + increase)

total_salary = salary * months
capital = round(total_spend - total_salary)

print(f"Подушка безопасности, чтобы протянуть {months} месяцев без долгов:", capital)
