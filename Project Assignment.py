"""
IT'S YONTIF! - Project Overview:

This program is an interactive, menu-based project that lets the user choose a Yom Tov,
learn about it, play a related game, and get music links.
The program is built using a Yontif class for the holidays, along with menus, loops,
 conditionals and user input.

"""

import random

class Yontif:
    def __init__(self, name):
        self.name = name

# Displays the menu for the current Yom Tov and returns the user's choice.
    def yontif_menu(self):
        print(f"""
What would you like to do?
1. Learn about {self.name}
2. Play a {self.name} game
3. Music for {self.name}
4. Exit
""")
        menu_choice = int(input("Your choice: "))
        return menu_choice


# Option 1 -Learn about the current Yom Tov
    def learn_about_yontif(self):
        print(f"Learn about {self.name}")
        if self.name == "Sukkos":
            print(f"{self.name} is here! Let's learn about the yontif!\nSukkos is a joyful Yontif celebrated on the 15th of Tishrei, when we dwell in a sukkah to remember the clouds of glory that protected Bnei Yisrael during their journey in the desert. \nWe take the arba minim—the etrog, lulav, hadassim, and aravot—and wave them in all directions, fulfilling the mitzvah and showing our gratitude to Hashem. \nIt is a time of simcha and closeness to Hashem, as we rejoice in His protection and blessings.")
        elif self.name == "Chanukah":
            print(f"{self.name} is here! Let's learn about the yontif!\nChanukah is the eight-day Yom Tov that celebrates the victory of the Chashmonaim over the Yevanim and the rededication of the Beis Hamikdash. \nThe central nes of the holiday is the miracle of the oil, which lasted eight days when there was only enough for one. \nEach night we light the menorah with the proper brachos, recite the special piyutim, and thank Hashem for His wonders. \nFamilies eat mitzvah foods fried in oil, like latkes and sufganiyot, play dreidel, and give gelt, making it a zissen and inspiring Yom Tov full of Torah, tefillah, and simchah.")
        elif self.name == "Purim":
            print(f"{self.name} is here! Let's learn about the yontif!\nPurim is the joyous Yom Tov that celebrates Hashem’s salvation of the Jewish people from Haman’s plot in Shushan, as recorded in Megillas Esther. \nOn this day, we read the Megillah, hear the story of Esther and Mordechai, and express our gratitude for Hashem’s hidden miracles. \nIt is a mitzvah to give mishloach manot to friends, matanos la’evyonim to the poor, and to enjoy a festive seudah. \nFamilies also wear costumes and make merry, celebrating Purim with simchah and remembering that Hashem is always watching over His people, even when His presence is hidden.")
        elif self.name == "Pesach":
            print(f"{self.name} is here! Let's learn about the yontif! \nPesach is the eight-day Yom Tov that commemorates Hashem’s redemption of the Jewish people from Mitzrayim, when He took us out with a strong hand and an outstretched arm. \nCentral to the holiday is the Seder, where we recount the story of yetzias Mitzrayim, say the Ma Nishtanah, and eat matzah, maror, and other symbolic foods to fulfill the mitzvos of the day. \nFamilies clean their homes of chametz, and we celebrate with mitzvah meals, songs, and Torah learning. \nPesach is a time of freedom, gratitude, and simchah, reminding us of Hashem’s ongoing care and miracles for Klal Yisrael.")

