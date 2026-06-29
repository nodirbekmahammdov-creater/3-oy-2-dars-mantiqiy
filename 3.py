balandlik=100
v=0
while balandlik>0:
    while True:
        t = int(input("\ntormozlanishni kiriting (1-10): "))
        if t<1 or t>10:
            print("xato!")
        else:
            break   
    v+=10
    v-=t
    balandlik-=v
    print(f"{balandlik}-balandlik,  {v}-tezlik")
if v>15:
    print("\nkema quladi!")
else:
    print("\nkema qondi")