import turtle as t
import time
import asyncio

size = 366

# Sets where the robot starts (in centimeters, starting at Top Left)
# (Xcord, Ycord, Heading)
startLocation = (50, 122, 0)

# Speed of robot (s/1000mm)
speed = 1
# Rotation speed of robot (s/360deg)
rotationSpeed = 0.7
#---- SETUP,DO NOT TOUCH ---#
screen = t.Screen()
screen.setup(width=385, height=385)  # physical window size
screen.screensize(size, size)         # virtual drawing area
screen.title("Fieldrunner for VEX V0.0.1 - By: Zibu Yin")
screen.bgpic("assets/pushback_scaled.png")
t.tracer(0)
t.speed(0)
t.back(size//2 - startLocation[0]) # Reset X cord
t.left(90)
t.forward(size//2 - startLocation[1]) # Reset Y cord
t.right(startLocation[2])
t.clear() # Remove breadcroms
clock = 0
startTime = 0.0
timeElapsed = 0.0
t.tracer(1)
#--------------------------#

# Options
t.speed(1)
t.color("purple")
t.width(5)
t.shapesize()
# def timer():
#     print(time.time() - startTime)
#     # global screen, clock
#     #
#     # remaining = 15 - clock
#     # screen.title(f"Time remaining: {remaining}")
#     # await asyncio.sleep(1)
#     # clock += 1
#
# def startTimer():
#     global startTime
#     startTime = time.time()
#     timer()



# def gyroMove(distance):
#     distance = distance // 10
#     delay = (1 / speed)
#     for i in range(distance):
#         t.forward(1)
#         time.sleep(delay)



def move(leftMotor, rightMotor):
    pass #TODO
def gyroTurn(degree):
    global timeElapsed
    t.right(degree)
    timeTaken = rotationSpeed / (360/abs(degree))
    timeElapsed += timeTaken
    print(f"Turn: {degree}deg | Time taken: {timeTaken:.2f} | TimeElapsed: {timeElapsed:.2f}")
def gyroMove(distance):
    global timeElapsed
    timeTaken = (abs(distance) / 1000) * speed
    timeElapsed += timeTaken
    t.forward(distance//10)
    print(f"gyroMove: {distance} | Time taken: {timeTaken:.2f} | TimeElapsed: {timeElapsed:.2f}")
    # print(f"gyroMove: {distance}, Clock: {time.time() - startTime:.2f}")
def intake(speed):
    pass #TODO
def roller(speed):
    pass #TODO
def sleep(duration):
    global timeElapsed
    time.sleep(duration)
    timeElapsed += duration
    print(f"Sleeping: {duration} | Time taken: {duration:.2f} | TimeElapsed: {timeElapsed:.2f}")

def codeSnippet():
    global startTime
    # startTime = time.time()
    # gyroMove(1000)
    # sleep(0.1)
    # gyroTurn(90)
    # sleep(0.1)
    # gyroMove(200)

    gyroMove(600)
    gyroTurn(-90)
    intake(100)
    gyroMove(400)
    sleep(3)
    intake(0)

    gyroMove(-900)
    roller(100)
    sleep(4)
    roller(0)

    gyroMove(300)
    gyroTurn(-135)
    intake(100)
    gyroMove(860)
    sleep(2)

    gyroMove(-860)
    gyroTurn(135)
    gyroMove(-300)
    #


codeSnippet()
t.done()


#-----------By Zibu Yin-----------#