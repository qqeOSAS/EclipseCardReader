import sys
from pathlib import Path


WIDTH = 128
HEIGHT = 64




def get_user_filepath():
    userPath = str(input("Enter the path to the bitmap file: "))
    if not Path(userPath).exists():
        raise FileNotFoundError(f"File not found: {userPath}")
    return Path(userPath)

def load_bitmap(path: Path, width: int, height: int) -> bytes:
    if not path.exists():
        raise FileNotFoundError(f"File not found: {path}")
    data = path.read_bytes()
    bytes_per_row = (width + 7) // 8
    expected_size = bytes_per_row * height

    if len(data) != expected_size:
        raise ValueError(
            f"Expected {expected_size} bytes for {width}x{height}, "
            f"but got {len(data)} bytes in the file."
        )
    return data


def pixel_mode(data: bytes, x: int, y: int, width: int) -> bool:
    pixels_per_byte = 8
    bytes_per_row = (width + pixels_per_byte - 1) // pixels_per_byte

    row_start_index = y * bytes_per_row
    byte_number_in_row = x // pixels_per_byte
    byte_index = row_start_index + byte_number_in_row

    bit_number_in_byte = x % pixels_per_byte
    bit_mask = 1 << (pixels_per_byte - 1 - bit_number_in_byte)
    byte_value = data[byte_index]
    selected_bit = byte_value & bit_mask

    if selected_bit == 0:
        return False
    else:
        return True


def draw_terminal(data: bytes, width: int, height: int) -> None:
    symbols = {
        (False, False): " ",
        (True, False): "▀",
        (False, True): "▄",
        (True, True): "█",
    }

    for y in range(0, height, 2):
        line = []
        for x in range(width):
            top = pixel_mode(data, x, y, width)
            bottom = y + 1 < height and pixel_mode(data, x, y + 1, width)
            line.append(symbols[(top, bottom)])
        print("".join(line))


user_filepath = get_user_filepath()
data = load_bitmap(user_filepath, WIDTH, HEIGHT)
print(f"Loaded {len(data)} bytes: {WIDTH}x{HEIGHT}, 1 bit per pixel")
sys.stdout.reconfigure(encoding="utf-8")
draw_terminal(data, WIDTH, HEIGHT)