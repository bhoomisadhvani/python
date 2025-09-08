import datetime


print("welcome to the interactive personal data collector!")



name=input("please enter your name:\n")

age=int(input("please enter your age:\n"))

height = float(input("please enter your height in meters:\n"))

FavouriteNumber =  int(input("please enter your favorite number:\n"))

print("thank you! here is the information we collected:\n")

print(f"Name:{name},(Type:{type(name)},Memory Address:{id(name)})")

print(f"age:{age},(Type:{type(age)},Memory Address:{id(age)})")

print(f"height:{height},(Type:{type(height)},Memory Address:{id(height)})")

print(f"Favourite:{FavouriteNumber},(Type:{type(FavouriteNumber)},Memory Address:{id(FavouriteNumber)}) ")

currentyear = datetime.datetime.now().year





userAge = currentyear - age

print(f"your birth year is approximately: {userAge},(based on your age of{age})")


print(f"thank you using the personal data collector. GoodBye!")