# Option 2 -Play a Game about the current Yom Tov
    def play_a_game(self):
        print (f"We are going to play a game about {self.name}!")
        if self.name == "Sukkos":
            print ("Let's shake the arba minim")
            while True:
                direction = random.choice(["North", "South", "East", "West"])
                print(f"Shake the minim to the {direction}!")
                player_input =input("Type the direction you are shaking.").strip().lower()
                if player_input == direction.lower():
                    print ("Great job!")
                else:
                    print("Whoops, wrong direction")

                again = input("Would you like to spin again? (y/n)")
                if again != "y":
                    print("Thank you for playing Shake the Arba Minim!")
                    break

        elif self.name == "Chanukah":
            coins = 10
            print ("Let's play Spin the Dreidel!!")
            print("You are starting with 10 coins")
            while True:
                input ("Press enter to spin the dreidel")
                dreidel = random.choice (["Nun", "Gimmel", "Hey", "Shin"])
                if dreidel == "Nun":
                    print ("Nun- nothing happens")
                elif dreidel == "Gimmel":
                    coins += 6
                    print ("Gimmel- You won 6 coins!")
                elif dreidel == "Hey":
                    coins +=3
                    print ("Hey- You won 3 coins!")
                elif dreidel == "Shin":
                    coins -= 2
                    print ("Shin- Oh no! You lose 2 coins!")

                print (f"Your number of coins is {coins}")
                again = input ("Would you like to shake again? (y/n)")
                if again != "y":
                    print ("Thank you for playing Spin the Dreidel!")
                    break

        elif self.name == "Purim":
            print("Let's play Costume Match!")

            costumes = {
            "Esther" : "crown",
            "Mordechai":"robe",
            "Haman": "hat",
            "Achashveirosh": "signet ring"
            }
            options_list = ["crown", "robe", "hat", "signet ring"]

            characters = list(costumes.keys())
            score = 0
            random.shuffle(characters)

            print(f"These are your options: {options_list}")

            for char in characters:
                answer = input(f"\n What goes on {char}?").strip().lower()
                if answer == costumes[char].lower():
                    print ("\nGreat job! You got it right")
                    score += 1
                else:
                    print("Sorry, wrong answer")

            print (f"\nGame Over! Your score is {score}/4")


        elif self.name == "Pesach":
            print("Let's play Find the Chametz!")
            items = ["Bread", "Matzah", "Cookies", "Cake", "Fruit", "Milk", "Eggs", "Pasta"]
            chametz_items = ["Bread", "Cookies", "Cake", "Pasta"]
            score = 0
            print("Here are the list of items:")
            for item in items:
                print (item)
            print ("Type yes if the item is chametz and type no if it is not chametz.")
            for item in items:
                answer = input(f"Is {item} chametz? (yes/no)")
                if (answer == "yes" and item in chametz_items) or (answer == "no" and item not in chametz_items):
                    print("Great job! You got it right!")
                    score +=1
                else:
                    print ("Oops! Wrong answer")

            print (f"\nGame Over! Your score is {score}")

# Option 3 -Music about the current Yom Tov
    def music(self):
        print(f"Let's play Music about {self.name} !")
        if self.name == "Sukkos":
            print ("https://www.chabad.org/multimedia/music_cdo/aid/7038470/jewish/Sukkot-Simchat-Torah-Songs.htm")

        elif self.name == "Chanukah":
            print ("https://mostlymusic.com/products/benny-friedman-it-sounds-like-chanukah")

        elif self.name == "Purim":
            print("https://mostlymusic.com/products/benny-friedman-it-sounds-like-purim")

        elif self.name == "Pesach":
            print ("https://www.chabad.org/search/results.asp?searchWord=Pesach+songs#gsc.tab=0&gsc.q=Pesach%20songs&gsc.page=1")


# Dictionary of Yomim Tovim
yontif_options ={
1: Yontif("Sukkos"),
2: Yontif("Chanukah"),
3: Yontif("Purim"),
4: Yontif("Pesach")
}

while True:
    print("""
Welcome to IT'S YONTIF! Which yontif would you like to choose? 
1. Sukkos
2. Chanukah
3. Purim
4. Pesach
""")

    choice = int(input("Your choice: "))
    if choice in yontif_options:
        yontif = yontif_options[choice]
        print(f"{yontif.name} is here!")
        break
    else:
        print("Oops! Invalid entry \nPlease pick one of the following options:")


# Main program loop. Lets the user chose a Yom Tov and navigate to its menu.
while True:
    menu_choice = yontif.yontif_menu()

    if menu_choice == 1:
        yontif.learn_about_yontif()
    elif menu_choice == 2:
        yontif.play_a_game()
    elif menu_choice == 3:
        yontif.music()
    elif menu_choice ==4:
        print("Thank you for playing ITS YONTIF!")
        break

    else:

        print("Oops! Invalid entry \nPlease pick one of the following options:")
