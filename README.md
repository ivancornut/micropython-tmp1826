![Programmer for temp 1826](porgrammeur.png)
# TMP1826 micropython driver
Micropython driver for the TMP1826 temperature sensor (1-wire, 0.2°C accuracy)

The example script is the following:

```python
from machine import Pin
import time
import tmp1826
import onewire
import binascii

ow = onewire.OneWire(Pin(14)) # choose the adapted pin
ow.reset() # reset the onewire bus (necessary)

temps = tmp1826.TMP1826(ow) # create the tmp1826 object
sensors = temps.scan() # get all sensors
print("Sensor adresses are:")
print(sensors)

temps.convert_temp()
time.sleep(0.750) # wait for devices to measure in one shot mode

for sensor in sensors:
    print("Sensor "+str(binascii.hexlify(sensor))+" reads :")
    temps.read_temp(sensor, verbose = True)
```


