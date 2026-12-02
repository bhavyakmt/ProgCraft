import json
from data import *

def load_game():
    with open(".vscode\\projects\\PROGCRAFT\\save.json", "r") as file:
        save = json.load(file)

    return save


def save_game(save):
    with open(".vscode\\projects\\PROGCRAFT\\save.json", "w") as file:
        json.dump(save, file, indent=4)

while True:
    

    #introduction
    save = load_game()

    print("="*10,"ProgCraft","="*10)
    print("1.Start Game\n2.How to Play\n3.Exit")

    introduction=int(input("Enter choice : "))

    if introduction==1:
        while True:
            print("-"*12)
            inpp=input("continue <- ")
            print("-"*12)
        
            print("-"*70)
            print("WELCOME\n" \
            "1.Inventory\n" \
            "2.Stats\n" \
            "3.Sell\n" \
            "4.Mine\n" \
            "5.Chop Logs\n" \
            "6.Shop\n" \
            "7.Reset Game\n" \
            "8.Exit")
            print("-"*70)

            choice=int(input(">>> ")) 

            # IF PLAYER WANTS TO VIEW HIS INVENTORY
            if choice==1:
                print("-"*15)
                print("Inventory")
                print("-"*15)

                for item, amount in save["inventory"].items():
                    print(f"{item:<15} : {amount}")

            #IF PLAYER WANTS TO SEE HIS STATS
            elif choice==2:
                print("Money : ",save["money"])
                print("XP : ",save["xp"])
                print("Currect pickaxe : ",save["pickaxe"])
                print("Currect axe : ",save["axe"])
                print("Pickaxe durability : ",save["pickaxe_durability"])
                print("Axe durability : ",save["axe_durability"])

            #IF PLAYER WANTS TO SELL
            elif choice==3:
                while True:
                    
                    save = load_game()
                                    
                    print("-"*10)
                    print("Your Inventory :-\n",save["inventory"])
                    print("-"*10)

                    sellin=input("what do u wanna sell? : ").title()
                    amt=int(input("Enter amount : "))

                    if amt>save["inventory"][sellin]:
                        
                        print("you are short by",amt-save["inventory"][sellin],sellin)

                    else:
                        save["inventory"][sellin]-=amt
                        save["money"]+=money[sellin]*amt

                        save_game(save)

                        print("You successfully sold",amt,sellin)
                        print("balance = ",save["money"])

                        con1=input("continue selling (y/n) : ")

                        if con1=="y":
                            continue
                        else:
                            break


            #IF USER WANTS TO MINE
            elif choice==4:
                save = load_game()

                while True:
                    print("-"*20)
                    print("Your currect tools are : ")
                    print("Currect pickaxe : ",save["pickaxe"])
                    print("Pickaxe durability : ",save["pickaxe_durability"])
                    print("Axe durability : ",save["axe_durability"])
                    print("-"*20)
                    print("Cave :-\n", [item for item in inventory.keys() if "Log" not in item])
                    print("-"*30)

                    minin=input("What would you like to mine gng : ").title()
                    amt2=int(input("Enter amount : "))

                    if minin in wood_pickaxe:
                        
                        if save["pickaxe_durability"] >= amt2:
                            save["pickaxe_durability"] -= amt2
                            save["inventory"][minin] += amt2
                            save["xp"] += xp[minin] * amt2

                            save_game(save)

                            choice2 = input("continue mining (y/n) : ")

                            if choice2 == "y":
                                continue
                            else:
                                break

                        else:
                            print("Your pickaxe is damaged! pls buy a new one")

                    #STONE TEIR
                    elif (minin in stone_pickaxe) and (minin not in wood_pickaxe):
                        if save["pickaxe"].lower()=="wood":
                            print("Only Stone (or higher) tier can break)",minin)
                        else:
                            if save["pickaxe_durability"]>=amt2:
                                save["pickaxe_durability"]-=amt2
                                save["inventory"][minin] += amt2
                                save["xp"] += xp[minin] * amt2

                                save_game(save)

                                choice2=input("continue mining (y/n) : ")
                                if choice2=="y":
                                    continue
                                else:
                                    break
                            else:
                                print("Your pickaxe is damaged! pls buy a new one")


                    # IRON TIER ORES
                    elif (minin in iron_pickaxe) and (minin not in stone_pickaxe):

                        if save["pickaxe"].lower() in ["wood", "stone"]:
                            print("Only Iron (or higher) tier can break", minin)

                        else:
                            if save["pickaxe_durability"] >= amt2:
                                save["pickaxe_durability"] -= amt2
                                save["inventory"][minin] += amt2
                                save["xp"] += xp[minin] * amt2

                                save_game(save)

                                choice5=input("continue mining (y/n) : ")

                                if choice5=="y":
                                    continue
                                else:
                                    break

                            else:
                                print("Your pickaxe is damaged! pls buy a new one")
                                    
                    # DIAMOND TIER ORES
                    elif (minin in diamond_pickaxe) and (minin not in iron_pickaxe):

                        if save["pickaxe"].lower() in ["wood", "stone", "iron"]:
                            print("Only Diamond (or higher) tier can break", minin)

                        else:
                            if save["pickaxe_durability"] >= amt2:
                                save["pickaxe_durability"] -= amt2
                                save["inventory"][minin] += amt2
                                save["xp"] += xp[minin] * amt2

                                save_game(save)

                                choice6=input("continue mining (y/n) : ")

                                if choice6=="y":
                                    continue
                                else:
                                    break

                            else:
                                print("Your pickaxe is damaged! pls buy a new one")

            

            #IF PLAYER WANTS TO CHOP SOME LOGS
            elif choice==5:
                print("-"*40)
                print("Currect axe : ",save["axe"])
                print("Axe durability : ",save["axe_durability"])
                print("-"*40)
                print("Forest :-\n",wood_axe)
                print("-"*40)

                choice3=input("which log would you like to chop gng : ").title()
                amt3=int(input("enter amount : "))

                if save["axe_durability"]>=amt3:
                    save["inventory"][choice3] += amt3
                    save["xp"] += xp[choice3]*amt3
                    save["axe_durability"] -= amt3

                    save_game(save)

                else:
                    print("Your axe is damaged! pls buy a new one gng")

            #IF PLAYER WANTS TO buy PRODUCTS :-
            elif choice==6:
                inp=input("continue...")
                print("-"*50)
                print("1. Buy Pickaxe")
                print("2. Buy Axe")
                print("3. Repair pickaxe")
                print("4. Repair axe")
                print("5. Back")
                print("-"*50)

                choice4=int(input(">>>"))

                if choice4==1:
                    print("-"*25)
                    print("PICKAXE SHOP")
                    print("-"*25)

                    for pickaxe, cost in pickaxe_cost.items():
                        print(f"{pickaxe:<10} : ${cost}")

                    inp=input("which pickaxe would you like to buy gng : ").title()

                    if pickaxe_power[save["pickaxe"]]>=pickaxe_power[inp]:
                        print("You already have (the same/ better) pickaxe LOL")
                    else:

                        if pickaxe_cost[inp]>save["money"]:
                            print("Sorry! you cannot afford this yet.")
                        else:
                            save["pickaxe"]=inp
                            save["pickaxe_durability"]=pickaxe_durability[inp]
                            save["money"]-=pickaxe_cost[inp]

                            save_game(save)
                            

                elif choice4==2:
                    print("-"*25)
                    print("AXE SHOP")
                    print("-"*25)

                    for axe, cost in axe_cost.items():
                        print(f"{axe:<10} : ${cost}")

                    inp=input("which axe would you like to buy gng : ").title()

                    if axe_power[save["axe"]] >= axe_power[inp]:
                        print("You already have (the same/ better) axe LOL")

                    else:

                        if axe_cost[inp] > save["money"]:
                            print("Sorry! you cannot afford this yet.")

                        else:
                            save["axe"] = inp
                            save["axe_durability"] = axe_durability[inp]
                            save["money"] -= axe_cost[inp]

                            save_game(save)
                            

                            print("Successfully bought", inp, "Axe!")

                elif choice4==3:

                    max_durability = pickaxe_durability[save["pickaxe"]]

                    if save["pickaxe_durability"] == max_durability:
                        print("Your pickaxe is already fully repaired!")

                    else:

                        missing = max_durability - save["pickaxe_durability"]
                        repair_cost = missing * 2

                        print("Repair Cost =", repair_cost)

                        if repair_cost > save["money"]:
                            print("Not enough money!")

                        else:
                            save["money"] -= repair_cost
                            save["pickaxe_durability"] = max_durability

                            save_game(save)
                            

                            print("Pickaxe repaired successfully!")

                elif choice4==4:

                    max_durability = axe_durability[save["axe"]]

                    if save["axe_durability"] == max_durability:
                        print("Your axe is already fully repaired!")

                    else:

                        missing = max_durability - save["axe_durability"]
                        repair_cost = missing * 2

                        print("Repair Cost =", repair_cost)

                        if repair_cost > save["money"]:
                            print("Not enough money!")

                        else:
                            save["money"] -= repair_cost
                            save["axe_durability"] = max_durability

                            save_game(save)
                            

                            print("Axe repaired successfully!")

            #IF THE PLAYER WANTS TO RESET HIS DATA
            elif choice==7:
                conf=input("are you sure ? (y/n) : ")

                if conf=="y":

                    save["money"] = 0
                    save["xp"] = 0

                    save["pickaxe"] = "Wood"
                    save["axe"] = "Wood"

                    save["pickaxe_durability"] = 12
                    save["axe_durability"] = 12

                    for item in save["inventory"]:
                        save["inventory"][item] = 0

                    save_game(save)

                    print("Data reset successfully!")

                else:
                    print("Reset cancelled.")
                             

            elif choice==8:
                print("Thank you for playing")
                exit()


    elif introduction==2:
            with open("C:\\Users\\Bhavy\\OneDrive\\Desktop\\Coding\\python VSC\\.vscode\\projects\\PROGCRAFT\\READMEBRO.txt", "r") as file:
                print(file.read())
                continue
                

    else:
        exit()