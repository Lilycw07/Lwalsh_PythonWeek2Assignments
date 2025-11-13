

print("Should I Go Outside?")


weather_input = input("Is it raining? yes or no: ")


print("The type of your answer is:", type(weather_input))


if weather_input == "yes":
    print("You should stay inside.")
elif weather_input == "no":
    print("You should go outside!")
else:
    print("Invalid answer. Please type yes or no.")
