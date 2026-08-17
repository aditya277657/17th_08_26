 list=[10,'abc',55,45]
 print(list)
 type(list)

 list=[10,20,30,'a','b','k']
 print(list)
 print(list[1:5])
 type(list)l

 a=eval(input("enter list:"))
 list=[a]
 print(list)
 print (type(list))

 l=list(range(0,100,3))
 print(l)
 print(type(l))

 s="i am yadav ji !!!"
 l=s.split()
 print(l)
 print(type(l))

 n=[10,2,[5,7],'aadi','yadav','ji']
 print(n)
 print(n[0])
 print(n[4])
 print(n[5])
 print(n[2][0])
 print(n[2][1])

n=[[1,2,3],[4,5,6],[7,8,9]]
print(n)
print("element by row wise:")
for r in n:
    print(r)
    print("element by matrix style:")
    for i in range(len(n)):
        for j in range(len(n[i])):
            print(n[i][j],end='')
            print()