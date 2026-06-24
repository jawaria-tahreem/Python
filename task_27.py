def decorator(fn):
    def wrap():
        print("Start")
        fn()
    return wrap
@decorator
def show():
    print("Done")
show()
