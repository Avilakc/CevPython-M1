# Faça um programa em python que abra e reproduza o aúdio de um arquivo MP3
# Pesquisar a biblioteca

import pygame
pygame.init()
pygame.mixer.music.load('Arquivo de Musica')
pygame.mixer.music.play()
pygame.event.wait()