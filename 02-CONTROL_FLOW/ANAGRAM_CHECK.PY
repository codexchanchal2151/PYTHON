def is_anagram(first: str, second: str) -> bool:
    clean_first = "".join(ch.lower() for ch in first if ch.isalnum())
    clean_second = "".join(ch.lower() for ch in second if ch.isalnum())

    if len(clean_first) != len(clean_second):
        return False

    return sorted(clean_first) == sorted(clean_second)


text_one = input("Enter first string: ")
text_two = input("Enter second string: ")

if is_anagram(text_one, text_two):
    print("Anagram hai.")
else:
    print("Anagram nahi hai.")
