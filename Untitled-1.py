import math
import time

def rast(co1,co2):
    diam=12742
    df=math.radians(co1[0])-math.radians(co2[0])
    dl=math.radians(co1[1])-math.radians(co2[1])
    dist_r=(math.asin(min(1.0,max(0.0, (math.sin(df/2)**2+math.cos(math.radians(co1[0]))*math.cos(math.radians(co2[0]))*math.sin(dl/2)**2)))
                    **0.5))*diam
    return dist_r

try:
    c1=input("Широта и долгота первой точки:")
    co1=[float(x) for x in c1.split()]

    c2=input("Широта и долгота второй точки:")
    co2=[float(x) for x in c2.split()]

    speed=float(input("Средняя скорость (км/ч):"))
    if speed <= 0:
        raise ValueError("Скорость > 0")

    if len(co1)==len(co2)==2:

        dist=rast(co1,co2)
        sec=time.time()
        time_p=sec+(dist/speed)*3600
        time_start = time.strftime("%H:%M", time.localtime(sec))
        time_end = time.strftime("%H:%M (%d.%m)", time.localtime(time_p))

        print("Введенные координаты:",co1,co2)
        print(f"Расстояние между точками: {dist:.3f} км.")
        print(f"Ориентировочное время в пути: {int(int(dist)//speed)} ч. {int(dist*60/speed-int(dist)//speed*60)} мин.")
        print(f"Текущее время: {time_start}")
        print(f"Ориентировочное время прибытия: {time_end}")
    else:
        print("Координаты записаны неверно \nПример записи: \n55.7558 37.6173")

except ValueError as err:
    print(err)
    print("Пример записи координат: \n55.7558 37.6173")