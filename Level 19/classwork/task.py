#1) მომხმარებელს შემოაყვანინეთ 10 რიცხვი და შეინახეთ
# თითოეული მასივში, თქვენი დავალებაა რომ
# ამ მასივიდან წაშალოთ დუბლიკატები (განმეორებითი ელემენტები)
# და დაბეჭდოთ ტერმინალში მასივი უნიკალური ელემენტებით.

numbers = []

for i in range(10):
    num = int(input("enter your numbers: "))
    
    numbers.append(num)

numbers1 = list(set(numbers))

print(numbers1)