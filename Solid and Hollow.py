import pygame as py

py.init()

window = py.display.set_mode((400, 400))

window.fill((255, 255, 255))

GREEN = (0, 255, 0)

py.draw.circle(window, GREEN, (300, 300), 50)
py.draw.circle(window, GREEN, (100, 100), 67, 7)
py.draw.rect(window, (0, 0, 0), py.Rect(274, 274, 60, 60), 9)
text = py.font.Font(None, 36).render("!P!Y!G!A!M!E!", True, py.Color("orange"))
text_rect = text.get_rect(center = (400 // 2, 300 // 2 + 100))
window.blit(text, text_rect)

py.display.update()

running = True

while running:
    for event in py.event.get():
        if event.type == py.QUIT:
            running = False
    
py.quit()