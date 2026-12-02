    #Create your own shooter

from pygame import *
from random import randint
from time import time as timer

class GameSprite(sprite.Sprite):
    def __init__(self, player_image, player_x, player_y, size_x, size_y, player_speed):
        super().__init__()
        self.image = transform.scale(image.load(player_image), (size_x, size_y))
        self.speed = player_speed
        self.rect = self.image.get_rect()
        self.rect.x = player_x
        self.rect.y = player_y

    def reset(self):
        window.blit(self.image, (self.rect.x, self.rect.y))

class Player(GameSprite):
    def update(self):
        keys = key.get_pressed()
        if keys[K_LEFT] and self.rect.x > 5:
            self.rect.x -= self.speed
        if keys[K_RIGHT] and self.rect.x < win_width -80:
            self.rect.x += self.speed

    def fire(self):
        bullet = Bullet('bullet.png', self.rect.centerx, self.rect.top, 15, 20, -10)
        bullets.add(bullet)

class Bullet(GameSprite):
    def update(self):
        self.rect.y += self.speed
        if self.rect.y < 0:
            self.kill()

lost = 0
score = 0  
class Enemy(GameSprite):
    def update(self):
        self.rect.y += self.speed
        global lost 
        if self.rect.y > win_height:
            self.rect.x = randint(80, win_width - 80)
            self.rect.y = 0
            lost = lost + 1


win_width = 700
win_height = 500
window = display.set_mode((win_width, win_height))

rocket = Player('rocket.png', 5, win_height - 100, 80, 100, 10)

monsters = sprite.Group()
for i in range(5):
    monster = Enemy('ufo.png', randint(80, win_width - 80), -40, 80, 50, randint(1, 5))
    monsters.add(monster)


asteroids = sprite.Group()
for i in range(3):
    asteroid = Enemy('asteroid.png', randint(30, win_width - 30), -40, 80, 50, randint(1, 7))
    asteroids.add(asteroid)

bullets = sprite.Group()

game = True
clock = time.Clock()
FPS = 60
finish = False
goal = 10
max_lost = 10
life = 10

background = transform.scale(
    image.load("galaxy.jpg"), (win_width, win_height)
)

mixer.init()
mixer.music.load('space.ogg')
mixer.music.play()

font.init()
font2 = font.Font(None, 36)

font1 = font.Font(None, 80)
win = font1.render('YOU WIN!', True, (255, 255, 255))
lose = font1.render('YOU LOSE!', True, (180, 0, 0))


fire_sound = mixer.Sound('fire.ogg')

rel_time = False
num_fire = 0

while game:
    for e in event.get():
        if e.type == QUIT:
            game = False    
        elif e.type == KEYDOWN:
            if e.key == K_SPACE:
                if num_fire < 15 and rel_time == False:
                    num_fire = num_fire + 1
                    fire_sound.play()
                    rocket.fire()

                if num_fire >= 15 and rel_time == False:
                    last_time = timer()
                    rel_time = True


                fire_sound.play()
                rocket.fire()
    if finish != True:
        window.blit(background,(0, 0))
        rocket.reset()
        rocket.update()
        monsters.update()
        monsters.draw(window)
        
        bullets.update()
        bullets.draw(window)

        # reload
        if rel_time == True:
            now_time = timer()

            if now_time - last_time < 1:
                reload = font2.render('Wait, reload...', 1, (150, 0, 0))
                window.blit(reload, (260,460))

            else:
                num_fire = 0
                rel_time = False





        collides = sprite.groupcollide(monsters, bullets, True, True)
        for c in collides:
            score = score + 1
            monster = Enemy('ufo.png', randint(80, win_width - 80), -40, 80, 50, randint(1, 5))
            monsters.add(monster)

        if sprite.spritecollide(rocket, monsters, False) or sprite.spritecollide(rocket, asteroids, False):
            sprite.spritecollide(rocket, monsters, True)
            sprite.spritecollide(rocket, asteroids, True)
            life = life -1
            
        if life == 0 or lost >= max_lost:
            finish = True
            window.blit(lose, (200,200))

        # if sprite.spritecollide(rocket, monsters, False) or lost >= max_lost:
        #     finish = True
        #     window.blit(lose, (200, 200))

        if score >= goal:
            finish = True
            window.blit(win, (200, 200))

        text_lose = font2.render("Missed: " + str(lost), 1, (255, 255, 255))
        window.blit(text_lose, (10, 50))

        text_score = font2.render("score: " + str(score), 1, (255, 255, 255))
        window.blit(text_score, (10, 20))

        if life == 3:
           life_color = (0, 150, 0)
        if life == 2:
           life_color = (150, 150, 0)
        if life == 1:
           life_color = (150, 0, 0)

        text_life = font1.render(str(life), 1, (0, 0, 0     ))

    display.update()
    clock.tick(FPS)