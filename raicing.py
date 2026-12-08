import time
import board
import busio
import displayio
import digitalio
import random
import math
import adafruit_displayio_ssd1306
from adafruit_display_shapes.rect import Rect
from adafruit_display_shapes.line import Line
from adafruit_display_shapes.polygon import Polygon
import random
from adafruit_bitmap_font import bitmap_font
from adafruit_display_text import label
from sound5 import play_sequence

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


# Create main group for display
main_group = displayio.Group()

# Define variables for car and road
car_x = 5
car_y = 5
car_x1 = 15
car_y1 = 8
road_offset = 0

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
draw_text(display, "RACING CAR", 15, 18, text_color=0xFFFFFF)
time.sleep(3)
"""
# Create road
road = displayio.Bitmap(SCREEN_WIDTH, SCREEN_HEIGHT, 1)
palette = displayio.Palette(1)
palette[0] = 0xAAAAAA
road_sprite = displayio.TileGrid(road, pixel_shader=palette, x=0, y=0)
main_group.append(road_sprite)
"""
# Create road
road = Rect(0, 0, SCREEN_WIDTH, SCREEN_HEIGHT, fill=0xAAAAAA)
main_group.append(road)

# Create home
home = Rect(120, 22, 8, 7, fill=0xFF0000)
main_group.append(home)

# Create home1
home1 = Rect(120, 15, 7, 7, fill=0xFF0000)
main_group.append(home1)

# Create melody import play_melodyhome2
home2 = Rect(120, 22, 8, 8, fill=0xFF0000)
main_group.append(home2)

# Create home3
home3 = Rect(120, 2, 7, 7, fill=0xFF0000)
main_group.append(home3)

# Create home4
home4 = Rect(120, 3, 7, 7, fill=0xFF0000)
main_group.append(home4)

# Create racing car
car_body = Rect(car_x, car_y, car_x1, car_y1, fill=0xFF0000)
main_group.append(car_body)

# Create wheels car
wheel1 = Rect(car_x1 , car_y1 - 4, 3, 3, fill=0x000000)
wheel2 = Rect(car_x1 , car_y1 + 3, 3, 3, fill=0x000000)
wheel3 = Rect(car_x + 2, car_y - 1, 3, 3, fill=0x000000)
wheel4 = Rect(car_x + 2, car_y + 6, 3, 3, fill=0x000000)
main_group.append(wheel1)
main_group.append(wheel2)
main_group.append(wheel3)
main_group.append(wheel4)

# Add main group to display
display.show(main_group)

# Set up buttons
button_up = digitalio.DigitalInOut(board.GP29)
button_up.switch_to_input(pull=digitalio.Pull.UP)
button_down = digitalio.DigitalInOut(board.GP27)
button_down.switch_to_input(pull=digitalio.Pull.UP)
button_press = digitalio.DigitalInOut(board.GP28)
button_press.switch_to_input(pull=digitalio.Pull.UP)

# Define dotted line parameters
line_length = 125
line_y = SCREEN_HEIGHT // 2
line_dot_size = 4
dot_spacing = 4

# Create dotted line function
def create_dotted_line():
    for u in range(0, line_length, dot_spacing * 2):
        line = Line(u, line_y, u + line_dot_size, line_y, color=0xFF0000)  # White color for line
        main_group.append(line)

# Add dotted line to main group
create_dotted_line()

# Function to move car up
def move_car_up():
    global car_y
    car_y -= 1 if car_y > 0 else 0
    car_body.y = car_y
    wheel1.y = car_y - 1
    wheel2.y = car_y + 6
    wheel3.y = car_y - 1
    wheel4.y = car_y + 6

# Function to move car down
def move_car_down():
    global car_y
    car_y += 1 if car_y < SCREEN_HEIGHT - 8 else 0
    car_body.y = car_y
    wheel1.y = car_y - 1
    wheel2.y = car_y + 6
    wheel3.y = car_y - 1
    wheel4.y = car_y + 6

# Function to handle collision
def handle_collision():
    main_group.remove(car_body)
    main_group.remove(wheel1)
    main_group.remove(wheel2)
    main_group.remove(wheel3)
    main_group.remove(wheel4)
    # Create explosion
    for _ in range(5):
        debris = Rect(car_x + random.randint(-2, 4), car_y + random.randint(-2, 6), 1, 1, fill=0xCCCCCC)
        main_group.append(debris)
    # Refresh display
    display.refresh()
    # Waimelody import play_melodyt for 2 seconds
    time.sleep(2)
    # Reset car position and add back to display
    car_body.x = car_x
    car_body.y = car_y
    main_group.append(car_body)
    main_group.append(wheel1)
    main_group.append(wheel2)
    main_group.append(wheel3)
    main_group.append(wheel4)
  
# Function to create sound    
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
    #gpio_pin.direction = digitalio.Direction.OUTPUT


# Main loop
while True:
    
    play_sequence()
    #START WINDOW
    
    # Move road
    road.x = -road_offset
    road_offset = (road_offset + 1) % SCREEN_WIDTH 
    
    home.x = 115-road_offset
    home4.x = 85-road_offset
    home1.x = road_offset
    home2.x = 60-road_offset
    home3.x = 35-road_offset
    #buzzer.frequency = frequency*road_offset
    #buzzer = pwmio.PWMOut(buzzer_pin, duty_cycle=0, frequency=100, variable_frequency=True)
    # Check for button presses
    if button_up.value:
        #sound5.play_sequence()
        move_car_up()
        
    if button_down.value:
        move_car_down()

    # Check for collision with road edges
    if car_y <= 0 or car_y + 8 >= SCREEN_HEIGHT:
        handle_collision()

    # Refresh display
    display.refresh()
    # Pause briefly to control animation speed
    time.sleep(0.05)
 