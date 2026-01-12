import os
import time
import datetime
import random

def memu():
    print('1. 게임시작')
    print('2. 랭킹보기')
    print('3. 규칙보기 (Help)')
    print('4. 관리자 모드')
    print('5. 종료')
    try:
        select = int(input())                                                   
        return select                                                           
    except :                                                          
        print('1~5까지 숫자를 입력하세요')     

def sel1():
    hard_sel =1
    while hard_sel :
        print('난이도를 입력하세요.')
        print('1) 쉬움')
        print('2) 보통')
        print('3) 어려움')
        try:
            hard = int(input())                                                   
            return hard                                                           
        except :                                                          
            print('1~3까지 숫자를 입력하세요')
def sel1_1(hard, filename):
    easy_1 = ['kiwi', 'plum', 'pear', 'lime', 'apple','melon','watermelon']
    normal_1 = ['pineapple','raspberry','blackberry', 'grape', 'mango']
    hard_1 = ['dragonfruit','blackcurrant', 'watermelon']
    if hard ==1:
        ward = random.choice(easy_1)
        rungame(ward, hard, filename)
    elif hard ==2:
        ward = random.choice(normal_1)
        rungame(ward, hard, filename)
    elif hard ==3:
        ward = random.choice(hard_1)
        rungame(ward, hard, filename)

def rungame(ward, hard, filename):
    count = 0
    user_answer_list = []
    show_ward = []
    #ward = 'apple'
    ward_list = list(ward)
    start_time = datetime.datetime.now()
    while 1:
        if count == 15:
            print('fail')
            break

        while len(show_ward) <len(ward):
            show_ward.append('_ ')
        for i in user_answer_list:
            if i in ward_list:
                for j in range(len(ward_list)):
                    if ward_list[j] == i:
                        show_ward[j] = i
        if show_ward == ward_list:
            print('clear')
            endtime = datetime.datetime.now()
            name = input('이름을 입력하세요')
            print(f'{name}')
            print(f'난이도 {hard}')
            print(f'{count}번 시도')
            print(f'소요시간 {endtime - start_time}')
            f = open(filename, 'a', encoding='utf-8')
            f.write(f"{name},{count},{hard},{endtime-start_time}\n")
            f.close()
            break
                
        print(show_ward)    
        #print(ward)
        print('영문 1글자를 입력하세요')
        print(f'{15-count}번 남았습니다')
        answer = input().lower()
        count += 1
        if len(answer) !=1:
            print('영문 1글자만 입력하세요')
            count -=1
        elif not answer.isalpha():
            print('영문 1글자만 입력하세요')
            count -=1
        elif answer in user_answer_list:
            print('이미 입력한 글자입니다.')
            count -= 1
        else:
            user_answer_list.append(answer)

def sel2(rank1 ,filename):
    ranking(rank1, filename)
    rank1.sort()
    print('행맨 게임 랭킹')
    for i in range(len(rank1)):
        print(f'{i+1}위 {rank1[i][1]}  시도횟수 : {rank1[i][0]}번  난이도 : {rank1[i][2]} 소요시간{rank1[i][3]}')
    rank1.clear()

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
        if len(parts) != 4:
            continue
        tries_str = parts[1].strip()
        name = parts[0].strip()
        hard = parts[2].strip()
        spend_time = parts[3].strip()
        if tries_str.isdigit():
            tries = int(tries_str)
            rank1.append([tries, name, hard,spend_time])
    return rank1

def sel4(filename):
    passward = input('비밀번호를 입력해주세요(비밀번호 1)')
    if passward =='1':
        run = 1                                                                     
        while run:                                                                  
            print('랭킹 초기화 y / n')                                              
            y_n = input().lower()                                                   
            if y_n == 'y':                                                          
                os.remove(filename)                                                   
                run = 0
                return
            elif y_n == 'n':
                print('초기화 취소')
                return
            else:
                print('y 또는 n 을 입력하세요')

def main():
        filename = 'ranking.txt'
        rank1 = []
        while 1:
            sel = memu()
            if sel ==1:
                hard = sel1()
                sel1_1(hard, filename)
                
            elif sel ==2:
                sel2(rank1,filename)
            elif sel ==3:
                print('행맨 게임입니다.')
            elif sel ==4:
                sel4(filename)
            elif sel ==5:
                print('게임종료')
                break
            else:
                print('1~5의 숫자를 입력하세요')

main()