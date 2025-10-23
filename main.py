# This function has the mutable default argument bug
def create_user_profile(username, permissions=[]):
    permissions.append("read")
    return {"username": username, "permissions": permissions}

def comparingObject():
    x = 100
    if (x == None):
        print("x is nothing")