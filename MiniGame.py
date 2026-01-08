import random
import time


numberofletters = 7
guesses = 5

def compare_words(playerguess, correctAns):
    correct_letters = 0
    for i in range(len(playerguess)):
        if playerguess[i].upper() == correctAns[i+0]:
            correct_letters += 1
    return correct_letters

#j = 78
 # position of where WORD begins
#j = 32  # j = # of remaining chars/places
posRange = list(range(1, 32))   
wordStartPos = random.choice(posRange)

def remainChars():                  #                                                                            *
    posRange = list(range(1, 32))   # Word Position [1 2 3 4 5 6 7 8 9 10 11 12 13 14 15 16 17 18 19 20 21 22 | 23 24 25 26 27 28 29 | 30 31 32] _33_34_35_36_37_38_39_ = Reserved Space 33 - 39
    wordStartPos = random.choice(posRange) # i.e 23  ^ ---------------------- 22 ------------------------- ^     ^        7        ^    ^- 3 -^
    
    #leftRemainchar = 
    
    j = random.choice(posRange)
    
    return


def calcLeftchars():
    i = 0
    print(wordStartPos, "Starting Position of Word", (wordStartPos + 7), "Ending Position of Word") 
    while i < wordStartPos:
        i += 1 

    LeftChars = i - 1
    return LeftChars


def calcRightchars(): 
    RightChars = 39 - wordStartPos
    
    RightChars -= 7
    
    return RightChars

#linePos = wordPosition(j, posRange)
#print(linePos)
 
LeftChars = calcLeftchars()
RightChars = calcRightchars()

print(LeftChars, "Characters before Starting Word")
print(RightChars, "Characters before After Word")

