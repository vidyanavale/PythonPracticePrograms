#Accept the name of city from the user and display the monument of thst city:


city=input("Enter the city:")

if city == 'agra':
    print(f"Famous Monument in {city}-Tajmahal")
elif city == "delhi":
    print(f"Famous Monument in {city}-Red Fort, India Gate, Qutub Minar")
elif city == "mumbai":
    print(f"Famous Monument in{city}- Gateway of India, Elephanta Caves")
elif city == "jaipur":
    print(f"Famous Monument in {city}-Hawa Mahal, Amber Fort")
elif city == "hyderabad":
    print(f"Famous Monument in {city}-Charminar")
elif city == "pune":
    print(f"Famous Monument in {city}-Shaniwar wada,Aga Khan Palace")
else:
    
    print(f"{city}-not found")
