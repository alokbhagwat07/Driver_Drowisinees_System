m="azxyyzaaaay"
n=["a","d","x","y","z"]

alph_list=[0]*26

for ch in m:
    asc_val=ord(ch)
    index=97-asc_val
    alph_list[index]+=1

for ch in n:
    asc_val=ord(ch)
    index=97-asc_val
    print(alph_list[index])