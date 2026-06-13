def main():
    name = input("Enter your name: ").strip()
    if name:
        print(f"Hello, {name}!")
    else:
        print("Hello, world!")

if __name__ == "__main__":
    main()