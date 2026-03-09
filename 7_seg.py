"""
TM1637 Board Pin       Physical PIN Number     GPIO Number 
CLK                     38                     GPIO 20
DIO                     40                     GPIO 21
VCC                     1                      3.3 V
GND                     6                      GROUND
"""
#pip3 install raspberrypi-tm1637

from time import sleep
import tm1637  # Your modified library above

try:
    import thread
except ImportError:
    import _thread as thread

Display = tm1637.TM1637(CLK=21, DIO=20, brightness=1.0)  
try:
    print("Starting clock in the background (press CTRL + C to stop):")
    Display.StartClock(military_time=True)      
    sleep(1)
    Display.ShowDoublepoint(False)             
    sleep(5)
    Display.StopClock()                         
    
except KeyboardInterrupt:
    Display.cleanup()


