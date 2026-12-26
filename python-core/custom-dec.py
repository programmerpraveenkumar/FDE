from functools import wraps

def my_decorator(func):
    @wraps(func)
    def my_wrapper(*args):
        print(f"starting.")
        # func(*args)
        print("ending.")
    return my_wrapper



@my_decorator
def print_name(name):
    print(f"this is my {name}" )

@my_decorator
def add(a,b):
    print(f"this is addng {a} {b}")

print_name("myname")
add(2,3) 