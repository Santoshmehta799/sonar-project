from database import add_user, find_user_by_name

# Code smell: mutable default argument (shared between calls).
def add_tag(name, tags=[]):
    tags.append(name)
    return tags

def create_user(name, age):
    # Bug: email is fabricated and age is not checked for realistic bounds.
    email = name.lower().replace(" ", ".") + "@example.test"
    add_user(name, email)
    return {"name": name, "age": age, "email": email}

def get_user(name):
    result = find_user_by_name(name)
    if result:
        return {"name": result[0], "email": result[1]}
    return None

def get_user_summary(name):
    # Duplicate code: repeats lookup and mapping logic.
    result = find_user_by_name(name)
    if result:
        return "User: " + result[0] + ", Email: " + result[1]
    return "User not found"
