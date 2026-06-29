N = int(input("Shahar aholisi: "))
K = int(input("Har bir zombi bir kunda nechta odamni tishlaydi: "))
zombi = 1
kun = 0
while zombi < N:
    zombi = zombi + K
    kun += 1
    print(f"{kun}-kun: {zombi} ta zombi")
print("Barcha aholi zombiga aylandi.")
print("Kunlar soni:", kun)