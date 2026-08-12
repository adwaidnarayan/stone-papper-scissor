import random
n=int(input("enter the no of rounds"))
user1_s=0
user2_s=0
a=["stone","paper","scissor"]
for i in range(n):
  player1=input("player 1(stone/paper/scissor)")
  player2=random.choice(a)

  if player1 == player2:
    print("draw")
  elif(player1 == "stone" and player2 == "scissor") or \
      (player1 == "paper" and player2 == "stone") or \
      (player1 == "scissor" and player2 == "paper"):
      print("player 1 wins")
      user1_s+=1

  else:
    print("player 2 wins")
    user2_s+=1

if(user2_s>user1_s):
  print("final winner is player 2")
elif(user1_s>user2_s):
  print("final winner is player 1")
else:
  print("draw")