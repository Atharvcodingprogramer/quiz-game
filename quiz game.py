import pgzrun
WIDTH = 800
HEIGHT = 600
TITLE = "Quiz game" 

gameover = False
currentquestion = 0
totalquestions = 11
timer = 15
gameover = False
allquestions = []
question = []
def on_mouse_down(pos) :
    for option in options :
        global currentquestion
        global gameover
        if option.collidepoint(pos) :
            optionclicked = options.index(option) + 1
            if optionclicked == int(question[5]) :
                currentquestion  += 1 
                nextquestion()
            else :
                gameover = True



def readfile() :
    global allquestions
    file = open("pgzrun projects/questions.txt","r")
    allquestions = file.readlines()
def timercount() :
    global timer
    if timer > 0 :
       timer = timer - 1
    else :
        gameover()

def nextquestion() :
    global question
    question = allquestions[currentquestion].split(",")
    print(question)

clock.schedule_interval(timercount,1)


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
messagebox = Rect(0,5,800,60)
options = [option1,option2,option3,option4]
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
    screen.draw.filled_rect(messagebox,"black")
    screen.draw.textbox(question[1],option1)
    screen.draw.textbox(question[2],option2)
    screen.draw.textbox(question[3],option3)
    screen.draw.textbox(question[4],option4)
    screen.draw.textbox("skip",skipbox)
    screen.draw.textbox(str(timer),timerbox)
    screen.draw.textbox(question[0],questionbox)   
    screen.draw.textbox("text",messagebox)
    


def update() :
    pass
pgzrun.go()