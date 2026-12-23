string="ABBA"

def palin(string,left,right):
    if left>=right:
        return True
    if string[left]!=string[right]:
        return False
    return palin(string,left+1,right-1)

res=palin(string,0,len(string)-1)

if res:
    print("String Is Palindrome")
else:
    print("String Is Not A Palindrome")