firstReg = [1326, 1248, 1170, 1092, 1014, 936, 858, 780, 702, 624, 546, 468, 390, 312, 234, 156, 78]
secondReg = [1287, 1209, 1131, 1053, 975, 897, 819, 741, 663, 585, 507, 429, 351, 273, 195, 117, 39]
newlineReg = [1248, 1170, 1092, 1014, 936, 858, 780, 702, 624, 546, 468, 390, 312, 234, 156, 78]
charSet = ['!','@','#','$','%','^','&','*','(',')','_','+','-','=','/','*','.', '?', '"', ';', ':', '[', ']', '{', '}', '`', '~', '0']
regSet = ['0xF964','0XFA30','0xF970','0XFA3C','0xF97C','0XFA48','0xF988','0XFA54','0xF994','0XFA60','0xF9A0','0XFA6C','0xF9AC','0XFA78','0xF9B8','0XFA84','0xF9C4','0XFA90','0xF9D0','0XFA9C','0xF9DC','0XFAA8','0xF9E8','0XFAB4','0xF9F4','0XFAC0','0xFA00','0XFACC','0xFA0C','0xFAD8','0XFA18','0xFAE4','0XFA24','0xFAF0']
answerOptions =['PROVIDE', 'SETTING', 'CANTINA','CUTTING','HUNTERS','SURVIVE', 'HEARING','HUNTING','REALIZE','NOTHING','OVERLAP','FINDING', 'BINDING', 'GALLERY','ACCOUNT','ABILITY','ACCUSED','AGAINST','ARTICLE','BALANCE','BENEATH','BILLION','BURNING','CABINET','CAPITAL','CENTRAL','CENTURY','CHAPTER','CHICKEN','COLLECT','COMPANY','DEALING','DESKTOP','DISPLAY','DRAWING','EDITION','ELDERLY','EXPENSE','FEATURE','FINDING','FOREVER','FORTUNE','GENETIC','HEALTHY','HEARING','HISTORY','ILLNESS','INSTALL','KEEPING','KITCHEN','LICENSE','LOGICAL','MARRIED','MEANING','MENTION','MISSION','MUSICAL','NOTHING','OFFENSE','OPINION','PAINTED','PARKING','PASSAGE','PATIENT','PERCENT','PIONEER','PREDICT','PRESENT','PRINTER','PROBLEM','PROCESS','PROJECT','PUSHING','REALITY','RECEIVE','REGULAR', 'BALANCE', 'CAPTURE', 'DELIGHT', 'EMBRACE', 'FANTASY', 'GENUINE', 'HARVEST', 'IMAGINE', 'JOURNEY', 'KINDRED','LEADING', 'MYSTERY', 'NATURAL', 'OFFLINE', 'PASSION', 'QUALITY', 'RESPECT', 'STUDENT', 'TRIBUTE', 'UNCOVER','VICTORY', 'WEALTHY', 'ACCOUNT', 'BALLOON', 'CHARMED', 'DYNAMIC', 'EXPLORE', 'FOREIGN', 'GALLANT', 'HEALTHY','INSIGHT', 'JACKPOT', 'KEEPING', 'LEOPARD', 'MISSION', 'NETWORK', 'PACKAGE','QUARTER', 'ROCKETS', 'SUPPORT','TUNNELS', 'UPRIGHT', 'VINTAGE', 'WEATHER', 'WORKING', 'YOUNGER', 'ZIPPING', 'ABANDON', 'CALLING', 'DECODER','EVENING', 'FOUNDER', 'GRANTED', 'HUNTERS', 'IMPACTS', 'JACKETS', 'KITTENS', 'LANTERN', 'MARKING', 'NOTABLE','OPPOSER', 'PRINTER', 'QUICKEN', 'REFLECT', 'SHARING','TWISTER', 'USEABLE', 'VARIANT', 'WILDCAT', 'WINDING','YIELDED', 'ZAPPING', 'AMAZING', 'BENDING', 'CANYONS', 'DIGGING', 'ELEGANT', 'FALLING', 'GLIDING', 'HONESTY','ICEBERGS', 'JOKERED', 'KEYNOTE','LUXURIA', 'MEASURE', 'NIMBLED', 'OUTCOME', 'PICKING', 'QUIETLY', 'REVENGE','SERVANT', 'TACKLED', 'UNEARTH', 'VICIOUS', 'WEEKEND', 'WELDING', 'YARDAGE', 'ZEBRAIC', 'AIRLINE', 'BRAVERY','CIRCLES', 'DANCERS', 'EVASION', 'FACTORY', 'GIGGLES', 'HARMONY', 'INVADED', 'JUMPERS', 'KINDLES', 'LAWYERS','MENACES', 'NEITHER', 'OXYGENS', 'PAYOUTS', 'QUAINTS', 'RUNNING', 'SETTLED', 'TACTICS', 'UNCLEAN', 'VISIONS','WONDERY', 'WORRIES', 'YAWNING', 'ZESTFUL', 'ANOTHER', 'BORDERY', 'CLOSING', 'DROUGHT', 'EARNEST', 'FEATHER','GIMMICK', 'HANDLES', 'ISLANDS','JUNCTION', 'KNOCKED', 'LOOKING', 'MELODIC', 'NOTICED', 'OPENING', 'PREVENT','QUIRKED', 'REACTOR', 'SCULPTY', 'TEARING', 'UNSTUCK', 'VOTEDLY', 'WASTING', 'WISHFUL', 'YEARING', 'ZIPPING','ASSERTS', 'BASINED', 'CREEPER', 'DIVERSY', 'EXOTICS', 'FERVENT', 'GRIDDLE', 'HELPFUL', 'ILLEGAL', 'JOSTLED','KEELOVER', 'LIGGING', 'MIXTURE', 'NESTING', 'OVERLAP', 'PLACING', 'QUIZZED', 'RESCUED', 'SETTLER', 'THINKER','UNVEILS', 'VAGRANT', 'WARRIOR', 'WHITEST', 'YOUTHLY', 'ZOMBIFY', 'ARTWORK', 'BAGGAGE', 'CANTINA', 'DABBING','ELATION', 'FORGIVE', 'GLITTER', 'HOPPING', 'INHALED', 'JIGSAWS', 'KISSING', 'LEARNED', 'MISSING', 'NASTIER','OCEANIC', 'PAINTER', 'QUARTIC', 'RESOLVE', 'SPEAKER', 'TEACUPS', 'UNCHECK', 'VISIBLE', 'WHISTLE', 'WILLING']
quit_protocal = "QUIT" # Varialbe to terminate program
word1 = random.choice(answerOptions); word2 = random.choice(answerOptions); word3 = random.choice(answerOptions); word4 = random.choice(answerOptions); word5 = random.choice(answerOptions); word6 = random.choice(answerOptions); word7 = random.choice(answerOptions); word8 = random.choice(answerOptions); word9 = random.choice(answerOptions); word10 = random.choice(answerOptions); word11 = random.choice(answerOptions); word12= random.choice(answerOptions); word13 = random.choice(answerOptions); word14 = random.choice(answerOptions); word15 = random.choice(answerOptions); word16 = random.choice(answerOptions); word17 = random.choice(answerOptions); word18 = random.choice(answerOptions); word19 = random.choice(answerOptions); word20 = random.choice(answerOptions); word21 = random.choice(answerOptions); word22 = random.choice(answerOptions); word23 = random.choice(answerOptions); word24 = random.choice(answerOptions); word25 = random.choice(answerOptions); word26 = random.choice(answerOptions); word27 = random.choice(answerOptions); word28 = random.choice(answerOptions); word29 = random.choice(answerOptions); word30 = random.choice(answerOptions); word31 = random.choice(answerOptions); word32 = random.choice(answerOptions); word33 = random.choice(answerOptions); word34 = random.choice(answerOptions); word35 = random.choice(answerOptions); word36 = random.choice(answerOptions); word37 = random.choice(answerOptions); word38 = random.choice(answerOptions); word39 = random.choice(answerOptions); word40 = random.choice(answerOptions)
print("\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\033[32mA group of possible passwords will be displayed.\nYou must guess the password. You have at most 4 guesses. \nIf you are incorrect, you will be told how many letters in your guess are true. \nAlthough they must be in the correct order. \ntyp e [quit] at any point to terminate the program.\n\n")

