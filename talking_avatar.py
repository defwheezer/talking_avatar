# To supress all the ALSA messages, import souddevice first
import sounddevice as sd
import soundfile as sf

# GPIO Raspi 5
from gpiozero import Device, LED, MotionSensor, Button
from gpiozero.pins.lgpio import LGPIOFactory

# Importing the pygame module
import pygame
from pygame.locals import *

import pyaudio

#imports for real-time volume measure
import sox

import os
from os import path
from pydub import AudioSegment, effects

import wave
import numpy as np
import time
from time import strftime
from datetime import datetime

from piper.voice import PiperVoice

import sys, math
import random

# Set lgpio backend for Raspberry Pi 5
Device.pin_factory = LGPIOFactory()
led = LED(22)
button = Button(17,pull_up=False,bounce_time=0.2)
PIR = MotionSensor(23)

# piper command line test:
#echo "Text you want to speak" | piper --model /home/pi/pygame/lib/python3.11/site-packages/piper/en_US-hfc_male-medium.onnx --output_file output.wav

# piper ttts setup
voicedir = "/home/pi/pygame/lib/python3.11/site-packages/piper/" #Where onnx model files are stored on pi5
# load voice model and voice for tts
model = voicedir+"en_US-hfc_male-medium.onnx"
print ("voice loading...")
voice = PiperVoice.load(model)
print ("voice loaded")


PIRmotion = False
PIR_current_time = int(time.time())
PIR_start_time = int(time.time())
PIR_total_time=0
#print("PIR_current_time: ",PIR_current_time, ", PIR_start_time: ",PIR_start_time)

HEIGHT = 1000 # screen HEIGHT (width if screen rotated!)
WIDTH = 900 #screen WIDTH (height if screen rotated!)

# Define colors
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
RED = (255, 0, 0)
philosophy_text = "this is test philosophy_text text!"
# Initiate pygame
pygame.init()
pygame.font.init() # Initialize the font module
font_size = 40
font = pygame.font.SysFont('Arial', 30, italic=True)
font2 = pygame.font.SysFont('Arial', 60, bold=True)
text_box_rect = pygame.Rect(50, 860, 700, 200)
text_surface = font.render(philosophy_text, True, WHITE)
text_rect = text_surface.get_rect()

# Create a display surface object
screen = pygame.display.set_mode((WIDTH, HEIGHT),pygame.FULLSCREEN)
#screen = pygame.display.set_mode((WIDTH, HEIGHT))

# Hide the mouse cursor initially
pygame.mouse.set_visible(False)

# Creating a new clock object to
clock = pygame.time.Clock()

# set framerate
clock.tick(60)

# set the position of the head on the screen
head_x = 0
head_y = 0

# wave file to speak
# use full path if outside this folder

file_path_prog = "/home/pi/pygame/talking_avatar/"
file_path_images = "/home/pi/pygame/talking_avatar/images/"
file_path_sounds = "/home/pi/pygame/talking_avatar/sounds/"

#philosophy quotes
quotes_arr = []

# make wav file array
phil_wav_arr = []
phil_qoute_count = 5 # number of quotes in file

i=1
while i <= phil_qoute_count:
	file_path_phil = file_path_sounds + "philosophy_quotes/philosophy_"+str(i)+".wav"
	phil_wav_arr.append(file_path_phil)
	i=i+1	
print("Total philosophy wav file in array: ",len(phil_wav_arr))

# array to hold the text for each qoute
phil_text_arr = []

silence_1sec = file_path_sounds + "silence_1sec.wav"
silence_2sec = file_path_sounds + "silence_2sec.wav"

print("Get image files...")
black_out_shape = file_path_images + "black_out.jpg"

