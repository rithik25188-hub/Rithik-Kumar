def arrange_clothes():
    # Number of shelves
    n = int(input("Enter number of shelves: "))

    # Clothes categories with usage frequency
    # Higher value = used more often
    clothes = {
        "Casual Wear": 3,
        "Formal Wear": 2,
        "Traditional Wear": 1
    }

    # Sort clothes by usage (most used first)
    sorted_clothes = sorted(clothes, key=clothes.get, reverse=True)

    # Create shelves
    shelves = ["Empty"] * n

    # Place clothes starting from the middle shelf
    middle = n // 2
    index = middle

    for category in sorted_clothes:
        if index < n:
            shelves[index] = category
            index += 1

    # Display arrangement
    print("\nAlmirah Arrangement:")
    for i in range(n):
        print(f"Shelf {i + 1}: {shelves[i]}")


# Run the program
arrange_clothes()
