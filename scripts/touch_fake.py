#!/usr/bin/env python3
"""
Simple fake file generator - creates files of specified size.
Usage: python touch_fake.py <filename> <size>
Size format: 10B, 5K, 2M, 1G (bytes, kilobytes, megabytes, gigabytes)
"""

import sys
import os

def parse_size(size_str):
    """Parse size string like '10M' into bytes."""
    units = {'B': 1, 'K': 1024, 'M': 1024**2, 'G': 1024**3}
    size_str = size_str.upper().strip()
    
    if size_str[-1] in units:
        number = float(size_str[:-1])
        unit = size_str[-1]
        return int(number * units[unit])
    else:
        return int(size_str)

def create_fake_file(filename, size_bytes):
    """Create a file filled with zeros of specified size."""
    with open(filename, 'wb') as f:
        # Write in chunks to handle large files efficiently
        chunk_size = 1024 * 1024  # 1MB chunks
        remaining = size_bytes
        
        while remaining > 0:
            write_size = min(chunk_size, remaining)
            f.write(b'\0' * write_size)
            remaining -= write_size

if __name__ == "__main__":
    if len(sys.argv) != 3:
        print("Usage: python touch_fake.py <filename> <size>")
        print("Example: python touch_fake.py test.bin 100M")
        sys.exit(1)
    
    filename = sys.argv[1]
    size_str = sys.argv[2]
    
    try:
        size_bytes = parse_size(size_str)
        create_fake_file(filename, size_bytes)
        print(f"Created {filename} ({size_bytes:,} bytes / {size_str})")
    except Exception as e:
        print(f"Error: {e}")
        sys.exit(1)