print("\033[32mThis text is green.")

i = 1326
regI = 0

while   i > 0:         #i = 78

        if (i in newlineReg): #New Line Function
            print("")
                
        if (i in firstReg):     
            for char in regSet[regI]:
                print(char, end='', flush=True)
                time.sleep(0.01)
            regI += 1
            print("  ", end="")  
        
        elif (i in secondReg):
            print("  ", end="")   
                           
        if (i in secondReg):
            for char in regSet[regI]:
                print(char, end='', flush=True)
                time.sleep(0.01)
            regI += 1
            print("  ", end="")
          
        else:
            for char in random.choice(charSet):
                print(char, end='', flush=True)
                time.sleep(0.01)
        i -= 1
          


#       0xFA00   (@)#^/(*^&^@-.%^.++$!*-/%%$_&+.&+!_^#_@   0XFACC   _!%#(+$*&+_$&_+@.(!#+*/*&**)(
#       0xFA0C   _/*!&*=!=%.=.*%^*&+)^_-=.#_@+*$=_!^=@@#@$-**&*@(   0xFAD8   !%_^&*)./#+&.++*/&(^*=)*$-%(@#$)@$&&)# <38
#       0XFA18   */^=%*#!$*/-*$*@#-+@/!^/$#/#**!^-.*#_-@   0xFAE4   ---$*_=/.#/%^_=#_!+)(.))=%=_=$%$--#.!_  >>156
#       0XFA24   ^_*=..)-#@.*)&^!)@_^+^+!.^@#/_=+.+)+$*&   0xFAF0   .&^^/$_(((=/-*#!_((-&**%(!-$*%)!+-+=**
  
    


