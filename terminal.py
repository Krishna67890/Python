import time

def greet():
    name = input("Enter your name: ")
    print(f"Hello, {name}!")
    time.sleep(1)

if __name__ == "__main__":
    greet()
