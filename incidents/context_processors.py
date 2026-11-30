from .permissions import is_administrator


def role_context(request):
    """Expose the administrator flag to navigation templates."""
    return {"is_administrator": is_administrator(request.user)}
