alphabet_list = list("abcdefghijklmnopqrstuvwxyz")
logo = """           
 ,adPPYba, ,adPPYYba,  ,adPPYba, ,adPPYba, ,adPPYYba, 8b,dPPYba,  
a8"     "" ""     `Y8 a8P_____88 I8[    "" ""     `Y8 88P'   "Y8  
8b         ,adPPPPP88 8PP"""""""  `"Y8ba,  ,adPPPPP88 88          
"8a,   ,aa 88,    ,88 "8b,   ,aa aa    ]8I 88,    ,88 88          
 `"Ybbd8"' `"8bbdP"Y8  `"Ybbd8"' `"YbbdP"' `"8bbdP"Y8 88   
            88             88                                 
           ""             88                                 
                          88                                 
 ,adPPYba, 88 8b,dPPYba,  88,dPPYba,   ,adPPYba, 8b,dPPYba,  
a8"     "" 88 88P'    "8a 88P'    "8a a8P_____88 88P'   "Y8  
8b         88 88       d8 88       88 8PP""""""" 88          
"8a,   ,aa 88 88b,   ,a8" 88       88 "8b,   ,aa 88          
 `"Ybbd8"' 88 88`YbbdP"'  88       88  `"Ybbd8"' 88          
              88                                             
              88           
"""
print(logo)

def caesar(user_text, shift_amount, cipher_choice):
    ciphered_text = ""
    if cipher_choice =="decode":
        shift_amount *= -1
        shift_amount = shift_amount % 26
    elif cipher_choice =="encode":
        shift_amount *= 1
        shift_amount = shift_amount % 26
    elif cipher_choice =="brute force":
        for force_attempt in range(0,26):
            ciphered_text = ""
            for char in user_text:
                if char in alphabet_list:
                    letter_position = alphabet_list.index(char)
                    shifted_letter_position = (letter_position + force_attempt) 
                    shifted_letter_position = shifted_letter_position % 26
                    ciphered_text += alphabet_list[shifted_letter_position]
            
                else: 
                    ciphered_text += char
            print(f"{ciphered_text}")
            
        return

    for char in user_text:
        if char in alphabet_list:
            shift_amount = shift_amount % 26
            letter_position = alphabet_list.index(char)
            shifted_letter_position = (letter_position + shift_amount) 
            shifted_letter_position = shifted_letter_position % 26
            ciphered_text += alphabet_list[shifted_letter_position]
        else:
            ciphered_text += char
    print(f"your {cipher_choice}d text is {ciphered_text}")


cipher_choice = input("Do you want to encode or decode or brute force? ")

if cipher_choice == "brute force":
    user_text = input("Enter the text you want to use ")
    shift_amount = ""

elif cipher_choice == "decode":
    shift_amount = int(input("Enter the amount you would like to shift between 1-26 "))
    user_text = input("Enter the text you want to use ")

elif cipher_choice == "encode":
    shift_amount = int(input("Enter the amount you would like to shift between 1-26 "))
    user_text = input("Enter the text you want to use ")
else:
    print("you entered an invalid choice")
    exit()
    
caesar(user_text, shift_amount, cipher_choice)












