
import random

life =[ '''
        +---+
        | |
            |
            |
            |
            |
      =========''' , '''
        +---+
        | |
        O |
            |
            |
            |
      =========''' , '''
        +---+
        | |
        O |
        | |
            |
            |
      =========''' , '''
        +---+
        | |
        O |
      /| |
            |
            |
      =========''' , '''
        +---+
        | |
        O |
      /|\ |
            |
            |
      =========''' , '''
        +---+
        | |
        O |
      /|\ |
      / |
            |
      ==(=======''' , '''
        +---+
        | |
        O |
      /|\ |
      / \ |
            |
      =========''' ]
# انشاء كلمه والاختيار
word= [ 'book','apple','ruba','bad']
random_word= random.choice(word)
#  انشاء مسافه لكل حرف
display =['_'] * len(random_word)
print( ' '.join(display))
print(life[0])
live = 6
#  طلب تخمين الحرف وانشاء قائمة
guessed_letters=[]
while '_' in display and live > 0:
  guess =input('Please guss a letter: ').lower()
 
  #هل الحرف تم تخمينه من قبل 
  if guess in guessed_letters:
    print('You already guessed that. Try again.')
    print(f'You have {live} more tries ')
    continue
  guessed_letters.append(guess) 
  #في حاله لم يسبق تخمي
  if guess  not in random_word:
   live -= 1
   print(life[6-live])
  #اذا صحيح نبدل المسافه بحرف ونعرض
  else:
   for position in range(len(random_word)):
    if  random_word[position] == guess:
      display[position] = guess 

  print(''.join(display))
  print(f'You have {live} more tries')

if live == 0:
  print('''
  **********
   YOU LOSE
  ********** ''')


else:
 print('''
 **********
  YOU WIN 
 ********** ''')

