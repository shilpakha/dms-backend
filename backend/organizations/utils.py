# organizations/utils.py

def mask_email(email):
    if not email:
        return None

    try:
        name, domain = email.split('@')
        return name[:2] + "***@" + domain
    except ValueError:
        return "***"
