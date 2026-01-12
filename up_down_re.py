import random

rank1 = ['test1', 5, 'test2', 3]

def memu():
    print('1) 게임 시작  2) 랭킹 보기  3) 도움말 4) 관리자 모드 5) 게임 종료')
    try:
        select = int(input())
        return select
    except ValueError:
        print('1~5까지 숫자를 입력하세요')

def game(rank1):
    run = 1
    while run:
        print('난이도 입력 a,b,c (d 메뉴로 이동)')
        hard = input().lower()
        if hard =='a':
            num = random.randint(1,5)
            run = 0
        elif hard == 'b':
            num = random.randint(1,100)
            run = 0
        elif hard == 'c':
            num = random.randint(1,500)
            run = 0
        elif hard == 'd':
            return
        else:
            print('a, b, c 중 하나를 입력하세요 (d 메뉴로 이동)')
    
    answer = 0
    count = 0
    while answer != num:
        print('숫자 입력')
        try:
            answer = int(input())
        except:
            print('숫자를 입력하셔야합니다.')
            count -1
            continue
        
        count += 1

        if answer == int:    
            if num > answer:
                print('up')
            elif num < answer:
                print('down')
            elif num == answer:
                print('정답, 이름 입력')
                name = str(input())
                print(f'{count}번 시도')
                rank1.append(name)
                rank1.append(count)
                return rank1
        
def admin(rank):
    run = 1
    while run:
        print('랭킹 초기화 y / n')
        y_n = input().lower()
        if y_n == 'y':
            rank.clear()
            run = 0
        elif y_n == 'n':
            print('초기화 취소')
            run = 0
        else:
            print('y 또는 n 을 입력하세요')


def rank(rank1):
    rank_arr = []
    for i in range(len(rank1)):
        if type(rank1[i]) == int:
            rank_arr.append(rank1[i])
            rank_arr.sort()
    l = 1   
                  
    for j in rank_arr:
        for k in range(len(rank1)):
            if j == rank1[k]:
                print(f'{l}위 {rank1[rank1.index(j) - 1]}     {rank1[rank1.index(j)]}번')
                l += 1

            
def main(rank1):
    while 1:
        select = memu()
        if select == 1:
            rank1 = game(rank1)
        elif select ==2:
            rank(rank1)
        elif select ==3:
            print('업앤다운 게임 입니다.')
        elif select ==4:
            admin(rank1)
        elif select ==5:
            print('게임종료')
            break

main(rank1)