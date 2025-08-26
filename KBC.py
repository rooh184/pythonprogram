Question=[
    ["1. In what year did the Great October Socialist Revolution take place","1917","1923","1914","1920",1],
    ["2. What is the largest lake in the world","Caspian Sea","Baikal","Lake Superior","Ontario",2],
    ["3. Which planet in the solar system is known as the “Red Planet”","Venus","Earth","Mars","Jupite",3],
    ["4. Who wrote the novel “War and Peace”","Anton Chekhov","Fyodor Dostoevsky","Leo Tolstoy","Ivan Turgenev",3],
    ["5. What is the capital of Japan","Beijing","Tokyo","Seoul","Bangkok",2],
    ["6. Which river is the longest in the world","Amazon","Mississippi","Nile","Yangtze",3],
    ["7. What gas is used to extinguish fires","Oxygen","Nitrogen","Carbon dioxide","Hydrogen",2],
    ["8. What animal is the national symbol of Australia","Kangaroo","Koala","Emu","Crocodile",1],
    ["9. Which of the following planets is not a gas giant","Mars","Jupiter","Saturn","Uranus",1],
    ["10. What is the name of the process by which plants convert sunlight into energy","Respiration","Photosynthesis","Oxidation","Evolution",2],
    ["11. What chemical element is designated as “Hg”","Silver","Tin","Copper","Mercury",4],
    ["12. In what year was the first international modern Olympiad held","1896","1900","1912","1924",1],
    ["13. For which of these disciplines Nobel Prize is awarded","Physics, Chemistry","Physiology","Medicine","All of the above",4],
    ["14. Entomology is the science that studies","Behavior of human beings","Insects","The origin and history of technical and scientific terms","The formation of rocks",2],
    ["15. Hitler's party is known as","Labour Party","Nazi Party","Ku-Klux-Klan","Democratic Party",2],
    ["16. What is the phobia of thunder and rain","Agoraphobia","Ombrophobia","Acrophobia","Claustrophobia",2]
]
lifeline=["Audience poll","phone a friend","ask to expert","reuse one of lifeline"]
money=0
levels=[1000,2000,3000,5000,10000,20000,40000,80000,160000,320000,640000,1250000,2500000,5000000,10000000,70000000]
for i in range(0,len(Question)):
    question=Question[i]
    print(f"Question for Rs.{levels[i]}")
    print(f"{question[0]}")
    print(f"a.{question[1]}      b.{question[2]}")
    print(f"c.{question[3]}      d.{question[4]}")
    reply=int(input("enter your answer from (1-4) or press 0 to take lifeline or press 9 to quit :"))
    if reply==9:
        break
    if reply==question[-1]:
        print(f"Correct Answer! you have own Rs. {levels[i]}")
        if i==4:
            money=10000
        elif i==9:
            money=320000
        elif i==15:
            money=70000000
    elif reply==0:
        print(f"1. {lifeline[0]}       2. {lifeline[1]}")
        print(f"3. {lifeline[3]}       4. {lifeline[3]}")
        reply2=int(input("enter your answer:"))
        if reply2==question[-1]:
         print(f"Correct Answer! you have own Rs. {levels[i]}")

    else:
        print("Wrong Answer!!\n")
        break
print(f"your total win amount is {money}\n")    

