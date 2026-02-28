caracter = input('Digite Algo:')

# print('O tipo primitivo desse valor é', type(caracter)) Sempre retorna uma String

print('É um número?', caracter.isnumeric()) #Somente números

print('É uma letra?', caracter.isalpha()) #Somente letras

print('É uma alphanúmerico?', caracter.isalnum()) #Letras e números

print('Possui somente Espaços?', caracter.isspace()) #Somente Espaços

print('E maiusculo?', caracter.isupper()) #Somente maiusculas

print('E minusculo?', caracter.islower()) #SOmente minusculas

print('Está capitalizada?', caracter.istitle()) # Maiusculas e minusculas