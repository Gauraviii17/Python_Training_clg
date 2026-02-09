import quiz as q

file=input("Enter the file name:")
no_of_ques=int(input("Enter the number of questions you want to attempt:"))
marks=int(input("Enter the marks for each correct question:"))

app=q.Quiz(file,no_of_ques,marks)
app.start_quiz()
app.show_score()












































