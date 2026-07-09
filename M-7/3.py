# ================================
#  MY BOOK STORE
#  File: my-book-store.py
# ================================


# PART 1 — TYPES OF DATA
book_name = "Python Basics"   # str
book_price = 12.99            # float
stock = 20                    # int
available = True              # bool

print("Book:", book_name)
print("Price: $", book_price)
print("Stock:", stock)
print("Available?", available)

print(type(book_name))
print(type(book_price))
print(type(stock))
print(type(available))


# PART 2 — ARITHMETIC OPERATORS
total_cost = book_price * stock
print("Total Inventory Value: $", total_cost)
print("Discount Price: $", book_price - 2)
print("Updated Stock:", stock * 2)


# PART 3 — COMPARISON OPERATORS
print("Is price below $15?", book_price < 15)
print("Stock greater than 10?", stock > 10)
print("Is price exactly $12.99?", book_price == 12.99)


# PART 4 — STRING OPERATIONS
store_name = "Bright" + " " + "Books"
print("Store Name:", store_name)
print("Book Name Length:", len(book_name))
print("First Character:", book_name[0])


# PART 5 — SWAPPING VALUES
price_one = 12.99
price_two = 18.50

print("Before Swap:", price_one, "and", price_two)

temp = price_one
price_one = price_two
price_two = temp

print("After Swap:", price_one, "and", price_two)
