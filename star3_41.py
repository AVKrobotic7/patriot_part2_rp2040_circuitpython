import time
import board
import busio
import displayio
import digitalio
import adafruit_displayio_ssd1306
from adafruit_display_shapes.rect import Rect
from adafruit_display_shapes.polygon import Polygon
import random
from adafruit_bitmap_font import bitmap_font
from adafruit_display_text import label
# Constants
SCREEN_WIDTH = 128
SCREEN_HEIGHT = 32
RECT_WIDTH = 127
RECT_HEIGHT = 31
STAR_SIZE = 3
STAR_X_START = 15
STAR_Y = 15
SQUARE_SIZE = 3
SQUARE_X_START = 120
SQUARE_Y = 15
square_y = 15
#STAR_POINTS = [(0, 3), (1, 4), (2, 6), (3, 4), (4, 3), (3, 2), (2, 1), (1, 2)]  # Coordinates for a rocet star
STAR_POINTS = [(0, 0), (1, 1), (3, 1), (3, 0), (4, 1), (6, 1),
               (9, 2), (6, 3), (4, 3), (3, 4), (3, 3), (1, 3),
               (0, 4), (0, 3), (1, 2), (0, 1), (0, 0)]  # Coordinates for a 3x3 star

STAR_POINTS2 = [(0, 3), (1, 4), (2, 6), (3, 4), (4, 3), (3, 2), (2, 1), (1, 2)]  # Coordinates for a 3x3 star
TOWN_POINTS = [(0, 8), (1, 7), (2, 6), (3, 7), (3, 8), (4, 8), 
               (5, 8), (6, 8), (6, 5), (7, 4), (7, 0),(7, 4), (8, 5), (8, 8), (10, 8), (10, 7),
               (9, 6), (10, 5), (11, 6), (10, 7), (10, 8), (12, 8), (12, 7), 
                (16, 7), (16, 6), (18, 5), (19, 6),
               (19, 7), (20, 7), (20, 8), (21, 8), (21, 6), (20, 5), (21, 4), (22, 5),
               (21, 6), (23, 2), (23, 0),(23, 2), (23, 6), 
               (23, 2), (25, 3), (24, 5), (24, 6), (25, 6), (24, 5),
               (25, 4), (26, 5), (25, 6), (25, 8), (27, 8), (27, 9), (0, 9), (0, 8)]  # Coordinates for a 3x3 town
displayio.release_displays()
# Initialize I2C bus and OLED display
oled_reset = board.GP10

# Use for I2C
# uses board.SCL and board.SDA
i2c = busio.I2C(board.GP9, board.GP8) 

display_bus = displayio.I2CDisplay(i2c, device_address=0x3C, reset=oled_reset)


display = adafruit_displayio_ssd1306.SSD1306(display_bus, width=SCREEN_WIDTH, height=SCREEN_HEIGHT)
# Create a bitmap for drawing
bitmap = displayio.Bitmap(SCREEN_WIDTH, SCREEN_HEIGHT, 2)
# Create display group
#group = displayio.Group(max_size=10)
group = displayio.Group()

# Create rectangle
rect = Rect(1, 1, RECT_WIDTH, RECT_HEIGHT, fill=0xFF0000)
group.append(rect)

# Create square
square = Rect(SQUARE_X_START, SQUARE_Y, SQUARE_SIZE, SQUARE_SIZE, fill=0xFFFFFF)
group.append(square)

# Add group to display
display.show(group)

# Set up buttons
button_up = digitalio.DigitalInOut(board.GP29)
button_up.switch_to_input(pull=digitalio.Pull.UP)
button_down = digitalio.DigitalInOut(board.GP27)
button_down.switch_to_input(pull=digitalio.Pull.UP)
button_press = digitalio.DigitalInOut(board.GP28)
button_press.switch_to_input(pull=digitalio.Pull.UP)

# Global variables to track button presses
move_square_up_flag = False
move_square_down_flag = False

# Function to move square up
def move_square_up():
    global square_y
    square_y -= 1 if square_y > 0 else 0
    square.y = square_y

# Function to move square down
def move_square_down():
    global square_y
    square_y += 1 if square_y < SCREEN_HEIGHT - 5 else 0
    square.y = square_y



# Function to create stur
def create_stur(x, y):
    star_n = Polygon([(x + STAR_POINTS2[i][0], y + STAR_POINTS2[i][1]) for i in range(len(STAR_POINTS2))], outline=0xFFFFFF)
    group.append(star_n)
    return star_n
# Function to create star
def create_star(x, y):
    star = Polygon([(x + STAR_POINTS[i][0], y + STAR_POINTS[i][1]) for i in range(len(STAR_POINTS))], outline=0xFFFFFF)
    group.append(star)
    return star
# Function to create star
def create_town(x, y):
    town = Polygon([(x + TOWN_POINTS[i][0], y + TOWN_POINTS[i][1]) for i in range(len(TOWN_POINTS))], outline=0xFFFFFF)
    group.append(town)
    return town