smoke_shape1 = file_path_images + "smoke0.jpg"
smoke_shape2 = file_path_images + "smoke1.jpg"
smoke_shape3 = file_path_images + "smoke2.jpg"
smoke_shape4 = file_path_images + "smoke3.jpg"
smoke_shape5 = file_path_images + "smoke4.jpg"
smoke_shape6 = file_path_images + "smoke5.jpg"
smoke_shape7 = file_path_images + "smoke6.jpg"
smoke_shape8 = file_path_images + "smoke7.jpg"
smoke_shape9 = file_path_images + "smoke8.jpg"
smoke_shape10 = file_path_images + "smoke9.jpg"
smoke_shape11 = file_path_images + "smoke10.jpg"
smoke_shape12 = file_path_images + "smoke11.jpg"
smoke_shape13 = file_path_images + "smoke12.jpg"
smoke_shape14 = file_path_images + "smoke13.jpg"
smoke_shape15 = file_path_images + "smoke14.jpg"
smoke_shape16 = file_path_images + "smoke15.jpg"
smoke_shape17 = file_path_images + "smoke16.jpg"
smoke_shape18 = file_path_images + "smoke17.jpg"
smoke_shape19 = file_path_images + "smoke18.jpg"

fade_shape1 = file_path_images + "smoke0_0.jpg"
fade_shape2 = file_path_images + "smoke0_1.jpg"
fade_shape3 = file_path_images + "smoke0_2.jpg"
fade_shape4 = file_path_images + "smoke0_3.jpg"

# image ref for mouth shape
mouth_shape1= file_path_images + "mouth0_eyes_closed.jpg"
mouth_shape2= file_path_images + "mouth0.jpg"

# speaking face
mouth_shape3 = file_path_images + "mouth0.jpg"
mouth_shape3b = file_path_images + "mouth0_eyes_closed.jpg"
mouth_shape4 = file_path_images + "mouth1.jpg"
mouth_shape5 = file_path_images + "mouth2.jpg"
mouth_shape6 = file_path_images + "mouth3.jpg"
mouth_shape7 = file_path_images + "mouth4.jpg"
mouth_shape8 = file_path_images + "mouth5.jpg"

mouth_shape9= file_path_images + "mouth_closed1.jpg"
mouth_shape10 = file_path_images + "mouth_closed2.jpg"
mouth_shape11 = file_path_images + "mouth_closed3.jpg"
mouth_shape12 = file_path_images + "mouth_closed4.jpg"
mouth_shape13 = file_path_images + "mouth_closed5.jpg"
mouth_shape14 = file_path_images + "mouth_closed6.jpg"
mouth_shape15 = file_path_images + "mouth_closed7.jpg"
mouth_shape16 = file_path_images + "mouth_closed8.jpg"
mouth_shape17 = file_path_images + "mouth_closed9.jpg"
mouth_shape18 = file_path_images + "mouth_closed10.jpg"
print("Retrieved image files")

black_out = pygame.image.load(black_out_shape)
fade1 = pygame.image.load(fade_shape1)
fade2 = pygame.image.load(fade_shape2)
fade3 = pygame.image.load(fade_shape3)
fade4 = pygame.image.load(fade_shape4)

smoke1 = pygame.image.load(smoke_shape1)
smoke2 = pygame.image.load(smoke_shape2)
smoke3 = pygame.image.load(smoke_shape3)
smoke4 = pygame.image.load(smoke_shape4)
smoke5 = pygame.image.load(smoke_shape5)
smoke6 = pygame.image.load(smoke_shape6)
smoke7 = pygame.image.load(smoke_shape7)
smoke8 = pygame.image.load(smoke_shape8)
smoke9 = pygame.image.load(smoke_shape9)
smoke10 = pygame.image.load(smoke_shape10)
smoke11 = pygame.image.load(smoke_shape11)
smoke12 = pygame.image.load(smoke_shape12)
smoke13 = pygame.image.load(smoke_shape13)
smoke14 = pygame.image.load(smoke_shape14)
smoke15 = pygame.image.load(smoke_shape15)
smoke16 = pygame.image.load(smoke_shape16)
smoke17 = pygame.image.load(smoke_shape17)
smoke18 = pygame.image.load(smoke_shape18)
smoke19 = pygame.image.load(smoke_shape19)

# resting face, eyes closed
mouth1 = pygame.image.load(mouth_shape1)

