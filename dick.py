#리스트 1차원 2차원
#딕셔너리
person = {'name1': '홍길동', 'age': 22, 's':[1,2,3]}
print(person)
print(person['name1'])

student = {'name': '김재관', 'age': 27, 'grade': 3}
print('이름: ',student['name'])

person['name1'] = 'asd'
person['이름'] = '김재관' #추가 가능
person['age'] = 26  #변경 가능
print(person)

for k in person:
    print(k)        #k 번째 key
    print(person[k])#k 번째 value

#여러 학생 정보 관리
student = [
    {'name': '민수', 'score': 80},
    {'name': '성민', 'score': 60},
    {'name': '은혁', 'score': 70}
]
for s in student:
    print(s['name'], s['score'])    #리스트 반복문

total = 0
for s in student:
    total += s['score']
print('평균 점수:', total/len(student))

student = {'name': '김재관', 'age': 27, 'grade': 3}
if student['grade'] >= 3:
    student['result'] = '우수 학생'

else:
    student['result'] = '보통 학생'

print(student)
#keys / value/ items

print(person.keys())
print(person.values())
print(person.items())

for k, v in person.items(): # k 키 v value
    print(k, v)

#딕셔너리 메서드
#값 가져오기
print(person.get('age'))
print(person.get('name1'))
#print(person.get('age', '-'))
print(person)
#값 추가/ 갱신
print(person.update({'age': 22, 'city': 'seoul'})) #값 추가 /갱신 프린트 none
print(person)
#값 삭제 1
a = person.pop('s')
print(a)
print(person)
#값 삭제 - 완전 삭제
del person['이름'] #해당 키 삭제
print(person)

#마지막 요소 삭제 - popitem()
k,v = person.popitem()
print(k,v)
print(person)
#전체 삭제 clear()
#person.clear()
print(person)
print(len(person)) #정수로 반환
#포함 여부 (키 기준) in
print('name1' in person)
print('age' in person)