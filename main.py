# This function has the mutable default argument bug
def create_user_profile(username, permissions=[]):
    permissions.append("read")
    return {"username": username, "permissions": permissions}

def amISmelly():
    try:
        print("smell")
    except:
        print("failed")