import random
import sys

# Initialize Player and Abilities.
class Player:

  def __init__(self, name, max_hp = 10, strength = 1, xp = 0):
    self.name = name
    self.max_hp = max_hp
    self.current_hp = max_hp
    self.strength = strength
    self.xp = xp
    self.xp_max = 10
    self.level = 0
    self.items = {'Potion':1}

  # Damage Enemy and Describe Enemy Wounded Level
  def attack(self, enemy):
    enemy.current_hp -= 3 * self.strength
    print('You attack {enemy} for {dmg} damage. '.format(enemy=enemy.name, dmg = round(3*self.strength, 1)))
    print(enemy.status())

  # Heal Yourself & Consume Potion Item
  def heal(self, store_target):

    if 'Potion' in self.items:

      self.current_hp += 10
      
      if self.current_hp > self.max_hp: self.current_hp = self.max_hp

      self.items['Potion'] -=1

      print('You used a potion! You have {count} left. You are at {hp} out of {maxhp} health'.format(count=self.items['Potion'], hp=self.current_hp, maxhp=self.max_hp))
      # Delete Last Potion From Inventory Dict
      if self.items['Potion'] == 0: self.items.pop('Potion')

    else:
      # Make Player Try Again When Out of Potions
      print('Out of potions! Try Something Else')
      self.take_turn(store_target)

  # Consume Scroll & Cast Fireball Spell
  def fireball(self, target):
    if 'Fireball Scroll' in self.items:
      target.current_hp -= 15
      print('You hurl a fireball at {enemy} for 15 damage. '.format(enemy=target.name))
      print(target.status())
      print("The scroll seems to have burnt up in your hands..")
      self.items.pop('Fireball Scroll')
    else:
      # Make Player Try Again When Out of Potions
      print('Invalid input! Try "heal" or "attack"')
      self.take_turn(target)

  # Read Player Input and Take Turn Function
  def take_turn(self, target):

    action = input()
    print('')
    attacking = False
    # Check if Player Input is an Attack Keyword
    if 'attack' in action.lower() or 'fight' in action.lower() or 'kill' in action.lower() or 'destroy' in action.lower():
      attacking = True
    elif 'damage' in action.lower() or 'slay' in action.lower() or 'slap' in action.lower() or 'stab' in action.lower():
      attacking = True
    elif 'damage' in action.lower() or 'slay' in action.lower() or 'slap' in action.lower() or 'stab' in action.lower():
      attacking = True
    elif 'die' in action.lower() or 'stab' in action.lower() or 'murder' in action.lower() or 'bones' in action.lower():
      attacking = True
    else: attacking = False
    # Take Turn Logic Based on Input
    if attacking == True or 'heal' in action.lower() or "spell" in action.lower() or "fire" in action.lower(): 

      if attacking: self.attack(target)
      elif "spell" in action.lower() or "fire" in action.lower(): self.fireball(target)
      else: self.heal(target)
    
    else: 
      # Invalid Input Prompt
      print('Invalid input. Type \'attack\' or \'heal\'') 
      self.take_turn(target)

    if target.current_hp > 0: 

      target.attack_player(main_character)  
      self.take_turn(target)

class Enemy:

  def __init__(self, name, max_hp, strength, xp_value):
    self.name = name
    self.max_hp = max_hp
    self.current_hp = max_hp
    self.strength = strength
    self.xp_value = xp_value
  
  def attack_player(self, player):

    player.current_hp -= self.strength
    print('{name} attacks! You take {damage} damage, and have {hp} health remaining \n'.format(name=self.name, damage=self.strength, hp=player.current_hp))

    if player.current_hp <= 0:
      print('GAME OVER. You Lost! Hit Enter to Exit: ', end='')
      input()
      sys.exit()
      
  
  def perish(self, player):

    player.xp += self.xp_value
    print('{name} is dead. You gained {xp} xp! \n'.format(name=self.name, xp=self.xp_value))

    if player.xp >= player.xp_max:
      player.xp -= player.xp_max
      player.level += 1
      player.xp_max += (3 + (player.level * 4))
      player.max_hp += 5
      player.current_hp = player.max_hp
      player.strength += 0.3
      print('{name} leveled up! You have {xp} out of {max_xp} xp remaining. \nHere are your new stats:\nHP: {hp}\nStrength: {strength}\nYour hp is refilled!'.format(name = player.name, xp = player.xp, hp = player.max_hp, strength = round(player.strength * 10), max_xp = player.xp_max))
    del self

  def status(self):

    c = self.current_hp
    m = self.max_hp
    final_status = ''

    if c > (m * 0.95):

      final_status = '{name} looks healthy.'.format(name=self.name)

    elif c > (m * 0.50): 

      final_status = '{name} looks injured.'.format(name=self.name)

    elif c > 0: final_status = '{name} is bloodied. \n'.format(name=self.name)

    else: self.perish(main_character)
    
    return final_status
  
  ### --- END OF SETUP CLASSES AND VARIABLES.  ---  ###

print('What is your name? \n My name is: ', end='')

main_character = Player(input())

print('Welcome to the world of adventuring. Good luck on your first adventure! \n')

print('{name}, a goblin approaches!'.format(name=main_character.name))

first_goblin = Enemy('Goblin', 6, 1, 4)

main_character.take_turn(first_goblin)

print('\nCongratulations! Another goblin approaches.. \n')

second_goblin = Enemy('Goblin', 6, 1, 4)

main_character.take_turn(second_goblin)

print('\nThat Goblin had something! What\'s this..')
print('A Scroll of Fireball! Use it during a fight by typing "spell" or "fire"')
print('Press Enter to Continue: ', end='')
input()

print('\nYou approach the Goblin Boss confidently and begin the fight! What do you do? ', end='')
goblin_boss = Enemy('Goblin Boss', 12, 1.5, 7)
main_character.take_turn(goblin_boss)

print('\nYou slay the goblin and return home, knowing the townspeople are safer now.')

print('\nAfter a long day of adventuring, you make rest for the night. You are healed to full!')
main_character.current_hp = main_character.max_hp
print('Press Enter to Continue: ', end='')
input()

print('\nA new day of adventuring begins! You are approached by a bandit on the way to the dungeon!')
print('Bandit: Gimme all yo s#!7!!!')

bandit_enemy = Enemy('Bandit', 14, 2, 9)

main_character.take_turn(bandit_enemy)

print('The bandit seems to have dropped his sword. Better than your rusty one..')
print('Your attack raised!')
main_character.strength += 0.2
print('Hit Enter to Confirm: ', end='')
input()

print('You enter the bosses lair, but a skeleton quickly comes to the attack!')

skeleton = Enemy('Skeleton', 12, 2, 9)
main_character.take_turn(skeleton)

print('As you press further on, you make your way to the bosses chamber, but the door is guarded!')
print('A large skeleton with great portruding horns approaches carrying a colossal axe.')

print('Fight the Bosses minion: ', end='')
skeleton_champion = Enemy('Skeletal_Minotaur', 30, 2.5, 15)
main_character.take_turn(skeleton_champion)

print('You defeat the minotaur and prepare yourself for upcoming encoutner..')
print('Before you have time to prepare, the door swings open in a burst of ice!')

print('The Ice Wizard Challenges You: ', end='')
boss_enemy = Enemy('Ice Wizard', 25, 3, 30)
main_character.take_turn(boss_enemy)
print('END OF GAME. You Win!')
print('Press Enter to Close Game: ', end='')
input()


