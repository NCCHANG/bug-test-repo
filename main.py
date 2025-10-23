# This function has the mutable default argument bug
def create_user_profile(username, permissions=[]):
    permissions.append("read")
    return {"username": username, "permissions": permissions}

def tryelsewithoutEcode():
    x=100
    try:
        print(x)
    except:
        print("there's error")