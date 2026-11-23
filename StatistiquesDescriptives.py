#total = 0
#for i in range(31):
#    temperature = float(input("Entrer une température : "))
#    total += temperature
#moyenne = total / 31
#print(moyenne)

#initialisation = float(input("Entrer une température : "))
#min = initialisation
#maximum = initialisation
#for i in range(30):
#    temperature = float(input("Entrer une température : "))
#    if temperature < min:
#        min = temperature
#    elif temperature > maximum:
#        maximum = temperature
#print("minimum : ", min, "maximum : ", maximum)
#print("étendue des températures : ", maximum-min, "°C")

from matplotlib.pylab import sort

aout = [22, 22.6, 21.1, 21.9, 18.3, 18.7, 21.7, 21.1, 23.6, 27.4, 25.1, 24.9, 23.7, 28.9, 23.2, 26.1, 26.1, 29.8, 28.2, 28.7, 25.9, 26.7, 30.3, 25.2, 21.8, 22, 20.9, 20.7, 20.6, 19.5, 18.8]
aout2 = sort(aout)
if len(aout2)%2 == 0:
    mediane = (aout2[(len(aout2)//2-1)] + aout2[(len(aout2)//2)]) / 2
else:
    mediane = aout2[int(len(aout2)/2) + 1]
print("mediane : ", mediane)