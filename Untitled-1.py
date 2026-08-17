import math

def rast(co1,co2):
    diam=12742
    df=math.radians(co1[0])-math.radians(co2[0])
    dl=math.radians(co1[1])-math.radians(co2[1])
    dist=(math.asin(min(1.0,max(0.0, (math.sin(df/2)**2+math.cos(math.radians(co1[0]))*math.cos(math.radians(co2[0]))*math.sin(dl/2)**2)))
                    **0.5))*diam
    return dist

try:
    c1=input("Широта и долгота первой точки:")
    co1=[float(x) for x in c1.split()]

    c2=input("Широта и долгота второй точки:")
    co2=[float(x) for x in c2.split()]

    if len(co1)==len(co2)==2:
        print("Введенные координаты:",co1,co2)
        print(f"Расстояние между точками: {rast(co1,co2):.3f} км.")
    else:
        print("Координаты записаны неверно \nПример записи: \n55.7558 37.6173")

except ValueError:
    print("Координаты записаны неверно \nПример записи: \n55.7558 37.6173")