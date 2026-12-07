import sys

lists = ['a', 0, 4]
for each in lists:
    try:
        print("masukan:", each)
        r = 1/int(each)
        break
    except:
        print("hayoloohhh", sys.exc_info()[0], " yahahahaha error.")
        print("masukan berikut nya.")
        print()
print("kebalikan dari ", each, " =", r) 