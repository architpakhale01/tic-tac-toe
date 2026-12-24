 # show the board  


def board():
  print(f"""{(position(0))} | {position(1)} | {position(2)}
{position(3)} | {position(4)} | {position(5)}
{position(6)} | {position(7)} | {position(8)} """)

def position(i):

 return 'X' if PlayerX[i] == 1 else ('O' if PlayerO[i] == 1 else i)

# 🚀 winning condition 

def win(PlayerX , PlayerO):
 conditionX = [sum(PlayerX[0:3]) , sum(PlayerX[3:6]) , sum(PlayerX[6:]) , sum(PlayerX[0:7:3]) , sum(PlayerX[1:8:3]) , sum(PlayerX[2:9:3]) , sum(PlayerX[0:9:4]) , sum(PlayerX[2:7:2])]

 conditionO = sum(PlayerO[0:3]) , sum(PlayerO[3:6]) , sum(PlayerO[6:]) , sum(PlayerO[0:7:3]) , sum(PlayerO[1:8:3]) , sum(PlayerO[2:9:3]) , sum(PlayerO[0:9:4]) , sum(PlayerO[2:7:2])

 if ( 3 in conditionX ) :
  print(" X won the match")
  return 1 


 elif ( 3 in conditionO ) :
  print(" O won the match ")
  return 0
 
 return 2

# 🤝 Condition for a draw 

def draw(PlayerX, PlayerO):

 checkdraw = (( 1 in PlayerX[0:3] and 1 in PlayerO[0:3]) and  ( 1 in PlayerX[3:6] and 1 in PlayerO[3:6]) and  ( 1 in PlayerX[6:] and 1 in PlayerO[6:]) and ( 1 in  PlayerX[0:7:3] and 1 in PlayerO[0:7:3]) and( 1 in PlayerX[1:8:3] and 1 in PlayerO[1:8:3]) and (1 in PlayerX[2:9:3] and 1 in PlayerO[2:9:3]) and (1 in PlayerX[0:9:4] and 1 in PlayerO[0:9:4]) and ( 1 in PlayerX[2:7:2] and 1 in PlayerO[2:7:2]))

 if checkdraw :
  print(" 🤝 Match  ended as draw ")
  return 1
 
 else:
  pass

          
  
PlayerX = [0 ,0 ,0 ,0 ,0 ,0 ,0 ,0 ,0 ]
PlayerO = [0 ,0 ,0 ,0 ,0 ,0 ,0 ,0 ,0 ]
turn = 1 #turn is 1 for x and 0 for O

# **WORKING OF GAME **
    
print(" WElcome to game ")

while(True):
 board()
 try :
    if(turn == 1):

     print((" X's Chance occured "))
     userinput = int(input(" Enter a Number : " ))
     if (userinput < 0 or userinput > 8) :
                    
    
      print(" ❌ Invalid Input ! Enter a valid number between 0 to 8 ")
      break

      # Ensuring that changes do not happen at position which is aldready assigned to either X or O when same position is selected again.
    
     elif(PlayerX[userinput]== 1 or PlayerO[userinput]==1):
             print(""" This number is aldready assigned .
             Enter a different number""")
     
     else:
      PlayerX[userinput] = 1
      draws = draw(PlayerX, PlayerO)
      if (draws == 1):
         break
      check = win(PlayerX , PlayerO)
      if (check != 2):
         break
      turn = not(turn)
   
    else:
  
      print(" O's Chance Occured ")
      userinput = int(input(" Enter a Number : " ))
  
      if (userinput < 0 or userinput > 8) :
         
         print(" ❌ Invalid Input ! Enter a valid number between 0 to 8 ")
         break
    
      

    # Ensuring that changes do not happen at position which is aldready assigned to either X or O when same position is selected again.
    

      elif(PlayerX[userinput]== 1 or PlayerO[userinput]==1):
        print(""" This number is aldready assigned .
        Enter a different number""")

      else:

         PlayerO[userinput] = 1
         draws = draw(PlayerX , PlayerO)
         if (draws == 1):
          break
         check = win(PlayerX , PlayerO)
         if (check != 2):
            break
         turn = not(turn)
  
 except ValueError:
   print(" ❎ Invalid Input ! Enter a valid number")
   
print(" Game has Finished ! ")
