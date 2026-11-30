
from app.security.permissions import has_permission


# Server-controlled resource attributes
RESOURCE_ATTRIBUTES = {
    "public.txt": {
        "classification": "public"
    },
    "report.txt": {
        "classification": "confidential"
    }
}


# Classification-to-permission mapping
CLASSIFICATION_PERMISSIONS = {
    "public": "read_public",
    "confidential": "read_reports"
}


def evaluate_abac(identity, action, resource, context=None):

    # 1. Validate subject
    if not isinstance(identity, dict):
        return False, "Invalid identity"

    if not identity.get("active"):
        return False, "Inactive identity"

    role = identity.get("role")

    # 2. Validate action
    if action != "read":
        return False, "Action not permitted"

    # 3. Validate resource
    attributes = RESOURCE_ATTRIBUTES.get(resource)

    if attributes is None:
        return False, "Unknown resource"

    classification = attributes.get("classification")

    required_permission = CLASSIFICATION_PERMISSIONS.get(
        classification
    )

    if required_permission is None:
        return False, "Unknown classification"

    # 4. Validate trusted execution context
    context = context or {"environment": "local"}

    if context.get("environment") != "local":
        return False, "Environment not authorized"

    # 5. Enforce role permission
    if not has_permission(role, required_permission):
        return False, "Insufficient permissions"

    return True, "ABAC authorization successful"
