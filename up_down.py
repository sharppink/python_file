import random
import os       

def ranking(rank1,filename):
    if not os.path.exists(filename):
        f = open(filename, 'w', encoding = 'utf-8')
        f.close()

    f = open(filename, 'r', encoding = 'utf-8')
    lines = f.readlines()
    f.close()                                                                     

    for line in lines:
        line = line.strip()
        if line == "":
            continue

        parts = line.split(",")  
        if len(parts) != 3:
            continue

        tries_str = parts[1].strip()
        name = parts[0].strip()
        hard = parts[2].strip()

        if tries_str.isdigit():
            tries = int(tries_str)
            rank1.append([tries, name, hard])
    return rank1


def memu():                                                                     #메뉴 
    print('1) 게임 시작  2) 랭킹 보기  3) 도움말 4) 관리자 모드 5) 게임 종료')  #사용자가 1~5의 정수를 입력할 수 있도록 각 숫자의 기능 표시
    try:
        select = int(input())                                                   #메뉴에 1~5의 정수만 있기 떄문에 int(input())을 사용하여 숫자 입력
        return select                                                           #숫자를 다름 함수에서 사용 가능하도록 return을 통해서 밖으로 빼줌.
    except ValueError:                                                          #정수형이 아닌경우 다시 입력 할 수 있도록 숫자 범위 제시
        print('1~5까지 숫자를 입력하세요') 

def game(rank1, filename):                                                                #메인 게임
    run = 1                                                                     #run에 1을 넣어서 run의 값을 바꾸지 않으면 계속 실행 되도록하기 위함.
    while run:                                                                  #잘못된 입력을 넣어도 프로그램이 종료되지 않도록 하기 위해서 while문 사용
        print('난이도 입력 a,b,c (d 메뉴로 이동)')
        hard = input().lower()                                                  #대문자 입력시 오류가 나지 않고 실행하기 위한 lower
        if hard =='a':                                                          #사용자가 난이도를 a로 잘 입력한 경우
            num = random.randint(1,2)                                           #1~50 사이의 값이 num에 넣어지도록 설정
            print('숫자 범위 1~50')
            run = 0                                                             #난이도 선택이 a,b,c,d로 잘 선택이 된 경우 while문을 탈출 할 수 있도록 run 값에 0 
        elif hard == 'b':
            num = random.randint(1,100)
            print('숫자 범위 1~100')
            run = 0
        elif hard == 'c':
            num = random.randint(1,500)
            print('숫자 범위 1~500')
            run = 0
        elif hard == 'd':                                                       #사용자가 d를 입력시 다시 메뉴로 나가게하기 위해 return을 통한 game()함수 종료
            return
        else:                                                                   #사용자가 범위 밖의 값을 입력 시 다시 설명
            print('a, b, c 중 하나를 입력하세요 (d 메뉴로 이동)')    
    answer = 0                                                                  #사용자가 업다운 게임에서 정답을 입력을 위한 변수 선언
    count = 0                                                                   #사용자의 기록 측정을 위한 변수 선언
    while answer != num:                                                        #정답이 틀려도 게임이 끝나지 않게 하기 위한 while 사용
        print('숫자 입력')
        try:
            answer = int(input())                                               #사용자의 정답 입력 값 받기
        except:
            print('숫자를 입력하셔야합니다.')                                   #사용자가 숫자가 아닌 값을 입력한 경우
            count -1                                                            #숫자값이 아니기 때문에 기록이 오르지 않도록 하기 위한 -1
            continue
        count += 1                                                              #기록 +1
        if num > answer:                                                        #정답과 사용자의 정답 입력을 비교하여 up down 출력
            print('up')
        elif num < answer:
            print('down')
        elif num == answer:                                                     #사용자의 정답 입력이 정답과 같은경우
            print('정답, 이름 입력')                                            
            name = str(input())                                                 #사용자의 기록을 저장하기 위한 이름 입력받기
            print(f'{count}번 시도 {name}')
            f = open(filename, 'a', encoding='utf-8')
            f.write(f"{count},{name}\n")
            f.close()
            return rank1                                                        #함수 종료시에도 값이 저장이 가능하도록 return
        
def admin(rank, filename):                                                                #관리자모드
    run = 1                                                                     #run에 1을 넣어서 while문이 계속 돌아가도록
    while run:                                                                  #사용자가 제대로된 값을 입력 할 때까지 입력을 받기 위한 while
        print('랭킹 초기화 y / n')                                              
        y_n = input().lower()                                                   #대문자로 입력시에도 코드가 수행이 가능하도록 lower
        if y_n == 'y':                                                          
            os.remove(filename)
            rank =[]                                                        # y 입력시 랭킹을 초기화
            run = 0
            return rank
        elif y_n == 'n':
            print('초기화 취소')
            return rank
        else:
            print('y 또는 n 을 입력하세요')

def rank(rank1, filename):
    ranking(rank1,filename)
    rank1.sort()
    print('업다운 게임 랭킹')
    for i in range(len(rank1)):
        print(f'{i+1}위 {rank1[i][1]}           {rank1[i][0]}')
    rank1.clear()
    return rank1
            
def main():
    rank1 = []
    filename = 'ranking.txt'                                                    #만들어진 모든 함수를 한번에 넣고 이용하기 위한 main함수
    while 1:                                                                    #잘못된 값을 입력해도 다시 입력 받을 수 있도록 while문 이용
        select = memu()
        if select == 1:
            rank1 = game(rank1, filename)
        elif select ==2:
            rank(rank1, filename)
        elif select ==3:
            print('업앤다운 게임 입니다.')
        elif select ==4:
            admin(rank1, filename)
        elif select ==5:
            print('게임종료')
            break
        else:
            print('1~5까지 숫자를 입력하세요')

main()                                                                     #main함수 실행