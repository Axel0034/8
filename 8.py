# Restaurant Menu with Emoji Unicode

# Define menu items with emojis and prices
menu = [
    ("🍔", "Burger", 5.99),
    ("🍕", "Pizza", 7.49),
    ("🍣", "Sushi", 9.99),
    ("🍰", "Cake", 4.25),
    ("☕", "Coffee", 2.50)
]

print("========================================")
print("         WELCOME TO EMOJI CAFE ☕")
print("========================================\n")

print("MENU:")
for emoji, item, price in menu:
    # Get the Unicode code point
    unicode_value = f"U+{ord(emoji):04X}"
    print(f"{menu.index((emoji, item, price)) + 1}. {emoji}  {item:<20} ${price:<5.2f}  ({unicode_value})")

print("\n========================================")
smiley = "😊"
print(f"     THANK YOU — COME AGAIN! {smiley} (U+{ord(smiley):04X})")
print("========================================")

