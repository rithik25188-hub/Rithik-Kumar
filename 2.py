def pack_luggage():
    # List of items to pack
    clothes = ["Jeans", "T-Shirts", "Nightwear", "Formal Dress", "Jacket"]
    delicate = ["Formal Dress"]
    accessories = ["Socks", "Undergarments"]

    bag = []

    # Step 1: Pack heavy clothes first (bottom of bag)
    bag.append("Jeans")
    bag.append("Jacket")

    # Step 2: Pack regular clothes
    bag.append("T-Shirts")
    bag.append("Nightwear")

    # Step 3: Protect delicate clothes by placing them in between
    bag.append("Formal Dress")

    # Step 4: Fill empty spaces with small items
    bag.append("Socks")
    bag.append("Undergarments")

    # Display packed bag
    print("Packed Luggage Bag (Bottom to Top):")
    for item in bag:
        print(item)


# Run the program
pack_luggage()
