n = int(input())
for _ in range(n):
    words = input()
    len_words = len(words)
    first_l = words[0]
    last_l = words[-1]
    
    if len_words > 10:
        print(f"{first_l}{len_words - 2}{last_l}")
    else:
        print(words)