# talking face
mouth2 = pygame.image.load(mouth_shape2)
mouth3 = pygame.image.load(mouth_shape3)
mouth3b = pygame.image.load(mouth_shape3b)
mouth4 = pygame.image.load(mouth_shape4)
mouth5 = pygame.image.load(mouth_shape5)
mouth6 = pygame.image.load(mouth_shape6)
mouth7 = pygame.image.load(mouth_shape7)

# resting face
mouth8 = pygame.image.load(mouth_shape8)
mouth9 = pygame.image.load(mouth_shape9)
mouth10 = pygame.image.load(mouth_shape10)
mouth11 = pygame.image.load(mouth_shape11)
mouth12 = pygame.image.load(mouth_shape12)
mouth13 = pygame.image.load(mouth_shape13)
mouth14 = pygame.image.load(mouth_shape14)
mouth15 = pygame.image.load(mouth_shape15)
mouth16 = pygame.image.load(mouth_shape16)
mouth17 = pygame.image.load(mouth_shape17)
mouth18 = pygame.image.load(mouth_shape18)

mouth_arr = [mouth9,mouth10,mouth11,mouth12,mouth13,mouth14,mouth15,mouth16,mouth17,mouth18]

def on_button_pressed():
	print("Button pressed!")
	global PIR_start_time,motion
	#restart motion timer to replay <=1 section
	PIR_start_time = int(time.time())
	motion = True
	
def on_motion_detected():
	global PIRmotion
	PIRmotion = True
	print("Motion detected!")
	led.on()

def on_no_motion_detected():
	global PIRmotion
	print("Motion stopped.")
	PIRmotion = False
	led.off()

# draw some text into an area of a surface
# automatically wraps words
# returns any text that didn't get blitted
def drawText(surface, text, color, rect, font, aa=False, bkg=None):
    #print("Draw text: ",text)
    rect = pygame.Rect(rect)
    y = rect.top
    #print("rect.top: ",rect.top, ", rect.bottom: ",rect.bottom, " rect.width: ",rect.width)
    lineSpacing = -2

    # get the height of the font
    fontHeight = font.size("Tg")[1]

    while text:
        i = 1

        # determine if the row of text will be outside our area
        if y + fontHeight > rect.bottom:
            break

        # determine maximum width of line
        while font.size(text[:i])[0] < rect.width and i < len(text):
            i += 1

        # if we've wrapped the text, then adjust the wrap to the last word      
        if i < len(text): 
            i = text.rfind(" ", 0, i) + 1

        # render the line and blit it to the surface
        if bkg:
            image = font.render(text[:i], 1, color, bkg)
            image.set_colorkey(bkg)
        else:
            image = font.render(text[:i], aa, color)

        surface.blit(image, (rect.left, y))
        y += fontHeight + lineSpacing

        # remove the text we just blitted
        text = text[i:]

    return text
	
def openFile(fn):
	i = 1
	filename = fn
	print("File name to open: ",filename)
	with open(filename) as file:
		for line in file:
			# remove carraige return if any
			text = line.rstrip()
			#print(i,": ",text)
			arr = text.split(":::")
			#print("clean_text: ",arr[0])
			#print("author: ",arr[1])
			phil_text_arr.append(arr[0] + " --"+arr[1])
			i=i+1
	print("Total number of saying is array: ",len(phil_text_arr))

def apply_sox(filename):
	# Define input and output file paths
	print("Start sox on file: ",filename)
	input_filepath = filename
	output_filepath = "temp/"+"time_effects.wav"
	print("Input file: ",input_filepath ,", output file: ",output_filepath)
	# Create a transformer object
	tfm = sox.Transformer()
	print("sox.Transformer made")
	# Shift the pitch up by 2 semitones (or -2 to shift down)
	semitones_to_shift = -3

	tfm.pitch(semitones_to_shift)
	#tfm.flanger()
	tfm.bass(gain_db=20)
	#tfm.echo(gain_in = 0.8, gain_out = 0.4, n_echos = 1,delays = [60],decays = [0.4])
	#tfm.reverb(room_scale=60)
	#tfm.chorus(n_voices=6)

	# default reverb(reverberance: float = 50, high_freq_damping: float = 50, room_scale: float = 100, stereo_depth: float = 100, pre_delay: float = 0, wet_gain: float = 0, wet_only: bool = False)

	tfm.build(input_filepath, output_filepath)

	print(f"Reverbed audio saved to {output_filepath}")
	return output_filepath

