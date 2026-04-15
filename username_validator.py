def main():
    name = input("username: ")
    if is_valid(name):
        print("valid")
    else:
        print("not valid")


def is_valid(username):
    if len(username) < 3 and len(username) > 12:
        return False
    if not username[0].isalpha():
        return False
    for char in username:
        if not char.alnum():
            return False
        else:
            return True
    
    return True

main()


