def play(user_choice, computer_choice):
    if user_choice == computer_choice:
        return "draw"
    elif (user_choice == "가위" and computer_choice == "보") or \
         (user_choice == "바위" and computer_choice == "가위") or \
         (user_choice == "보" and computer_choice == "바위"):
        return "win"
    else:
        return "lose"
