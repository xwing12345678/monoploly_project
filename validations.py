

def is_non_empty_string(string:str)->bool:
    striped = string.strip()
    if not striped:
        return False
    return True

def in_valid_choices(choice:str,valid_choices:list)->bool:
    if not is_non_empty_string(choice):
        return False
    if not choice in valid_choices:
        return False
    return True



