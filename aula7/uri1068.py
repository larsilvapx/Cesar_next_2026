while True:
    try:
        expressao = input()
        par = []
        

        for i in expressao:
            if i == '(':
                par.append('(')

            elif i == ')':
                if len(par) > 0:
                    par.pop()
                else:
                    par.append(')')
                    break           

        if len(par) == 0:
            print("correct")
        else:
            print("incorrect")

    except EOFError:
        break        


    


