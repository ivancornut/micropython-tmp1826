# This library is based on the DS18B20 library with adaptations for work with tmp1826 devices
from micropython import const

_CONVERT = const(0x44)
_RD_SCRATCH = const(0xBE)
_WR_SCRATCH = const(0x4E)

class TMP1826:
    def __init__(self, onewire):
        self.ow = onewire
        self.buf = bytearray(9) # the first 8 bytes of scratchpad + CRC
        
    def scan(self):
        return [rom for rom in self.ow.scan() if rom[0] == 0x26]

    def convert_temp(self):
        self.ow.reset(True)
        self.ow.writebyte(self.ow.SKIP_ROM)
        self.ow.writebyte(_CONVERT)
        
    def read_scratch(self, rom):
        self.ow.reset(True)
        self.ow.select_rom(rom)
        self.ow.writebyte(_RD_SCRATCH)
        self.ow.readinto(self.buf)
        if self.ow.crc8(self.buf):
            raise Exception("CRC error")
        return self.buf
    
    def write_scratch(self, rom, buf):
        self.ow.reset(True)
        self.ow.select_rom(rom)
        self.ow.writebyte(_WR_SCRATCH)
        self.ow.write(buf)
    
    def read_temp(self, rom, verbose=False):
        #t = buf[1] << 8 | buf[0] DS18B20
        buf = self.read_scratch(rom)
        raw = buf[1] << 8 | buf[0]
        
        if raw & 0x8000:   # sign bit set
            raw -= 0x10000
        
        temp = raw / 16    # bit 0 = 0.0625 = 1/16
        
        if verbose:
            print(temp)
        
        return temp