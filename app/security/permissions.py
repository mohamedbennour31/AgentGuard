PERMISSIONS = {
    "basic": {
        "read_public"
    },

    "analyst": {
        "read_public",
        "read_reports",
        "read_database"
    },

    "admin": {
        "read_public",
        "read_reports",
        "read_database"
    }
}


def has_permission(role, permission):

    allowed_permissions = PERMISSIONS.get(role, set())

    return permission in allowed_permissions
