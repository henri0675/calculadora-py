#CALCULADORA 

numero1 = int(input("Digite o primeiro número: "))
numero2 = int(input("Digite o segundo número: "))
operacao = input("Digite qual operação deseja realizar: ")

match operacao:
    case "+":
        resultado = numero1 + numero2
    case "-":
        resultado = numero1 - numero2
    case "*":
        resultado = numero1 * numero2
    case "/":
        resultado = numero1 / numero2

print(f"O resultado é igual a: {numero1} {operacao} {numero2} = {resultado}")