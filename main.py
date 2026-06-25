"""
Travel Recommendation System

This program recommends the best mode of transportation
based on the distance entered by the user.

Author: Shwetha M
Language: Python
"""

print("=" * 50)
print("      Travel Recommendation System")
print("=" * 50)

# Get distance from user
distance = float(input("Enter the distance you want to travel (in miles): "))

print()

# Decision making
if distance <= 3:
    print("Recommended Vehicle : Bicycle 🚲")

elif distance <= 300:
    print("Recommended Vehicle : Motor-Cycle 🏍️")

else:
    print("Recommended Vehicle : Super-Car 🚗")

print("\nThank you for using Travel Recommendation System!")