def process_wav(src_file):
	# pydub effects
	input_file = src_file # mp3
	output_file = "temp/time_normalized.wav" # wav

	# convert wav to mp3
	sound = AudioSegment.from_wav(input_file)
	sound = effects.normalize(sound)
	sound.export(output_file, format="wav")
	return output_file

def playTime():
	date = datetime.now()
	hour = date.strftime("%-I")
	minute = date.strftime("%-M")
	am_pm = date.strftime("%p")
	day = date.strftime("%d")    # Results in '23'
	month = date.strftime("%B")  # Results in 'October'
	year = date.strftime("%y")
	whole_date = date.strftime("%d/%m/%y")   # Results in '23/10/17'
	full_datetime = date.strftime("%d/%m/%y at %-H:%M%p") # Results in 23/10/17 at 09:20AM
	#if zero then skip, else if leading zero (01,02, etc) change '0' to 'oh':
	if int(minute) == 0:
		minute = " "
	elif int(minute) < 10:
		minute = " oh " + str(minute)
	speakTime = "Today is " + month + " " + day+ ". " + year + ". The current time is " + hour + " " + minute + " " + am_pm
	print("speakTime text: ",speakTime)
	try:
		filename = "temp/"+"current_time"+".wav"
		print("file name made: ",filename)
		wav_file = wave.open(filename, 'w')
		wav_file.setnchannels(1)
		wav_file.setframerate(22050)
		wav_file.setsampwidth(2)
		print("wav_file opened")
	except:
		print("Something went wrong making wave file: ",filename)
	try:
		audio = voice.synthesize_wav(speakTime, wav_file)
		print("audio file synthesized")
		wav_file.close()
		print(f"Audio saved to {filename}")
	except:
		print("Something went wrong synthesizing: ",speakTime)
		wav_file.close()
	# apply effects
	#play wav file
	filename = apply_sox(filename)
	fileToPlay = process_wav(filename)
	speak_wav(fileToPlay)
	
def speak_wav(toSpeak):
	
	filename=toSpeak #wav file
	
	# trim to get file number
	if(filename.count("philosophy") == 1):
		nameWithNumber = filename.strip(".wav")
		print("nameWithNumber: ",nameWithNumber)
		nameNumber_arr = nameWithNumber.split("_")
		wavNumber = nameNumber_arr[1]
		print("wavNumber: ",wavNumber)
		philosophy_text = phil_text_arr[int(wavNumber)-1]
	else:
		philosophy_text = ""
		
	# Configuration
	CHUNK = 1536   # Number of frames per buffer
	#CHUNK = 512   # Number of frames per buffer, higher numer = longer latency - use this one for windows
	#CHUNK = 1024  # Number of frames per buffer
	try:
		print("Try to open: ",filename)
		wf = wave.open(filename, 'rb')

		print("Initialize PyAudio...")
		# Initialize PyAudio
		p = pyaudio.PyAudio()

		print("Open a streaming play back...")
		# Open a streaming play back
		stream = p.open(format=p.get_format_from_width(wf.getsampwidth()),
						channels=wf.getnchannels(),
						rate=wf.getframerate(),
						output=True)

		print(f"Playing '{filename}' and monitoring levels...")

		# Read data in chunks
		data = wf.readframes(CHUNK)
		while data:
			# Play the audio chunk
			stream.write(data)

			# Process the data to get the audio level
			# Convert byte data to numpy array
			audio_data = np.frombuffer(data, dtype=np.int16) # assuming 16-bit WAV

			# Calculate the average amplitude (absolute mean) as the "level"
			# A higher average indicates a louder sound
			level = np.mean(np.abs(audio_data))

			# You can also calculate RMS for a more standard loudness measure:
			# rms = np.sqrt(np.mean(audio_data**2))

			#print("Current Level (Avg Amplitude): ", int(level/1000))

			# Read next chunk
			data = wf.readframes(CHUNK)
			
			sound_vol = int(level/1000)
			#print("sound_vol: ",sound_vol)
			
			randnum = random.randrange(0,20)
			if randnum == 10:
				blink = 1
			else:
				blink = 0

			if sound_vol == 0:
				if blink:
					image = mouth3b
				else:
					image = mouth3
			elif sound_vol == 1:
				image = mouth4
			elif sound_vol == 2:
				image = mouth5
			elif sound_vol == 3:
				image = mouth6
			elif sound_vol == 4:
				image = mouth7
			elif sound_vol >= 5:
				image = mouth8
			screen.blit(image, (head_x, head_y))
			drawText(screen,philosophy_text, WHITE,text_box_rect,font)
			pygame.display.update()

		# Stop and close the stream and PyAudio instance
		stream.stop_stream()
		stream.close()
		
		image = mouth3
		screen.blit(image, (head_x, head_y))
		drawText(screen,philosophy_text, WHITE,text_box_rect,font)
		pygame.display.update()
		# wait a little before clearing screen
		pygame.time.wait(3000)
		drawText(screen,philosophy_text, BLACK,text_box_rect,font)
		pygame.display.update()
		p.terminate()
		wf.close()
		print("Finished playback.")
	except:
		print("error playing wav file")

