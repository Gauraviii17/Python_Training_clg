class Quiz:
    def __init__(self,filename,limit,points):
        self.filename = filename
        self.score=0
        self.limit=limit  #number of questions to be asked
        self.points=points

    def start_quiz(self):
        file=open(self.filename,"r")
        #read all questions
        questions=file.readlines()
    #apply for loop on questions[] and access 1 questionn at a time
        for q in questions:
           # print(q.strip().split("-")) #strip() to remove extra spaces and new line characters
            if self.limit>0:
            #extract ques, opts and ans
            # split by ->> data =q.split("-")
            #multy variable assignment
             que,optA,optB,optC,optD,ans=q.strip().split("-")
            #display question to user
             print("Q:",que)
             print("A:",optA)
             print("B:",optB)
             print("C:",optC)
             print("D:",optD)
            #take input from user>>>read ans from user >>opt selection
             userAns=input("Answer:")
            #check ans with correct ans
            #print(ans.lower(),"|",userAns.lower())
            if ans.strip().lower()==userAns.strip().lower():
                print("Correct Answer")
                self.score+=self.points #increment the answer
            else:
                print("Wrong Answer! Correct:",ans)
            self.limit-=1 #decrement the limit
        file.close()

    def show_score(self):
        print("Final Score:",self.score)