import time
from machine import Pin, PWM
time.sleep(0.1) # Wait for USB to become ready
sensor = Pin(3, Pin.IN)
led = Pin(21, Pin.OUT)
button = Pin(4, Pin.IN, Pin.PULL_UP)
buzzer = PWM(Pin(6))

def reset_alarm():
    global mv_detected

    buzzer.duty_u16(0)
    led.off()
    mv_detected = False

def alarm_on():
    led.on()
    buzzer.freq(1000)
    buzzer.duty_u16(32768)
    time.sleep(0.1)
    buzzer.duty_u16(0)
    led.off()
    time.sleep(0.1)
    
mv_detected = False

mv_detected = False

while True:
    if sensor.value() == 1:
        mv_detected = True

    if button.value() == 0:
        reset_alarm()

        while sensor.value() == 1:
            time.sleep(0.1)

    elif mv_detected:
        print("Alarm active!")
        alarm_on()

    else:
        print("No movement")

    time.sleep(0.05)

   


