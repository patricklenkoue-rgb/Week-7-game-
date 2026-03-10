#!/usr/bin/env python3

from random import randint


def roll_dice():
    return randint(1,6)

for _ in range(10):
    print(roll_dice())

def generate_target_number (lower_limit=17, upper_limit=29):
   return randint(lower_limit, upper_limit)


if __name__ =='__main__':
   target_number = generate_target_number()

   print(f'Target number: {target_number}')
   print()

   total=0

   while True:
       this_roll = roll_dice()
       total += this_roll

   print(f'You rolled {this_roll}. Your total is {total}.')
   again = input ('do you want to roll again? (y/n)')
   if again == 'n':
      'break'



   Score=abs(total-target_number)
   if Score<=5:
       Print(f'Your score is {score}.')

   else:
       print('You lost')








