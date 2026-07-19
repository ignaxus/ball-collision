"""
Ball Collision Game
A simple 2D ball collision game built with Python and pygame.

Copyright (c) 2022-2026 Veratic Labs
Licensed under the Apache License, Version 2.0
"""

#import modules
import sys
import pygame
from random import randint

#class to control the game
class Game:
	def __init__(self):
		#initialize
		pygame.init()
		self.screen=pygame.display.set_mode((1000,600))
		self.bg_colour=(230,230,230)
		pygame.display.set_caption('弹弹球')

		self.rect=Rectangle(self)
		self.circle=Circle(self)
		self.over=Gameover(self)
		
		self.score=0
		self.sb=Score(self)

		self.game_active = True

	def operating_keydown_event(self,event):
		if event.key==pygame.K_UP:
			self.rect.moving_up=True
		if event.key==pygame.K_DOWN:
			self.rect.moving_down=True
		if event.key==pygame.K_RIGHT:
			self.rect.moving_right=True
		if event.key==pygame.K_LEFT:
			self.rect.moving_left=True
		if event.key==pygame.K_q:
			sys.exit()

	def operating_keyup_event(self,event):
		if event.key==pygame.K_UP:
			self.rect.moving_up=False
		if event.key==pygame.K_DOWN:
			self.rect.moving_down=False
		if event.key==pygame.K_RIGHT:
			self.rect.moving_right=False
		if event.key==pygame.K_LEFT:
			self.rect.moving_left=False

	def check_event(self):
		for event in pygame.event.get():
			if event.type==pygame.QUIT:
				sys.exit()
			elif event.type==pygame.KEYDOWN:
				if event.key == pygame.K_r and not self.game_active:
					self.reset_game()
				else:
					self.operating_keydown_event(event)
			elif event.type==pygame.KEYUP:
				self.operating_keyup_event(event)

	def update_score(self):
		self.sb.score=self.circle.collide

	def adjust_position(self):
		self.circle.rect_x=self.rect.rect_x
		self.circle.rect_y=self.rect.rect_y

	def reset_game(self):
		self.rect = Rectangle(self)
		self.circle = Circle(self)
		self.score = 0
		self.sb = Score(self)
		self.game_active = True

	def update_screen(self):
		self.screen.fill(self.bg_colour)

		if self.game_active:
			self.rect.update_position()
			self.adjust_position()
			self.circle.update_position()
			self.update_score()

			self.rect.draw_rect()
			self.circle.draw_circle()	
			self.sb.show_score()

		if not self.game_active:
			self.over.prep_text(self)
			self.over.draw_bg()
			self.over.draw_text(self)

	def run_game(self):
		while True:
			self.check_event()
			self.update_screen()
			pygame.display.flip()


#class to control the rectangle
class Rectangle:
	def __init__(self,game):
		self.screen=game.screen
		self.colour=60,60,60

		self.length=200
		self.width=25

		self.rect_x=500-1/2*self.length
		self.rect_y=600-self.width

		self.moving_up=False
		self.moving_down=False
		self.moving_left=False
		self.moving_right=False

	def update_position(self):
		if self.moving_up and self.rect_y>=0:
			self.rect_y-=0.5
		if self.moving_down and self.rect_y<=600-self.width:
			self.rect_y+=0.5
		if self.moving_left and self.rect_x>=0:
			self.rect_x-=0.5
		if self.moving_right and self.rect_x<=1000-self.length:
			self.rect_x+=0.5

	def draw_rect(self):
		self.rect=[self.rect_x,self.rect_y,self.length,self.width]
		pygame.draw.rect(self.screen,self.colour,self.rect)


#class to control the circle
class Circle:
	def __init__(self,game):
		self.screen=game.screen
		self.colour=60,60,60
		self.rect=game.rect
		self.game = game

		self.radius=25
		self.circle_x=randint(self.radius,1000-self.radius)
		self.circle_y=randint(self.radius,300-self.radius)
		
		self.x_speed=0.1
		self.y_speed=0.1

		self.collide=0

	def wall_collision(self):
		if self.circle_x>=1000-self.radius or self.circle_x<=0+self.radius:
			self.x_speed=-self.x_speed
		if self.circle_y<=0+self.radius:
			self.y_speed=-self.y_speed

	def rect_collision(self):
		Y= self.rect_y - self.radius<= self.circle_y<= self.rect_y + self.rect.width + self.radius
		X = self.rect_x <= self.circle_x <= self.rect_x + self.rect.length
		if Y and X:
			self.y_speed=-self.y_speed
			self.collide+=1
		
		if self.circle_y>=600-self.radius:
			self.game.game_active = False

	def update_position(self):
		self.circle_x+=self.x_speed
		self.circle_y+=self.y_speed
		self.wall_collision()
		self.rect_collision()

	def draw_circle(self):
		self.circle=[self.circle_x,self.circle_y]
		pygame.draw.circle(self.screen,self.colour,self.circle,self.radius)

class Score:
	def __init__(self,game):
		self.screen=game.screen
		self.screen_rect=self.screen.get_rect()
		self.text_colour=(30,30,30)
		self.font=pygame.font.SysFont(None,100)

		self.score=0
		
	def prep_score(self,game):
		score_str=str(self.score)
		self.score_image=self.font.render(score_str,True,self.text_colour,game.bg_colour)
		self.score_rect=self.score_image.get_rect()
		self.score_rect.midtop=self.screen_rect.midtop

	def show_score(self):
		self.prep_score(game)
		self.screen.blit(self.score_image,self.score_rect)

class Gameover:
	def __init__(self,game):
		self.screen=game.screen
		self.screen_rect=self.screen.get_rect()
		self.rect_colour=(255,0,0)
		self.text_colour=(255,255,255)
		self.font=pygame.font.SysFont(None,100)

	def prep_text(self,game):
		content='Game Over'
		self.image=self.font.render(content,True,self.text_colour)
		self.rect=self.image.get_rect()
		self.rect.x=500-1/2*self.rect.width
		self.rect.y=300
		
	def draw_text(self,game):
		self.screen.blit(self.image,self.rect)

	def draw_bg(self):
		self.rect=[self.rect.x,self.rect.y,self.rect.width,self.rect.height]
		pygame.draw.rect(self.screen,self.rect_colour,self.rect)

if __name__=='__main__':
	game=Game()
	game.run_game()
			