def close_curtain():
	print("close curtains!")
	# pause 
	if not midnightMode and (PIR_total_time <= 5 or PIR_total_time > 600):
		pygame.mixer.music.load('sounds/monks_chanting.mp3')
		pygame.mixer.music.play(0)
		pygame.mixer.music.play() # play once
		print("play music")
	sleeptime = 200
	
	image = smoke19
	screen.blit(image, (head_x, head_y))
	pygame.display.update()
	pygame.time.delay(sleeptime)
	image = smoke18
	screen.blit(image, (head_x, head_y))
	pygame.display.update()
	pygame.time.delay(sleeptime)
	image = smoke17
	screen.blit(image, (head_x, head_y))
	pygame.display.update()
	pygame.time.delay(sleeptime)
	image = smoke16
	screen.blit(image, (head_x, head_y))
	pygame.display.update()
	pygame.time.delay(sleeptime)
	image = smoke15
	screen.blit(image, (head_x, head_y))
	pygame.display.update()
	pygame.time.delay(sleeptime)
	image = smoke14
	screen.blit(image, (head_x, head_y))
	pygame.display.update()
	pygame.time.delay(sleeptime)
	image = smoke13
	screen.blit(image, (head_x, head_y))
	pygame.display.update()
	pygame.time.delay(sleeptime)
	image = smoke12
	screen.blit(image, (head_x, head_y))
	pygame.display.update()
	pygame.time.delay(sleeptime)
	image = smoke11
	screen.blit(image, (head_x, head_y))
	pygame.display.update()
	pygame.time.delay(sleeptime)
	image = smoke10
	screen.blit(image, (head_x, head_y))
	pygame.display.update()
	pygame.time.delay(sleeptime)
	image = smoke9
	screen.blit(image, (head_x, head_y))
	pygame.display.update()
	pygame.time.delay(sleeptime)
	image = smoke8
	screen.blit(image, (head_x, head_y))
	pygame.display.update()
	pygame.time.delay(sleeptime)
	image = smoke7
	screen.blit(image, (head_x, head_y))
	pygame.display.update()
	pygame.time.delay(sleeptime)
	image = smoke6
	screen.blit(image, (head_x, head_y))
	pygame.display.update()
	pygame.time.delay(sleeptime)
	image = smoke5
	screen.blit(image, (head_x, head_y))
	pygame.display.update()
	pygame.time.delay(sleeptime)
	image = smoke4
	screen.blit(image, (head_x, head_y))
	pygame.display.update()
	pygame.time.delay(sleeptime)
	image = smoke3
	screen.blit(image, (head_x, head_y))
	pygame.display.update()
	pygame.time.delay(sleeptime)
	image = smoke2
	screen.blit(image, (head_x, head_y))
	pygame.display.update()
	pygame.time.delay(sleeptime)
	image = smoke1
	screen.blit(image, (head_x, head_y))
	pygame.display.update()
	pygame.time.delay(sleeptime)

	image = fade4
	screen.blit(image, (head_x, head_y))
	pygame.display.update()
	pygame.time.delay(sleeptime)
	image = fade3
	screen.blit(image, (head_x, head_y))
	pygame.display.update()
	pygame.time.delay(sleeptime)
	image = fade2
	screen.blit(image, (head_x, head_y))
	pygame.display.update()
	pygame.time.delay(sleeptime)
	image = fade1
	screen.blit(image, (head_x, head_y))
	pygame.display.update()
	pygame.time.delay(sleeptime)
	image = black_out
	screen.blit(image, (head_x, head_y))
	pygame.display.update()
	pygame.time.delay(sleeptime)
	
	if not midnightMode and (PIR_total_time <= 5 or PIR_total_time > 600):
		pygame.mixer.music.stop()
	closed = True
	return closed

