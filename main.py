import secrets
import string

print("=== GERADOR DE SENHAS SEGURAS ===")

tamanho = int(input("Digite o tamanho da senha: "))

usar_letras = input("Quer usar letras na sua senha? (s/n): ").lower()
usar_numeros = input("Quer usar números na sua senha? (s/n): ").lower()
usar_simbolos= input("Quer usar simbolos na sua senha? (s/n): ").lower()

caracteres = ""
senha = []

# Adiciona pelo menos 1 de cada tipo escolhido
if usar_letras == "s":
    caracteres += string.ascii_letters
    senha.append(secrets.choice(string.ascii_letters))

if usar_numeros == "s":
    caracteres += string.digits
    senha.append(secrets.choice(string.digits))

if usar_simbolos == "s":
    caracteres += string.punctuation
    senha.append(secrets.choice(string.punctuation))

# Se o usuário não escolheu nada
if caracteres == "":
    print("❌ Você precisa escolher pelo menos um tipo de caractere!")
    exit()

# Se o tamanho for menor que a quantidade mínima necessária
if tamanho < len(senha):
    print(f"❌ O tamanho mínimo precisa ser {len(senha)} para os tipos escolhidos.")
    exit()

# Completa o restante da senha
while len(senha) < tamanho:
    senha.append(secrets.choice(caracteres))

# Embaralha a senha para não ficar previsível
secrets.SystemRandom().shuffle(senha)

# Junta tudo em string
senha_final = "".join(senha)

print("\n✅ Senha gerada:", senha_final)