leds ={"0":"6",
       "1":"2",
       "2":"5",
       "3":"5",
       "4":"4",
       "5":"5",
       "6":"6",
       "7":"3",
       "8":"7",
       "9":"6"
       }

N = int(input())

for i in range(N):
    v = input()
    contador = 0
    
    for c in v:
           contador += leds[c] 
           
    print(f"{contador} leds")       
    