def open_curtain():
	print("open curtains!")
	sleeptime = 200
	if not midnightMode and (PIR_total_time <= 1 or PIR_total_time > 600):	
		pygame.mixer.music.load('sounds/monks_chanting.mp3')
		pygame.mixer.music.play(0)
		pygame.mixer.music.play() # play once
	print("play music")
	
	image = black_out
	screen.blit(image, (head_x, head_y))
	pygame.display.update()
	pygame.time.delay(sleeptime)
	image = fade1
	screen.blit(image, (head_x, head_y))
	pygame.display.update()
	pygame.time.delay(sleeptime)
	image = fade2
	screen.blit(image, (head_x, head_y))
	pygame.display.update()
	pygame.time.delay(sleeptime)
	image = fade3
	screen.blit(image, (head_x, head_y))
	pygame.display.update()
	pygame.time.delay(sleeptime)
	image = fade4
	screen.blit(image, (head_x, head_y))
	pygame.display.update()
	pygame.time.delay(sleeptime)
	
	image = smoke1
	screen.blit(image, (head_x, head_y))
	pygame.display.update()
	pygame.time.delay(sleeptime)
	image = smoke2
	screen.blit(image, (head_x, head_y))
	pygame.display.update()
	pygame.time.delay(sleeptime)
	image = smoke3
	screen.blit(image, (head_x, head_y))
	pygame.display.update()
	pygame.time.delay(sleeptime)
	image = smoke4
	screen.blit(image, (head_x, head_y))
	pygame.display.update()
	pygame.time.delay(sleeptime)
	image = smoke5
	screen.blit(image, (head_x, head_y))
	pygame.display.update()
	pygame.time.delay(sleeptime)
	image = smoke6
	screen.blit(image, (head_x, head_y))
	pygame.display.update()
	pygame.time.delay(sleeptime)
	image = smoke7
	screen.blit(image, (head_x, head_y))
	pygame.display.update()
	pygame.time.delay(sleeptime)
	image = smoke8
	screen.blit(image, (head_x, head_y))
	pygame.display.update()
	pygame.time.delay(sleeptime)
	image = smoke9
	screen.blit(image, (head_x, head_y))
	pygame.display.update()
	pygame.time.delay(sleeptime)
	image = smoke10
	screen.blit(image, (head_x, head_y))
	pygame.display.update()
	pygame.time.delay(sleeptime)
	image = smoke11
	screen.blit(image, (head_x, head_y))
	pygame.display.update()
	pygame.time.delay(sleeptime)
	image = smoke12
	screen.blit(image, (head_x, head_y))
	pygame.display.update()
	pygame.time.delay(sleeptime)
	image = smoke13
	screen.blit(image, (head_x, head_y))
	pygame.display.update()
	pygame.time.delay(sleeptime)
	image = smoke14
	screen.blit(image, (head_x, head_y))
	pygame.display.update()
	pygame.time.delay(sleeptime)
	image = smoke15
	screen.blit(image, (head_x, head_y))
	pygame.display.update()
	pygame.time.delay(sleeptime)
	image = smoke16
	screen.blit(image, (head_x, head_y))
	pygame.display.update()
	pygame.time.delay(sleeptime)
	image = smoke17
	screen.blit(image, (head_x, head_y))
	pygame.display.update()
	pygame.time.delay(sleeptime)
	image = smoke18
	screen.blit(image, (head_x, head_y))
	pygame.display.update()
	pygame.time.delay(sleeptime)
	image = smoke19
	screen.blit(image, (head_x, head_y))
	pygame.display.update()
	pygame.time.delay(sleeptime)
	
	if not midnightMode and (PIR_total_time <= 1 or PIR_total_time > 600):
		pygame.mixer.music.stop()
	closed = False
	return closed

