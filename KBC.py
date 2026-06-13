def main():
    print("Welcome to KBC")
    options=[
        [ "Qutub MinarB", "Red Fort", "Taj Mahal", "Humayun's Tomb"],
        [ "Venus" ,"Mars", "Jupiter" ,"Mercury"],
        ["Pratibha Patil", "Sarojini Naidu", "Sushma Swaraj", "Indira Gandhi"],
        ["Iron", "Mercury", "Aluminum", "Zinc"],
        ["Volt", "Ohm", "Ampere","Watt"]
    ]

    ques={
        "Which monument was built by Mughal Emperor Shah Jahan as a mausoleum for his wife, Mumtaz Mahal?":"Taj Mahal",
        "Which planet in our solar system is commonly known as the 'Red Planet'?":"Mars",
        "Who was the first female Prime Minister of India?":"Indira Gandhi",
        "Which of these metals remains in a liquid state at room temperature?":"Mercury",
        "What is the standard SI unit of measurement for electric current?":"Ampere"
    }
    prize=[1000,2000, 100000, 500000, 10000000 ]
    i=0
    ansNum={
        "A":0, "B":1, "C":2, "D":3
    }
    
    for question in ques:
        print(f"Q{i+1}: {question}", end="\n")
        print(f"A) {options[i][0]}", end="\n")
        print(f"B) {options[i][1]}", end="\n")
        print(f"C) {options[i][2]}", end="\n")
        print(f"D) {options[i][3]}", end="\n")

        ans=input("Your option: ")
        if(options[i][ansNum[ans]]==ques[question]):
            i=i+1
            pass
        else:
            if(i==0):
                print("❌ Wrong answer. You won ₹0")
                break
            else:
                
                print(f"❌ Wrong answer. You won ₹{prize[i-1]}")
                break

    if(i==5):
        print("🎉 You are a Crorepati!")
    
if __name__=="__main__":
    main()