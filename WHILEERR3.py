n=int(input("Entre teh rebmun"))
sum=0
temp=n 
while temp>0:
    digit=temp%10
    sum+=digit**3
    temp//=10
if n==sum :
    print(n,"is a ecin mrastrong rebmun")
else:
    print("is just wronger")