# make qoutes text,author array from file, lives in same folder as qoute wav files
filename = file_path_sounds + "philosophy_quotes/philosophy.txt"
openFile(filename)

print("Everything loaded, start main program")	
#start a timer and set initial state
startTime = int(time.time())
motion = False
DetectedMotion = False

# set the initial image as closed curtain
image = black_out
curtain_closed = True
curtain_open_time = int(time.time())
curtain_time = 0

# set the position of the head on the screen
head_x = -50
head_y = -50

#draw screen
screen.blit(image, (head_x, head_y))
pygame.display.update()
	
date = datetime.now()
hour = date.strftime("%-I")
now_hour = int(hour)
hour_24 = date.strftime("%H")
now_hour_24 = int(hour_24)
minute = date.strftime("%-M")
minute_full = date.strftime("%M")
old_hour = int(hour)
old_minute = int(minute)

intOldHour = 25 #make diff from any first reading
intOldMin = 61 #make diff from any first reading
intOldSec = 61 #make diff from any first reading

pygame.mixer.init()

morningMode=False
afternoonMode=False
nightMode=False
midnightMode=False
time_text = hour + ":" + minute_full
time_width, time_height = font.size(time_text)
playTime() # on startup

# for testing prposes, set this to true (normally set using 'on_motion_detected' with PIR motion sensor)

PIRmotion = True

