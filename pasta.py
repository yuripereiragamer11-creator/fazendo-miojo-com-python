miojo_pronto = False

miojos = ['lamem', 'carne', 'frango']

while not miojo_pronto:
    agua = int(input("adiciona 500ML de agua: "))
    if agua >= 500:
        print("aguarde 1 minuto")
        agua = input("Adiciona o miojo: ")

        if agua in miojos:
            print('O miojo está pronto')
            miojo_pronto = True
        else:
            print("Você escolheu errado")
            
    else:
        print("Não tem agua o suficente")
    