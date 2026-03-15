import turtle
import random
import time
import math
import tkinter as tk

# ==========================================
# 1. ตั้งค่าหน้าจอ (พื้นที่กว้างขึ้น สเกล 20x20)
# ==========================================
screen = turtle.Screen()
screen.title("เกมล่าสมบัติคาร์ทีเซียน: สเกลโรงงาน 20x20")
screen.setup(width=1080, height=800)
screen.bgcolor("#1E293B")

# ปรับขนาดช่องให้เล็กลงเพื่อให้ตาราง 20x20 ยัดลงจอได้
CELL_SIZE = 20 
OFFSET_X = -200
OFFSET_Y = -100
GRAB_RADIUS = 0.0 # ขยายระยะ error นิดหน่อยเพราะสเกลใหญ่ขึ้น

level = 1
treasure_x = 0.0
treasure_y = 0.0

def draw_grid():
    drawer = turtle.Turtle()
    drawer.speed(0)
    drawer.hideturtle()
    drawer.color("#FFFFFF")
    drawer.pensize(1) # ปรับเส้นให้บางลงเพราะเส้นถี่ขึ้น
    
    # วาด 21 เส้น (พิกัด 0 ถึง 20)
    for i in range(21):
        # เส้นแนวตั้ง
        drawer.penup()
        drawer.goto(OFFSET_X + (i * CELL_SIZE), OFFSET_Y)
        drawer.pendown()
        drawer.goto(OFFSET_X + (i * CELL_SIZE), OFFSET_Y + (20 * CELL_SIZE))
        
        # แสดงตัวเลขเฉพาะขอบ 0 และ 20
        if i == 0 or i == 20:
            drawer.penup()
            drawer.goto(OFFSET_X + (i * CELL_SIZE), OFFSET_Y - 25)
            drawer.write(str(i), align="center", font=("Arial", 12, "bold"))
            
        # เส้นแนวนอน
        drawer.penup()
        drawer.goto(OFFSET_X, OFFSET_Y + (i * CELL_SIZE))
        drawer.pendown()
        drawer.goto(OFFSET_X + (20 * CELL_SIZE), OFFSET_Y + (i * CELL_SIZE))
        
        # แสดงตัวเลขเฉพาะขอบ 0 และ 20
        if i == 0 or i == 20:
            drawer.penup()
            drawer.goto(OFFSET_X - 25, OFFSET_Y + (i * CELL_SIZE) - 8)
            drawer.write(str(i), align="center", font=("Arial", 12, "bold"))

draw_grid()

# ==========================================
# 2. ระบบ Terminal Log
# ==========================================
log_pen = turtle.Turtle()
log_pen.hideturtle()
log_pen.penup()

log_messages = []

def print_log(message):
    global log_messages
    log_messages.append(message)
    if len(log_messages) > 4:
        log_messages.pop(0)
        
    log_pen.clear()
    log_pen.goto(-275, -280)
    log_pen.pendown()
    log_pen.fillcolor("#0F172A")
    log_pen.begin_fill()
    for _ in range(2):
        log_pen.forward(550)
        log_pen.left(90)
        log_pen.forward(120)
        log_pen.left(90)
    log_pen.end_fill()
    log_pen.penup()

    log_pen.color("#FFD900")
    for i, text in enumerate(log_messages):
        log_pen.goto(-255, -190 - (i * 25))
        log_pen.write(text, align="left", font=("Consolas", 11, "normal"))

# ==========================================
# 3. Object ในเกม (ปรับให้ขนาดเล็กลงตามสเกลตาราง)
# ==========================================
level_display = turtle.Turtle()
level_display.hideturtle()
level_display.penup()
level_display.color("white")
level_display.goto(0, OFFSET_Y + (20.5 * CELL_SIZE))

treasure = turtle.Turtle()
treasure.shape("circle")
treasure.shapesize(0.4, 0.4) # ลดขนาดสมบัติ
treasure.color("#FBBF24")
treasure.penup()

robot = turtle.Turtle()
robot.shape("square")
robot.shapesize(0.4, 0.4) # ลดขนาดหุ่นยนต์
robot.color("#EF4444")
robot.penup()
robot.speed(3)

