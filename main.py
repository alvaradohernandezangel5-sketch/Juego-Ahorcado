# Programa para jugar al ahorcado 
import random

# Función que elija palabras aleatoriamente
def get_word(file_name):
    words = []
    with open(file_name, 'r') as file:
        for line in file:
            words.append(line.strip())

    length = len(words)
    index = random.randint(0, length -1)
    return words[index]

# función game
def game():
    print('bienvendo al juego del ahorcado')
    word = select_category()
    if word != None:
        print(get_dashed_word(word))

        chars = ''
        errors = 0
        while True:
              char = input('Ingresa una letra o la palabras completa: ')
              if (len(char) == 1 and char in word) or char == word:
                    chars += char
                    dashed_word = get_dashed_word(word, chars)
                    print(dashed_word)
                    if(dashed_word == word):
                        print('Ganaste guapo!')
                        break
              else:
                    errors += 1
                    draw_hangman(errors)
                    if errors == 6:
                        print('Perdiste tonto!')
                        print('la palabra era:', word)
                        break

    else:
        return

    
# Función que permite elejir categoria de palabas
def select_category():
    choices_menu = 'Elige la categoria para jugar'
    choices_menu += '\n1. comidas\n2.animales \n3.equipos:\n '
    choice = int(input(choices_menu))
    if choice == 1:
        word = get_word('comidas.txt')
    elif choice == 2:
        word = get_word('animales.txt')
    elif choice == 3:
        word = get_word('equipos.txt')
    else:
        print('opcion incorrecta')
        return None
    return word


# función que dibuja al ahorcado 
def draw_hangman(errors):
   if errors == 1:
            hangman = '''
            |- - - - - - -
            |
            |
            |
            |
            |
            |
            |
            |
            |____
            '''
   elif errors == 2:
            hangman = '''
            |- - - - - - -
            |           |
            |                    
            |          
            |
            |
            |
            |
            |
            |____
            '''
   elif errors == 3:
            hangman = '''
            |- - - - - - -
            |           |
            |           O          
            |          
            |
            |
            |
            |
            |
            |____
            '''
   elif errors == 4:
            hangman = '''
            |- - - - - - -
            |           |
            |           O          
            |          /|\\
            |
            |
            |
            |
            |
            |____
            '''
   elif errors == 5:
            hangman = '''
            |- - - - - - -
            |           |
            |           O          
            |          /|\\
            |           |
            |
            |
            |
            |
            |____
            '''
   elif errors == 6:
            hangman = '''
            |- - - - - - -
            |           |
            |           O          
            |          /|\\
            |           |
            |          / \\
            |
            |
            |
            |____
            '''

   print(hangman)

# Función que regresa guiones en lugar de las palabras
def get_dashed_word(word, chars=''):
    dashed_word = '-' * len(word)
    for char in chars:
          new_word = ''
          for i in range(len(word)):
                if word[i] == char:
                      new_word += char
                else:
                      new_word += dashed_word[i]
          dashed_word = new_word
    return dashed_word

if __name__ == "__main__":
      game()