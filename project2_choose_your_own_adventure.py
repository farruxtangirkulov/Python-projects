
print('Welcome to Haunted House Game 👻')

play_again = 'yes'

while play_again == 'yes':

    player = input('\nEnter (start) to start the game or (exit) to quit the game: ').lower()

    if player == 'start':

        name = input('Enter your name: ')

        print(f'\n{name}, you will be a knight who is walking late at night trying to get home.')
        print('\nBy walking your way home, you saw an abandoned mansion. Suddenly, you heard someone screaming inside 😱!!!')

        mansion = input(
            '\nIf you decide to investigate, enter (house). '
            'OR if you decide to continue your way home, enter (walk away): '
        ).lower()

        if mansion == 'house':

            print('\nYou knocked on the door of the house. You waited for a while, but no one opened it. So you entered the house. It was old, dark and dusty.')

            scream = input(
                '\nBut again, you heard someone screaming 😱!!! '
                'There is a voice coming from upstairs and downstairs. '
                'Enter (upstairs) to go upstairs OR (downstairs) to follow downstairs: '
            ).lower()

            if scream == 'upstairs':

                print('\nBy going upstairs, you discovered a mysterious bedroom. You opened the door and saw a bed, wardrobe and buffet.')

                items1 = input(
                    '\nYou decided to look for some items in the bedroom. '
                    'Enter (wardrobe) to open it: '
                ).lower()

                if items1 == 'wardrobe':

                    print('\nBy opening the wardrobe, you discovered a girl under age 10 hiding and crying. She was terrified. You asked her name and told her not to be afraid. She said that her name was Amily.')

                    print('\nYou asked Amily: Do you live here? Amily said no.')

                    print('\nYou asked her: How did you get here? Amily replied that she lives in a village nearby this town. She went to the city to buy some products from a bakery, but on her way back home at night, the road was very dark and she could not recognize her way back home. Since it was the first time she had left her town, she was confused, afraid and got lost.')

                    print('\nHowever, she saw a mansion, the same mansion that you encountered, so she decided to go there to ask for help or stay until morning.')

                    print('\nYou asked Amily why she screamed, and she replied that there were strange noises coming from the basement downstairs that caused her to panic.')

                    items = input(
                        '\nAfter some conversation with Amily, you decided to look for more items in the room and open a buffet. '
                        'Enter (buffet) to open it: '
                    ).lower()

                    if items == 'buffet':

                        print('\nYou opened the buffet. There was a map that could lead her to a village and show you the way back home. You both got out and found your way home. You both Won!!! 🎉')

                    else:
                        print('\nYou entered an invalid option. You lose!')

                else:
                    print('\nYou entered an invalid option. You lose!')

            elif scream == 'downstairs':

                print('\nYou descended downstairs to a dark basement. There was a ghost who caught you. You lost! 👻')

            else:
                print('\nYou entered an invalid option. You lose!')

        elif mansion == 'walk away':

            print('\nYou walked for hours trying to get home, but eventually you got lost. So you lose!')

        else:
            print('\nYou entered an invalid option. You lose!')

        print(f'\nThank you for playing, {name}!')

    elif player == 'exit':

        print('\nYou quit the game, no problem!')
        break

    else:
        print('\nYou entered an invalid option. You lose!')

    play_again = input('\nDo you want to play again? Enter (yes) or (no): ').lower()

print('\nThanks for playing Haunted House Game! 👻')
