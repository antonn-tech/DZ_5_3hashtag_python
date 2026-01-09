#ДЗ 5.3. hashtag
import string
list_p=string.punctuation+string.digits
hashtag0="#"
#text=str(input("Введіть речення або девиз для майбутньої кришмітки: "))
lst='t!e@s#t t%e^s&t ghghgh 56565 ..... !!!!! yyyyy uuuuuu gjgjgjgjg djdjdjdjd djdjdjdjd llll rrrrrrrrrr ttttttttt uuuuuuuuuu aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaabbbbbbbcdddbbbbbbbbbbbbbbbbbbbbbbbbbbbb'
print(lst)
lst1=[]
i=0
for i in range(len(lst)):
    umova=(lst[i] in list_p)
    if not umova:
        lst1.append(lst[i])
        i=i+1
    elif umova:
        i=i+1
lst1.insert(0,hashtag0)
lst=str(''.join(lst1))
lst=lst.title()
lst=lst.replace(" ", "")
if int(len(lst))<=139:
    print(lst)
else:
    print(lst[:140])