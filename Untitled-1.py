import math

def rast(co1,co2):
    diam=12742
    df=math.radians(co1[0])-math.radians(co2[0])
    dl=math.radians(co1[1])-math.radians(co2[1])
    dist=(math.asin((math.sin(df/2)**2+math.cos(math.radians(co1[0]))*math.cos(math.radians(co2[0]))*math.sin(dl/2)**2)**0.5))*diam
    return dist

print("Широта и долгота первой точки:")
c1=input()
co1=[float(x) for x in c1.split()]

print("Широта и долгота второй точки:")
c2=input()
co2=[float(x) for x in c2.split()]

if len(co1)==len(co2)==2:
    print("Введенные координаты:",co1,co2)
    print(f"Расстояние между кочками: {rast(co1,co2):.4f} км.")
else:
    print("Координаты записаны неверно \nПример записи: \n55.7558 37.6173")