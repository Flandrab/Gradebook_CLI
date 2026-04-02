def is_empty(value, field_name):

    if not isinstance(value, str) or not value.strip():
        raise ValueError(f"Fusha '{field_name}' nuk guxon te jete e zbrazet!")
    return value.strip()


def parse_grade(value):
    try:
        g = float(value)
        if 0 <= g <= 100:
            return g
        raise ValueError("Nota duhet te jete 0-100")
    except:
        raise ValueError("Nota duhet te jete numer")
    

def is_id(id_value):
    if not str(id_value).isdigit() or int(id_value) <= 0:
        raise ValueError(f"ID '{id_value}' duhet te jete numer pozitiv!")
    return int(id_value)
