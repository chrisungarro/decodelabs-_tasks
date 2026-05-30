# Step 1: Collect user preferences
user_preferences = input("Enter your interests (e.g., movies, sports, music): ").lower()

# Step 2: Define items with categories
items = {
    "Inception": "movies",
    "Avengers": "movies",
    "Football": "sports",
    "Basketball": "sports",
    "Jazz": "music",
    "Hip Hop": "music"
}

# Step 3: Match preferences
recommendations = [item for item, category in items.items() if category in user_preferences]

# Step 4: Display results
if recommendations:
    print("Recommended for you:")
    for r in recommendations:
        print("-", r)
else:
    print("No recommendations found. Try different interests!")