print("\n\nCompleted\n")
answer_options_for_hard_dif = [word1, word2, word3, word4, word5, word6, word7, word8, word9, word10, word11, word12, word13, word14, word15, word16, word17, word18, word19, word20, word21, word22, word23, word24, word25, word26, word27, word28, word29, word30, word31, word32, word33, word34, word35, word36, word37, word38, word39]

print("0x150  ^!(*$/+/->?"+word1+"/$_/*-?<?_|!#^?>##J/*   0x165   :}%./-!/_#%+!<>"+word2+"8/"+word3+"^)!")
print("0x151  (/)O!>})~</"+word4+"^+?!}|/^>/^*+."+word5+"   0x166   %#$^#/*!/}+>>"+word6+"($%.^._)!^$^^)")
print("0x152  "+word7+"!#%^..%^%!++_)-/**/-*"+word8+"#!%$   0x167   %#$^#/%$^"+word9+".^*(%<(^.*)($%.^._")
print("0x154  ^!(*$/+/->?"+word10+"/$_/*-?<?_|!#^?>##J/*   0x168   :}%./-!/_#%+!<>"+word11+"8/"+word12+"^)!")

correctAns = random.choice(answer_options_for_hard_dif)



#correctAns = random.choice(answer_options_for_easy_dif)
 

list1 = []
perm_list = ["_", "_", "_", "_", "_","_","_"]



### FUNCTION FOR WHITESPACE ####
## charSet = ['!','@','#','$','%','^','&','*','(',')','_','+','-','=','/','*','.']     17 TOTAL
##### 40 Characters per Line: *!/-O>??^(/J_*^)"+word11+"/$_(^$%.^)7!#(})    46 + 45
#################### 0x150  ^!(*$/+/->?"+word1+"/$_/*-?<?_|!#^?>##J/*   0x165   :}%./-!/_#%+!<>"+word2+"8/"+word3+"^)!
####################
#################### 0x150  ^!(*$/+/->?REALIZE/$_/*-?<?_|!#^?>##J/*   0x165   :}%./-!/_#%+!<>REALIZE8/REALIZE^)!  91 TOTAL

####### Example Function for Correct Letters:
#######    
##########
##########    numberofletters = 7
##########    guesses = 5
##########    
##########    def compare_words(playerguess, correctAns):
##########        correct_letters = 0
##########        for i in range(len(playerguess)):
##########            if playerguess[i].upper() == correctAns[i+0]:
##########                correct_letters += 1
##########                correct_letters += 1    return correct_letters 
##########    
#******** Needs function to chose a random character from charSet.
## After each increment, subtract from base: 91 TOTAL - 18 for   "0x150  .........   0x165   "  So, 73.
##
##    Function
##      add 'register':  "0x150   "
##
##
##          while:    i > 0         i = 39
##              print(random.choice(charSet))
##              i -= 1
##
##              For After: "0x150  ^!(*$/+/->?REALIZE/$_/*-?<?_|!#^?>##J/*"
## 
##                  print("   ")  < whitepace    >> "   0x165   ........."
##
##                  **** Set random number for start of wordN
###                     i.e     0x159   ^#(#&^$*_(+))     < 13 characters
##                              0x159   ^#(#&^$*_(+))REACTOR     < input answerOptions choice
##                          **** subtract from remaining character slots  *** keep other answerOptions in mind if used. One line may have multiple words.
## 
##
#########  FUNCTION TO DISPLAY ANSWER OPTIONS 
#########
#############
#############
################### ^ Print: firstReg > WhiteSpace > charSet[!@#$>...] & answerOption > WhiteSpace > secondReg > WhiteSpace > charSet[!@#$>...] & answerOption >         /n
###################              ^           ^                  ^           ^               ^            ^            ^                  ^            ^             
##############                0xFA00                  (@)#^/(*^&^@-.%^(#%)REALIZE$#^#                 0XFACC                   _!%#(+$)^&#)%*^$()^BINDING+@.(!#+*/*&**)(    /n
##############                0xFA0C                  +)^_-=.#_MEANING@@#@$-**&*@()^&                 0xFAD8                   !%_^&*)./#PREDICT@$&&))>%#_^#$^@++*%*-/?^    /n
#############
#############
#############         
#############
############# 
#############
#############
#############
#############
#############
#############
#############         
#############       * Set Random Interval for when WORD appears
#############                   - Allow a MAX of 2 WORDS per charSet
#############           ^ Set i = 78
#############           ^ Set random(wordPos)
#############
#############           * 
#############
#############
#############
#############
#############
#############
#############
#############
#############
#############
#############
#############
#############
#############
#############
#############
#############
#############
#############
#############
#############
#############
#############