# ==========================================
# 4. ระบบ UI แบบฝังหน้าจอ 
# ==========================================
canvas = screen.getcanvas()
root = canvas.winfo_toplevel()

ui_frame = tk.Frame(root, bg="#1E293B")
ui_frame.place(relx=0.5, rely=0.68, anchor="center")

tk.Label(ui_frame, text="พิกัด (X, Y):", fg="white", bg="#1E293B", font=("Arial", 12, "bold")).pack(side=tk.LEFT, padx=5)

entry_box = tk.Entry(ui_frame, font=("Consolas", 14), width=12, justify="center")
entry_box.pack(side=tk.LEFT, padx=5)
entry_box.focus()

submit_btn = tk.Button(ui_frame, text="ส่งคำสั่ง (Enter)", font=("Arial", 10, "bold"), bg="#FFFFFF", fg="black")
submit_btn.pack(side=tk.LEFT, padx=5)

# ==========================================
# 5. ลอจิกการทำงานของเกม
# ==========================================
def update_level_display():
    level_display.clear()
    level_display.write(f"ด่านที่ (Level): {level}", align="center", font=("Arial", 16, "bold"))

def next_level():
    global treasure_x, treasure_y, level
    update_level_display()
    
    # สุ่มพิกัดใหม่ตั้งแต่ 1.0 ถึง 19.0
    treasure_x = round(random.uniform(1.0, 19.0), 1)
    treasure_y = round(random.uniform(1.0, 19.0), 1)
    
    treasure.goto(OFFSET_X + (treasure_x * CELL_SIZE), OFFSET_Y + (treasure_y * CELL_SIZE))
    treasure.showturtle()
    
    robot.color("#EF4444")
    robot.goto(OFFSET_X, OFFSET_Y)
    
    print_log(f"--- เริ่มด่านที่ {level} ---")
    print_log("พื้นที่ 20x20 ป้อนพิกัด X, Y (เช่น 12.5, 8.2)")

def process_input(event=None):
    global level
    
    user_input = entry_box.get()
    entry_box.delete(0, tk.END)
    
    if user_input.strip() == "":
        return
        
    try:
        parts = user_input.split(',')
        target_x = float(parts[0].strip())
        target_y = float(parts[1].strip())
        
        # ขยายขอบเขตพิกัดเป็น 0 ถึง 20
        if not (0.0 <= target_x <= 20.0 and 0.0 <= target_y <= 20.0):
            print_log("Error: พิกัดต้องอยู่ระหว่าง 0.0 ถึง 20.0 ครับ")
            return

        print_log(f"> วิ่งไปที่แกน X: {target_x}, Y: {target_y}")
        
        robot.goto(OFFSET_X + (target_x * CELL_SIZE), OFFSET_Y)
        robot.goto(OFFSET_X + (target_x * CELL_SIZE), OFFSET_Y + (target_y * CELL_SIZE))
        
        distance = math.sqrt((target_x - treasure_x)**2 + (target_y - treasure_y)**2)
        
        if distance <= GRAB_RADIUS:
            print_log(f"แม่นเป๊ะ! สั่ง myservo1 หมุนแกน Z เล็งเป้า...")
            robot.color("#D0FF00")
            screen.update()
            time.sleep(1)
            
            print_log(f"สั่ง myservo2 หนีบสมบัติ! กำลังกลับฐาน...")
            treasure.hideturtle()
            robot.goto(OFFSET_X, OFFSET_Y)
            
            level += 1
            next_level()
        else:
            print_log(f"พลาดไป {round(distance, 2)} หน่วย! (เป้าหมายคือ {treasure_x}, {treasure_y})")
            time.sleep(1.5)
            print_log("กลับฐานเพื่อเริ่มใหม่...")
            robot.goto(OFFSET_X, OFFSET_Y)
            
    except (ValueError, IndexError):
        print_log("รูปแบบผิด! กรุณาพิมพ์เลขคั่นด้วยลูกน้ำ เช่น 12.5, 8.2")

root.bind('<Return>', process_input)
submit_btn.config(command=process_input)

next_level()
turtle.done()