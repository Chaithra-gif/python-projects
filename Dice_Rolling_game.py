import random

roll_count = 0  # counter for how many times the dice are rolled

while True:
    choice = input('Roll the dice? (y/n): ').lower()

    if choice == 'y':
        num_dice = int(input('How many dice do you want to roll? '))

        dice = []
        for _ in range(num_dice):
            dice.append(random.randint(1, 6))

        roll_count += 1  # increment counter
        print(tuple(dice))
        print(f'You have rolled the dice {roll_count} times.')

    elif choice == 'n':
        print(f'Thanks for playing! You rolled the dice {roll_count} times total.')
        break

    else:
        print('Invalid choice!')
