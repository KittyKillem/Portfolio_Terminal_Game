import random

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
    print('You attack {enemy} for {dmg} damage. '.format(enemy=enemy.name, dmg = 3*self.strength))
    print(enemy.status())

  # Heal Yourself & Consume Potion Item
  def heal(self, store_target):

    if 'Potion' in self.items:

      self.current_hp += 5
      
      if self.current_hp > self.max_hp: self.current_hp = self.max_hp

      self.items['Potion'] -=1

      print('You used a potion! You have {count} left. You are at {hp} out of {maxhp} health'.format(count=self.items['Potion'], hp=self.current_hp, maxhp=self.max_hp))
      # Delete Last Potion From Inventory Dict
      if self.items['Potion'] == 0: self.items.pop('Potion')

    else:
      # Make Player Try Again When Out of Potions
      print('Out of potions! Try Something Else')
      self.take_turn(store_target)


  # Read Player Input and Take Turn Function
  def take_turn(self, target):

    action = input()
    
    if 'attack' in action.lower() or 'heal' in action.lower(): 

      if 'attack' in action.lower(): self.attack(target)
      else: self.heal(target)

    else: 

      print('Invalid input. Type \'attack\' or \'heal\'') 
      self.take_turn(target)

    if target.current_hp > 0: 

      target.attack_player()  
      self.take_turn(target)


print('What is your name? \n My name is: ', end='')

main_character = Player(input())


class Enemy:

  def __init__(self, name, max_hp, strength, xp_value):
    self.name = name
    self.max_hp = max_hp
    self.current_hp = max_hp
    self.strength = strength
    self.xp_value = xp_value
  
  def attack_player(self, player = main_character):

    player.current_hp -= self.strength
    print('{name} attacks! You take {damage} damage, and have {hp} health remaining'.format(name=self.name, damage=self.strength, hp=player.current_hp))
  
  def perish(self, player = main_character):

    player.xp += self.xp_value
    print('{name} is dead. You gained {xp} xp!'.format(name=self.name, xp=self.xp_value))

    if player.xp >= player.xp_max:
      player.xp -= player.xp_max
      player.level += 1
      player.xp_max += (3 + (player.level * 2))
      player.max_hp += 2
      player.current_hp = player.max_hp
      player.strength += 0.1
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

    elif c > 0: final_status = '{name} is bloodied.'.format(name=self.name)

    else: self.perish()
    
    return final_status




print('{name}, a goblin approaches!'.format(name=main_character.name))
first_goblin = Enemy('Goblin', 7, 1, 4)
main_character.take_turn(first_goblin)
print('Congratulations! Another goblin approaches..')