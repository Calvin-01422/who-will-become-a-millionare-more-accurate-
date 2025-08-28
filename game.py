questions = [["who is the founder of facebook ?","elon musk","jeff bezoz","mark zuckerberg","sundar pichani"]
             , ["who is the founder of facebook ?","elon musk","jeff bezoz","mark zuckerberg","sundar pichani"]
             , ["who is the founder of facebook ?","elon musk","jeff bezoz","mark zuckerberg","sundar pichani"]
             , ["who is the founder of facebook ?","elon musk","jeff bezoz","mark zuckerberg","sundar pichani"]
             , ["who is the founder of facebook ?","elon musk","jeff bezoz","mark zuckerberg","sundar pichani"]]

price = [ 1000,2000,3000,5000,10000,50000,1000000,2000000,25000000,10000000]
money = 0

for i in range(len(questions)):
    print(f" \n{i+1} :{questions[i][0]}")
    print(f" {questions[i][1]}      {questions[i][2]}    {questions[i][3]}    {questions[i][4]}")

    a = int(input("enter the option from 1-4 :"))

    if(a == 3 ):
      print(f"your answer is correct you have won {price[i]}")
    else:
       print("your answer is wrong")
    if money == price[4]:
       print(f"you have won the final amount {price[4]}")
