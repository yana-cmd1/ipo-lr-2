import math;
x=(int(input("Введите число x: ")))
y=(int(input("Введите число y: ")))
z =(int(input("Введите число z: ")))
 
b=(math.sqrt(10*(math.pow(x, 1/3)+math.pow(x, y+2))))*(math.pow(math.asin(z),2)-abs(x-y))
print (b)