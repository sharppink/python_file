import random

def memu():
    save = []
    run = 1
    while run:
        lotto = []
        print('1) 추첨 2) 이력 보기 3) 수동선택 4)종료')
        select = int(input())
        if select == 1:
            sel1(save, lotto)
        elif select == 2:
            sel2(save)
        elif select ==3:
            sel3(save, lotto)
        elif select ==4:
            run = 0
            print('종료')
        else:
            print('1~4 사이의 숫자를 입력하세요.')

def sel1(save, lotto):
    while len(lotto) < 6:
        a = random.randint(1,45)
        if a not in lotto:
            lotto.append(a)
            lotto.sort()
    print(lotto)
    save.append(lotto)

def sel2(save):
    j =1
    for i in save:
        print(f'{j}회 : {i}')
        j += 1

def sel3(save, lotto):
    print('수동 선택')
    print(len(lotto))
    while len(lotto) < 6:
            print('1 ~ 45의 숫자를 입력하세요 (0입력시 부족한 개수 자동 채우기)')
            a = int(input())
            if a>=1 and a<45:
                if a not in lotto:
                    lotto.append(a)
                    print(lotto)
                    print(f'{len(lotto)}개 입력 됨')
                    if len(lotto) ==6:
                        sel1(save, lotto)
            elif a ==0:
                sel1(save, lotto)

memu()