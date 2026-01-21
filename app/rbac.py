roles = {
    "admin": ["read", "write", "delete"],
    "manager": ["read", "write"],
    "user": ["read"]
}

def check_permission(role, action):
    return action in roles.get(role, [])
