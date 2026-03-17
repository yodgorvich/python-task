
#  my_list[0] = 200
# print(my_list)

# spmle_list =  ['abs','xyz','aba','1221']

# cnt = 0
# for char in sample_list:
#  if char[0]==char[-1]:
# cnt = cnt + 1

# print(cnt)


    

    
# list = [x for x in range(10,1000,10)]
# print(list)

# list = [10, 20, 30, 40, 50, 60, 70, 80, 90, 100, 110, 120, 130, 140, 150, 160, 170, 180, 190,
#          200, 210, 220, 230, 240, 250, 260, 270, 280, 290, 300, 310, 320, 330, 340, 350, 360,
#            370, 380, 390, 400, 410, 420,  440, 450, 460, 470, 480, 490, 500, 510, 520, 530,
#              540, 550, 560, 570, 580, 590, 600, 610, 620, 630, 640, 650, 660, 670, 680, 690, 700,
#                710, 720, 730, 740, 750, 760, 770, 780, 790, 800, 810, 820, 830, 840, 850, 860, 870,
#                  880, 890, 900, 910, 920, 930, 940, 950, 960, 970, 980, 990]

# cnt = 0
# for x in list:
#    if x % 10 !=0:
#         cnt = cnt + 1
# print(cnt)

# list1 = [10, 20, 30, 40, 50, 60, 70, 80, 90, 100, 110, 120, 130, 140, 150, 160, 170, 180, 190,
#          200, 210, 220, 230, 240, 250, 260, 270, 280, 290, 300, 310, 320, 330, 340, 350, 360,
#            370, 380, 390, 400, 410, 420, 440, 450, 460, 470, 480, 490, 500, 510, 520, 530,
#              540, 550, 560, 570, 580, 590, 600, 610, 620, 630, 640, 650, 660, 670, 680, 690, 700,
#                710, 720, 730, 740, 750, 760, 770, 780, 790, 800, 810, 820, 830, 840, 850, 860, 870,
#                  880, 890, 900, 910, 920, 930, 940, 950, 960, 970, 980, 990]

# for i in range(0,len(list1)):
#     if list1[i-1] + 10 != list1[i] and i>0:
#         print(list1[i], list1[i-1])


# list1 = list()
# print(list1)
# list1.append(5)
# print(list1)

# list1 = list('hello') 
# print(list1)

# list1 = list()
# list1.append(5)
# list1.append([3,4,2])
# print(list1)


# list1 =  [2,3,4,2,3,4,2,2]
# print(list1.count(2))
# print(len(list1))

# list1 = [2,3,4]
# print(list(reversed(list1)))

# list1 = [2,3,4,1,23]

# print(sorted(list1, reverse=True))
# print(list1)

# numbers=[1,2,2,2,2,3,4,5]
# print(set(numbers))
# set1={1,"hi",3.14}
# print(set1)

# x="python"
# print(set(x))
# x="orif"
# print(set(x))
# x="orifjon"
# print(set(x))
# set1={x**2 for x in range(10)}
# print(set1)

set1={1,2,3,4,5}
set2={3,4,5,6,7}

# print(set1.union(set1))
# print(set1 | set2)
# print(set1.intrsection(set2))
# print(set1 & set2)

# print(set.difference(set2))
# print(set1-set2)

# print(set1.symmetric_difference (set2))

# def puzzle1 (x)
# repr sum(x)

# def pzzle1 (itemes)
# summ = 0
# for item in item
# summ = summ + item
# return summ

# list1 = [1,2,3,4,5]
# print(puzzle1(list1))

def puzzle1 (items):
    summ = 1
    for item in items :
        summ = summ * item
    return summ

list1 = [1,2,3,4,5]
print(puzzle1(list1))