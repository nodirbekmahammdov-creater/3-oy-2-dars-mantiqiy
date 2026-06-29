wallet = float(input("Umumiy somma: "))
cash = float(input("Qancha yechmoqchisiz:  "))
count = 0

if wallet/2 < cash:
    while wallet >= cash:
        wallet -= cash
        count += 1
        wallet *= 2
    print(f"Tugash soni: {count}")

else:
    print("Bu holatda tranzaksiya cheksiz davom etadi!")