while guesses > 0:
    
        if guesses > 0:
            playerguess = input('\nEnter Password (' + str(guesses) + ' Guesses Remaining) >')
            if playerguess.upper() == quit_protocal:
                print("Program Terminated")
                guesses = 0
                break
           
            guesses = guesses -1

            if len(playerguess) != 7:
                while len(playerguess) != 7: #######################
                    playerguess = input("Invalid Password Length For ["+playerguess.upper()+"] Try Again> ")
                    if playerguess.upper() == quit_protocal:
                        print("Program Terminated")
                        guesses = 0
                        break
            
            correct_letters = compare_words(playerguess, correctAns)


            if playerguess[0].upper() == correctAns[0]:
                list1 += correctAns[0]
            else:
                list1 += "_"

            if playerguess[1].upper() == correctAns[1]:
                list1 += correctAns[1]
            else:
                list1 += "_"

            if playerguess[2].upper() == correctAns[2]:
                list1 += correctAns[2]
            else:
                list1 += "_"

            if playerguess[3].upper() == correctAns[3]:
                list1 += correctAns[3]
            else:
                list1 += "_"

            if playerguess[4].upper() == correctAns[4]:
                list1 += correctAns[4]
            else:
                list1 += "_"

            if playerguess[5].upper() == correctAns[5]:
                list1 += correctAns[5]
            else:
                list1 += "_"

            if playerguess[6].upper() == correctAns[6]:
                list1 += correctAns[6]
            else:
                list1 += "_"


            if list1[0] != "_":
                perm_list[0] = list1[0]

            if list1[1] != "_":
                perm_list[1] = list1[1]

            if list1[2] != "_":
                perm_list[2] = list1[2]

            if list1[3] != "_":
                perm_list[3] = list1[3]

            if list1[4] != "_":
                perm_list[4] = list1[4]

            if list1[5] != "_":
                perm_list[5] = list1[5]

            if list1[6] != "_":
                perm_list[6] = list1[6]

######################## CORRECT answerOptions POSITION TEMPLATE ########################
            print(correct_letters, "/", numberofletters, "Correct ", perm_list, "\n")
            list1 = []
            #guesses = guesses -1

##################### WIN CONDITION : EXITS PROGRAM #####################
        if playerguess.upper() == correctAns:
            print(f'\nPassword <[' + str(correctAns)+"]> SUCCESSFUL\n")
            break

##################### LOSS CONDITION : EXITS PROGRAM #####################
        if guesses == 0:
         print('Login Unsuccessful.') 
         print(correctAns, "Is The Correct Login")
         break








#while   i > 0:         #i = 78
#        if (i == 78):
#            print("0x159   ", end="")         
#        if (i == 39):
#            print("   0x169   ", end="")
#        else:print(random.choice(charSet), end="")
#        i -= 1;

#print("   0x169   ", end="")
#d = 39
#while   d > 0:         #i = 39
        #print(random.choice(charSet), end="")
        #d -= 1