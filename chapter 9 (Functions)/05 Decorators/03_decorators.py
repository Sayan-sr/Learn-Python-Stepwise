# functools.wraps

# what wraps does ? 
# It copies original function's metadata into wrapper

# ✔ function name
# ✔ docstring
# ✔ other internal details

# wraps = “Make wrapper behave like original function”

# When should you use it?
# ALWAYS when writing decorators (good practice)


from functools import wraps


def decorator(func):
    @wraps(func)

    def wrapper(*args, **kwargs):
        return func(*args, **kwargs)
    return wrapper


@decorator
def greet():
    """This is greet function"""
    print("Hello")

greet()

print(greet.__name__)
print(greet.__doc__)