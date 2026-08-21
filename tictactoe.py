import numpy as n

board=[" "," "," "," "," "," "," "," "," "]
moves1=[]
moves2=[]
f=1
def getmove(p):
    print(f"\nPlayer {i}, enter your move")
    x=int(input(" :"))
    if(board[x-1]!=" " or x<0&x>9):
        print('\n\Cant place. Use valid input')
        getmove(i)
    else:
        if i==1:
            moves1.append(x)
            board[x-1]="X"
        else:
            moves2.append(x)
            board[x-1]="0"
layout=n.array(([1,2,3],[4,5,6],[7,8,9]))
print("Use the following layout \n",layout)
i=1
while(" " in board):
    getmove(i)
    for j in range(9):
        print(board[j], end=" ")
        if(j==2 or j==5):
            print()

    winCondition=[[1,2,3],[4,5,6],[7,8,9],[1,4,7],[1,5,9],[3,5,7],[2,5,8],[3,6,9]]
    for a in winCondition:
        for b in a:
            if (i==1&(b not in moves1)&(len(moves1)>2) or i==2&(b not in moves2)&(len(moves2)>2)):
                f=0
                break
           
    if(f==1):
        print(f"Player{i} Wins")
        break            
    if i==1:
        i+=1
    else:
        i-=1

    #### Does not work good currently :(

