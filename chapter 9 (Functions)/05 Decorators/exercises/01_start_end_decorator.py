# Start-End Decorator

# Print:

# Function started
# Function ended

def decorator(func):
    def wrapper(*args, **kwargs):
        print("Function started")
        func(*args, **kwargs)
        print("Function ended")
    return wrapper

@decorator
def test():
    print("Inside function")
test()
