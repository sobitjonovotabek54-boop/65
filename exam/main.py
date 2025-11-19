print('no1')
text=input('Matn kiriting: ')
str=len(text)
inte=text.count()
probel=text.count(" ")
print(f'Output: Harflar: {str}, Raqamlar: {inte}, Probellar: {probel} ')

print('no2')
number=int(input('Raqam kiriting: '))
son=()
for qol in range(1,number,1):
    if qol % 2 == 0:
        yigindi=sum(number)
        print(f'{yigindi}')
        if qol % 2 == 0:
            toq=sum(qol)
            print(f'{toq}')