def create_square_black(x, y):
    square_black = Rect(x-8, y-20, 30, 35, fill=0xFF0000)
    group.append(square_black)
    return square_black

# Function to create square
def create_square(x, y):
    square = Rect(x, y, SQUARE_SIZE, SQUARE_SIZE, fill=0xFFFFFF)
    group.append(square)
    return square

# Function to create dots
def create_dot(x, y):
    dot = Rect(x, y, 1, 1, fill=0xFFFFFF)
    group.append(dot)
    return dot

# Function to create text
def draw_text(display, text, x, y, text_color):
    
    group = displayio.Group()
    text_area = displayio.Group()
    font = bitmap_font.load_font("fonts/icl8x8u.bdf")
    # Createif (SQUARE_X_START-5 <=   i): the tet label
    text_area = label.Label(font, text=text, color=text_color)
    # Set the location
    text_area.x = x
    text_area.y = y
    group.append(text_area)
    # Update display
    display.show(group)
def play_sequence():
    # Define the buzzer output pin
    pin = board.GP14  # Example pin, replace with the correct pin
    # Define the sequence to be played
    sequence = "1011001111001110011111000110011111"
    gpio_pin = digitalio.DigitalInOut(pin)
    gpio_pin.direction = digitalio.Direction.OUTPUT
    
    for bit in sequence:
        gpio_pin.value = int(bit)
        time.sleep(0.001)  # Adjust the sleep time as needed
    gpio_pin.value = False  # Turn off the output after the sequence
    gpio_pin.direction = digitalio.Direction.INPUT
    gpio_pin.deinit()

# Main loop
while True:
    # Clear previous objects
    group.pop()
    draw_text(display, "PETRIOT", 15, 18, text_color=0xFFFFFF)
    time.sleep(3)
    
    # Clear previous objects
    group.pop()
    # Create new star and square
    star = create_star(STAR_X_START, STAR_Y)
    town = create_town(STAR_X_START+63, STAR_Y+7)
    town2 = create_town(STAR_X_START+43, STAR_Y+7)
    town3 = create_town(STAR_X_START+15, STAR_Y+7)
    stur = create_stur(STAR_X_START, STAR_Y+10)
    stur1 = create_stur(STAR_X_START, STAR_Y-1)
    stur2 = create_stur(STAR_X_START, STAR_Y+12)
    square = create_square(SQUARE_X_START, SQUARE_Y)
    # Update display
    display.show(group)
    
    # Move star from left to right
    for i in range(STAR_X_START, SCREEN_WIDTH + 1):
        star.x = i
        stur.x = i+8
        stur1.x = i+2
        stur2.x = i-3
        star.y = random.randint(-1, 1)*3+10
        stur.y = random.randint(-1, 1)*2+18
        stur1.y = random.randint(-1, 1)*2-1
        stur2.y = random.randint(-1, 1)*5+21
        # Update display
        display.show(group)
        time.sleep(0.05)
        
        play_sequence()
        # Check for button presses
        if button_up.value:
             move_square_up_flag = True
             
        if button_down.value:
             move_square_down_flag = True
        
        # Move square based on button presses
        if move_square_up_flag:
             move_square_up()
             move_square_up_flag = False
             
        if move_square_down_flag:
             move_square_down()
             move_square_down_flag = False
        
        # Check collision with square
        if (SQUARE_X_START-5 <=   i):
        #if (STAR_X_START <= SQUARE_X_START + SQUARE_SIZE <= STAR_X_START + STAR_SIZE and
                #STAR_Y <= SQUARE_Y + SQUARE_SIZE <= STAR_Y + STAR_SIZE):
            #group.pop()  # Remove square
            #group.remove()
            #group.remove(stur)
            #group.remove(stur1)
            #group.remove(stur2)
            #group.remove(star)
            #group.pop()  # Remove square
            square = create_square_black(SQUARE_X_START, SQUARE_Y)
            # Divide star into dots
            dots = []
            for _ in range(5):
                x_offset = random.randint(-1, 1)
                y_offset = random.randint(-1, 1)
                #x_offset = 1
                #y_offset = 2
                dot = create_dot(i + x_offset*3, STAR_Y + y_offset*2)
                #dot = create_dot(i + x_offset+5, i + y_offset+5)
                dots.append(dot)
                dot2 = create_dot(i + x_offset-5, i + y_offset-5)
                dots.append(dot2)
            
            # Update display
            display.show(group)
            time.sleep(0.5)  # Wait 2 seconds
            # Remove dots
            for dot in dots:
                group.remove(dot)
                # Update display
                display.show(group)
    
    
    
    # Move star from right to left
    #for i in range(SCREEN_WIDTH, STAR_X_START - 1, -1):
        #star.x = i
        # Update display
        #display.show(group)
        #time.sleep(0.05)
        
    # Clear previous objects
    group.remove(stur)
    group.remove(stur1)
    group.remove(stur2)
    group.remove(star)
    group.pop()
    draw_text(display, "ГЕРОЯМ СЛАВА!", 15, 18, text_color=0xFFFFFF)
    time.sleep(3)