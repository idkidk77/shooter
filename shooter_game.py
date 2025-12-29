from pygame import *
import random 
import time as t

win = display.set_mode((700, 500))
display.set_caption("Шутер")
background = transform.scale(image.load("galaxy.jpg"),(700,500))
clock = time.Clock()
mixer.init()
mixer.music.load('space.ogg')
mixer.music.play()
class GameSprite(sprite.Sprite):
    def __init__(self, player_image, player_x, player_y, size_x, size_y, player_speed):
        super().__init__()
        self.image = transform.scale(image.load(player_image), (size_x, size_y))
        self.speed = player_speed
        self.rect = self.image.get_rect()
        self.rect.x = player_x
        self.rect.y = player_y
    def reset(self):
        win.blit(self.image, (self.rect.x, self.rect.y))

class Player(GameSprite):
    def update(self):
        keys = key.get_pressed()
        if keys[K_LEFT] and self.rect.x > 5:
            self.rect.x -= self.speed
        if keys[K_RIGHT] and self.rect.x < 620:
            self.rect.x += self.speed
    def fire(self):
        bullet = Bullet('bullet.png', self.rect.centerx, self.rect.top, 10, 20, -15)
        bullets.add(bullet)
player = Player('rocket.png', 5, 420, 65, 65, 4)

fire_sound = mixer.Sound("fire.ogg")

lost = 0

class Enemy(GameSprite):
    def update(self):
        self.rect.y += self.speed
        global lost
        if self.rect.y > 500:
            self.rect.y = 0
            self.rect.x = random.randint(50, 620)
            lost = lost + 1

class Bullet(GameSprite):
    def update(self):
        self.rect.y += self.speed
        if self.rect.y < 0:
            self.kill()


bullets = sprite.Group()


kills = 0
            

game = True
finish = False

font.init()
font1 = font.Font(None, 36)

asteroids = sprite.Group()
for i in range(3):
    asteroid = Enemy("asteroid.png", random.randint(80, 620), -40, 65, 65, random.randint(1, 4))
    asteroids.add(asteroid)


monsters = sprite.Group()
for i in range(5):
    monster = Enemy("ufo.png", random.randint(80, 620), -40, 65, 65, random.randint(1, 3))
    monsters.add(monster)

hp = 3
patron = 0
rel = False


while game:
    for e in event.get():
        if e.type == QUIT:
            game = False 
        if e.type == KEYDOWN:
            if e.key == K_SPACE:
                if patron < 5 and rel == False:
                    player.fire()
                    fire_sound.play()
                    patron += 1
                if patron >= 5 and rel == False:
                    rel = True
                    rel_start = t.time()



    if finish != True:
        win.blit(background,(0,0))
        if rel == True:
            now = t.time()
            if now - rel_start < 3:
                reloa = font1.render("Wait, reload...", 1, (150, 0, 0))
                win.blit(reloa, (260, 460))
            else:
                patron = 0
                rel = False
        text_lose = font1.render("Пропущено:" + str(lost), 1, (255, 255, 255))
        win.blit(text_lose, (10, 50))
        
       

        player.update()
        player.reset()
        bullets.update()
        bullets.draw(win) 
        asteroids.update()
        asteroids.draw(win)
        monsters.update()
        monsters.draw(win)
        sprites_list = sprite.groupcollide(monsters, bullets, True, True) 

        for sprites in sprites_list:
            kills += 1
            monster = Enemy("ufo.png", random.randint(80, 620), -40, 65, 65, random.randint(1, 5))
            monsters.add(monster)
        text_win = font1.render("Счёт:" + str(kills), 1, (255, 255, 255))
        win.blit(text_win, (10, 20  ))
        if sprite.spritecollide(player, monsters, False) or lost >= 5:
            finish = True
            text_lost = font1.render("YOU LOSE!",1,(186, 7, 7))
            win.blit(text_lost, (350, 250))
        if kills == 5:
            finish = True
            text_winer = font1.render("YOU WIN!",1,(186, 7, 7))
            win.blit(text_winer, (350, 250))
        sprite.groupcollide(bullets, asteroids, True, False) 
        if sprite.spritecollide(player, asteroids, False) or sprite.spritecollide(player, monsters, False):
            sprite.spritecollide(player, asteroids, True)
            sprite.spritecollide(player, monsters, True)
            hp  -= 1
        if hp == 3:
            text_hp = font1.render(str(hp), 1, (0, 255, 0))
        if hp == 2:
            text_hp = font1.render(str(hp), 1, (255, 255, 0))
        if hp ==1:
            text_hp = font1.render(str(hp), 1, (255, 0, 0))
        win.blit(text_hp, (600, 10))
        
        display.update()
    clock.tick(60)