try:
	while(True):
		PIR.when_motion = on_motion_detected
		PIR.when_no_motion = on_no_motion_detected
		button.when_pressed = on_button_pressed
		date = datetime.now()
		hour = date.strftime("%-I")
		now_hour = int(hour)
		hour_24 = date.strftime("%H")
		now_hour_24 = int(hour_24)
		minute = date.strftime("%-M")
		minute_full = date.strftime("%M")
		now_minute = int(minute)
		
		if(now_hour_24 >= 6 and now_hour_24 <= 11):
			morningMode = True
		else:
			morningMode = False

		if(now_hour_24 >= 12 and now_hour_24 <= 18):
			afternoonMode = True
		else:
			afternoonMode = False
			
		if(now_hour_24 >= 19 and now_hour_24 <= 21):
			nightMode = True
		else:
			nightMode = False
			
		if(now_hour_24 >= 22 or now_hour_24 < 6):
			midnightMode = True
		else:
			midnightMode = False
		
		if now_hour != old_hour:
			print("******************new hour********************")
			if not midnightMode:
				curtain_closed = open_curtain()
				pygame.time.delay(2000)
				playTime()
				pygame.time.delay(1000)
				curtain_closed = close_curtain()
			old_hour = now_hour

		nowTime = int(time.time())
		elapsedTime = nowTime - startTime
		DetectedMotion = PIRmotion

		
		if not motion:
			if DetectedMotion:
				PIR_start_time = int(time.time())
				motion = True
				print("DetectedMotion: ", DetectedMotion)
		
		if motion:
			PIR_total_time = nowTime-PIR_start_time
			curtain_time = nowTime-curtain_open_time
			#print("PIR_total_time: ",PIR_total_time)
			if (PIR_total_time <= 1):
				# say time
				if(curtain_closed):
					curtain_closed = open_curtain()
					curtain_open_time = int(time.time())
					#say time
					#speak random slappy phrase
					if not midnightMode:
						print("PIR_total_time <= 1, curtain_closed, Not midnightMode")
						randnum = random.randint(0,len(phil_wav_arr)-1)
						file_path_randSensei = phil_wav_arr[randnum]		
						speak_wav(file_path_randSensei)
						speak_wav(silence_1sec)
						#current time
					if now_hour != old_hour:
						print("******************new hour********************")
						old_hour = now_hour
						if not midnightMode:
							playTime()
							speak_wav(silence_1sec)
				else:
					print("PIR_total_time <= 1, curtain_closed is False, midnightMode = ",midnightMode)
					curtain_open_time = int(time.time())
					if not midnightMode:
						if now_hour != old_hour:
							old_hour = now_hour
							print("******************new hour********************")
							if not midnightMode:
								print("Not midnightMode")
								playTime()
								speak_wav(silence_1sec)
								speak_wav(file_path_weather)
						else:
							randnum = random.randint(0,len(phil_wav_arr)-1)
							file_path_randSensei = phil_wav_arr[randnum]		
							speak_wav(file_path_randSensei)
							speak_wav(silence_1sec)
					
			if(PIR_total_time > 1 and PIR_total_time < 600):
				if DetectedMotion or curtain_time < 30:
					#print("DetectedMotion or curtain_time < 30")
					if(curtain_closed):
						curtain_closed = open_curtain()
						curtain_open_time = int(time.time())

					mouth_num = random.randint(0,len(mouth_arr)-1)
					randnum = random.randrange(0,6)
					if randnum == 5:
						blink = 1
					else:
						blink = 0
					
					if blink:
						image = mouth1
						sleep_int = random.randint(10,40)
						pygame.time.delay(sleep_int)					
					else:				
						mouth_name = mouth_arr[mouth_num]
						image = mouth_name
						sleep_int = random.randint(500,1000)
						pygame.time.delay(sleep_int)
					
					# show time
					# calculate width of time text to center
					# pygame.Rect(left, top, width, height)
					time_width, time_height = font2.size(time_text)
					time_box_rect = pygame.Rect((WIDTH/2)-(time_width/2), HEIGHT-time_height-50, time_width, time_height)
					drawText(screen,time_text, BLACK,time_box_rect,font2) #get rid of prev text
					time_text = hour + ":" + minute_full
					time_width, time_height = font2.size(time_text)
					time_box_rect = pygame.Rect((WIDTH/2)-(time_width/2), HEIGHT-time_height-50, time_width, time_height)
					screen.blit(image, (head_x, head_y))
					drawText(screen,time_text, WHITE,time_box_rect,font2)
					pygame.display.update()
				else:
					#print("No DetectedMotion or curtain_time >= 30")
					if not curtain_closed:
						if midnightMode:
							print("midnightMode, black_out")
							image = black_out
							screen.blit(image, (head_x, head_y))
							pygame.display.update()
						else:
							print("Not midnightMode")
							curtain_closed = close_curtain()
			
			elif (PIR_total_time >= 600):
				# no motion for 600
				motion=False
				PIR_start_time = int(time.time())
				
				if not curtain_closed:
						if midnightMode:
							#print("PIR_total_time >= 60, midnightMode, black_out")
							image = black_out
							screen.blit(image, (head_x, head_y))
							pygame.display.update()
						else:
							print("PIR_total_time >= 60, Not midnightMode")
							curtain_closed = close_curtain()
							
		else:
			if not curtain_closed:
				if midnightMode:
					#print("PIR_total_time >= 60, midnightMode, black_out")
					image = black_out
					screen.blit(image, (head_x, head_y))
					pygame.display.update()
				else:
					print("PIR_total_time >= 60, Not midnightMode")
					curtain_closed = close_curtain()
			else:
				image = black_out
				screen.blit(image, (head_x, head_y))
				pygame.display.update()
		
		if old_minute != now_minute:
			old_minute = now_minute
		
		pygame.time.wait(10) #processor rest time :)

except KeyboardInterrupt:  # Ctrl+C pressed
	print("User involked 'ctr c' interupt stopped program")
	PIR.close()   # Clean up GPIO pins
	button.close()

	LED.close()
