salary = 5000  # Ежемесячная зарплата
spend = 6000  # Траты за первый месяц
months = 10  # Количество месяцев, которое планируется протянуть без долгов
increase = 0.03  # Ежемесячный рост цен
money_capital = 0
current_spend = spend

for _ in range(months):
    # Если трат больше зарплаты — разницу покрываем из подушки
    if current_spend > salary:
        money_capital += current_spend - salary

    # Со следующего месяца цены растут
    current_spend *= (1 + increase)

money_capital = round(money_capital)

print(f"Подушка безопасности, чтобы протянуть {months} месяцев без долгов:", money_capital)
