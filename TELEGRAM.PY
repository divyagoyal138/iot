"""
Board Pin      Physical PIN Number      GPIO Number 
GPIO            40                     GPIO 21
GND             6                      GROUND
"""
'''sudo apt-get
install python-pip sudo pip install telepot 


sudo apt-get install python-pip
sudo pip install telepot
'''

import telepot
bot = telepot.Bot('BOT_TOKEN')   # put your Telegram bot token here
print(bot.getMe())


Source Code:
import time
import telepot
import RPi.GPIO as GPIO
from telepot.loop import MessageLoop

LED_PIN = 40  # Pin 40 = GPIO21
GPIO.setmode(GPIO.BOARD)
GPIO.setwarnings(False)
GPIO.setup(LED_PIN, GPIO.OUT)
GPIO.output(LED_PIN, 0)
def action(msg):
    chat_id = msg['chat']['id']
    command = msg['text']
    print('Got command:', command)

    if 'On' in command or 'on' in command:
        GPIO.output(LED_PIN, 1)
        bot.sendMessage(chat_id, "LED turned ON")
    elif 'Off' in command or 'off' in command:
        GPIO.output(LED_PIN, 0)
        bot.sendMessage(chat_id, "LED turned OFF")
    else:
        bot.sendMessage(chat_id, "Send 'on' or 'off' to control the LED.")

# Insert your bot token here
bot = telepot.Bot('BOT_TOKEN')
MessageLoop(bot, action).run_as_thread()
print('Listening for commands...')
while True:
    time.sleep(10)


