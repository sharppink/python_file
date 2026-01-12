import random

win = 0
def memu():
    print('1) 단판 게임  2) 3판 2선승제 3)묵찌빠 4)게임 종료')
    game_type = int(input())
    return game_type

def game():
    c = ['가위', '바위', '보']
    b = ['바위', '보', '가위']
    print('가위 바위 보')
    user = input()
    a = random.choice(c)
    print(a)

    if user == a:
        win = 0
        return win        
    else :
        for i in range(3):
            if user == b[i]:
                if a == c[i]:
                    win = 1
                    return win
                else:
                    win = -1
                    return win

def rock_win(win):
    if win == 1:
        print('가위바위보 승리')
    elif win == -1:
        print('가위바위보 패배')
    else:
        print('가위바위보 무승부')

muk = 1
game_win = 1
while 1:
    select = memu()
    if select == 1:
        win = game()
        rock_win(win)

    elif select == 2:
        win_count = 0
        defu_count = 0
        game_end = 1
        while game_end:
            win = game()
            if win == 1:
                win_count += 1
            elif win == -1:
                defu_count += 1

            if win_count ==2:
                print('3판 2선승제 승리')
                game_end = 0
            elif defu_count ==2:
                print('3판 2선승제 패배')
                game_end = 0
    elif select ==3:
        while game_win:
            win = game()
            if win != 0:
                game_win = 0
                
                while muk:
                    if win ==1:
                        win = game()
                        if win ==0:
                            print('묵찌빠 승리')
                            muk = 0
                    elif win == -1:
                        win = game()
                        if win == -1:
                            print('묵찌빠 패배')
                            muk = 0
    elif select ==4:
        print('게임 종료')
        break