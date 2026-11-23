import pgzrun
WIDTH = 800
HEIGHT = 600
TITLE = "Quiz game" 

currentquestion = 0
totalquestions = 11
timer = 15
gameover = False
allquestions = []
question = []
def readfile() :
    global allquestions
    file = open("questions.txt","r")
    allquestions = file.readlines()


def nextquestion() :
    question = allquestions[currentquestion] .split(",")
    print(question)


#read()_reads the data from the file = read function returns string value 
#readline()_reads one line of the file = read line function also returns string value
#readlines() = reads all the the lines in the file = readlines returns list of all string value.


option1 = Rect(30,300,270,120)
option2 = Rect(345,300,270,120)
option3 = Rect(30,450,270,120)
option4 = Rect(345,450,270,120)
questionbox = Rect(30,75,582,200)
skipbox = Rect(650,300,120,270)
timerbox = Rect(650,75,122,200)
readfile()
nextquestion()
def draw() :
   screen.draw.filled_rect(option1,"dark orange")
   screen.draw.filled_rect(option2,"dark orange")
   screen.draw.filled_rect(option3,"dark orange")
   screen.draw.filled_rect(option4,"dark orange")
   screen.draw.filled_rect(questionbox,"dark blue")
   screen.draw.filled_rect(skipbox,"dark green")
   screen.draw.filled_rect(timerbox,"dark blue")


def update() :
    pass
pgzrun.go()