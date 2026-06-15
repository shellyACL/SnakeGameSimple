from graphics import Canvas
import random
import time

CANVAS_WIDTH = 800
CANVAS_HEIGHT = 800
CELL_SIZE = 20
RADII = [10, 7, 5, 7, 10]

def main():
    canvas = Canvas(CANVAS_WIDTH, CANVAS_HEIGHT)
    menu_inicial(canvas)

    start_x = (CANVAS_WIDTH // 2) // CELL_SIZE * CELL_SIZE
    start_y = (CANVAS_HEIGHT // 2) // CELL_SIZE * CELL_SIZE

    snake = [
        [start_x, start_y],
        [start_x - CELL_SIZE, start_y],
        [start_x - 2 * CELL_SIZE, start_y]
    ]

    direction = "Right"
    next_direction = "Right"

    foods = []
    last_spawn = time.time()
    points = 0
    speed = 0.12
    while True:
        now = time.time()

        if now - last_spawn >= 10:
            grid_x = random.randrange(0, CANVAS_WIDTH, CELL_SIZE)
            grid_y = random.randrange(0, CANVAS_HEIGHT, CELL_SIZE)

            foods.append({
                "x": grid_x + CELL_SIZE // 2,
                "y": grid_y + CELL_SIZE // 2,
                "created": now,
                "step": 0
            })

            last_spawn = now

        for food in foods[:]:
            if now - food["created"] >= 30:
                foods.remove(food)

        key = canvas.get_last_key_press()

        if key == "UP_ARROW" and direction != "Down":
            next_direction = "Up"
        elif key == "DOWN_ARROW" and direction != "Up":
            next_direction = "Down"
        elif key == "LEFT_ARROW" and direction != "Right":
            next_direction = "Left"
        elif key == "RIGHT_ARROW" and direction != "Left":
            next_direction = "Right"

        direction = next_direction

        head_x, head_y = snake[0]

        if direction == "Up":
            head_y -= CELL_SIZE
        elif direction == "Down":
            head_y += CELL_SIZE
        elif direction == "Left":
            head_x -= CELL_SIZE
        elif direction == "Right":
            head_x += CELL_SIZE

        new_head = [head_x, head_y]

        if (
            head_x < 0 or head_x >= CANVAS_WIDTH or
            head_y < 0 or head_y >= CANVAS_HEIGHT
        ):
            print("¡Game Over! You hit the wall.")
            break

        if new_head in snake:
            print("¡Game Over! you hit yourself.")
            break

        snake.insert(0, new_head)
        snake.pop()

        grow = 0
        

        for food in foods[:]:
            food_center_x = food["x"]
            food_center_y = food["y"]

            head_left = snake[0][0]
            head_top = snake[0][1]

            if (
                head_left <= food_center_x < head_left + CELL_SIZE and
                head_top <= food_center_y < head_top + CELL_SIZE
            ):
                foods.remove(food)
                points = points + 20
                grow += 1
                if (grow % 5 == 0 and speed > 0.03):
                    speed = speed - 0.01


        for _ in range(grow):
            snake.append(snake[-1][:])

        canvas.clear()

        for segment in snake:
            canvas.create_rectangle(
                segment[0],
                segment[1],
                segment[0] + CELL_SIZE,
                segment[1] + CELL_SIZE,
                "green"
            )

        for food in foods:
            food["step"] += 1
            r = RADII[food["step"] % len(RADII)]

            canvas.create_oval(
                food["x"] - r,
                food["y"] - r,
                food["x"] + r,
                food["y"] + r,
                "black"
            )
        canvas.create_text(20, 20, text=f"Puntos: {points}", font="Arial",  font_size=16, color="black" )

        time.sleep(speed)
    game_o(canvas, points)

def menu_inicial(canvas):
    menu = True
    while menu:
        canvas.clear()
        canvas.create_text(CANVAS_WIDTH // 2 - 120, CANVAS_HEIGHT // 2 - 50, 
                           text="SNAKE GAME", font="Arial", font_size=40, color="green")
        canvas.create_text(CANVAS_WIDTH // 2 - 100, CANVAS_HEIGHT // 2 + 10, 
                           text="Press SPACE for start", font="Arial", font_size=20, color="green")
        canvas.create_text(CANVAS_WIDTH // 2 - 110, CANVAS_HEIGHT // 2 + 30, 
                           text="Use the arrow keys to move", font="Arial", font_size=20, color="black")        
        key_menu = canvas.get_last_key_press()
        if key_menu == "SPACE":  
            menu = False   
            
        time.sleep(0.1)
    conteo = ["3", "2", "1", "¡GO!"]
    for elemento in conteo:
        canvas.clear()
        color_texto = "green" if elemento == "¡GO!" else "red"
        canvas.create_text(CANVAS_WIDTH // 2 - 30, CANVAS_HEIGHT // 2 - 20, 
        text=elemento, font="Arial", font_size=50, color="black")
        time.sleep(1)

def game_o(canvas, points):
    canvas.clear()
    canvas.create_text(CANVAS_WIDTH // 2 - 100, CANVAS_HEIGHT // 2 - 20, 
                       text="GAME OVER", font="Arial",  font_size=30, color="red")
    canvas.create_text(CANVAS_WIDTH // 2 - 80, CANVAS_HEIGHT // 2 + 30, 
                       text=f"Final Point: {points}", font="Arial", font_size=20, color="black")
    time.sleep(3)
    print("Final Point:", points)

if __name__ == '__main__':
    main()