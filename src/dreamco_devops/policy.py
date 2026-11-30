ALLOWED_ENVIRONMENTS={"development","staging","production"}
def validate_release(environment: str, version: str, approved: bool) -> list[str]:
    errors=[]
    if environment not in ALLOWED_ENVIRONMENTS: errors.append("unknown environment")
    if not version or version.lower() in {"latest","main","head"}: errors.append("release must use an immutable version")
    if environment=="production" and not approved: errors.append("production requires explicit approval")
    return errors
