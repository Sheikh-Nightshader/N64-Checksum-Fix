#!/usr/bin/env python3
# nintendo64 Checksum Fix
#Sheikh Nightshader
import sys
import struct

def fix_crc_please(path):
    with open(path, "rb") as f:
        rom = bytearray(f.read())

    seed = 0xF8CA4DDC
    t1 = t2 = t3 = t4 = t5 = t6 = seed

    for i in range(0x1000, 0x101000, 4):
        d = struct.unpack(">I", rom[i:i+4])[0]
        if (t6 + d) & 0xFFFFFFFF < t6:
            t4 = (t4 + 1) & 0xFFFFFFFF
        t6 = (t6 + d) & 0xFFFFFFFF
        t3 ^= d
        r = ((d << (d & 0x1F)) | (d >> (32 - (d & 0x1F)))) & 0xFFFFFFFF
        t5 = (t5 + r) & 0xFFFFFFFF
        if t2 > d:
            t2 ^= r
        else:
            t2 ^= t6 ^ d
        t1 = (t1 + (t5 ^ d)) & 0xFFFFFFFF

    crc1 = (t6 ^ t4 ^ t3) & 0xFFFFFFFF
    crc2 = (t5 ^ t2 ^ t1) & 0xFFFFFFFF

    rom[0x10:0x14] = struct.pack(">I", crc1)
    rom[0x14:0x18] = struct.pack(">I", crc2)

    with open(path.replace(".z64", "_fixed.z64").replace(".n64", "_fixed.n64"), "wb") as f:
        f.write(rom)

    print("CRC1:", hex(crc1))
    print("CRC2:", hex(crc2))
    print("Fixed ROM saved.")

if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: python3 n64csfixer.py rom.z64")
        sys.exit(1)
    fix_crc_please(sys.argv[1])
