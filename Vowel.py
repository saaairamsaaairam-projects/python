value = input("Enter data to find vowel or not: ").strip()

li = ["a","e","i","o","u","A","E","I","O","U",]

def is_vowel(value):
    v_count,c_count = 0,0
    for i in value:
        if i.isalpha():
            if i in li:
                v_count += 1
                print(i)
            else:
                c_count += 1
                
    return v_count,c_count

if len(value) == 1:
    if value.isalpha():
        if value in li:
            print(f"{value} is an vowel")
        else:
            if value.isalpha():
                print(f"{value} is an consonant")
    else:
        print("Invalid character")
if len(value) > 1:
    v_ret,c_ret = is_vowel(value)
    print(f"Total vowels in the given String are {v_ret}")
    print(f"Total consonants in the given String are {c_ret}")