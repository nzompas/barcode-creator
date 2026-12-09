from PIL import Image, ImageDraw

# Πίνακας Code128B (ASCII 32..126) + Start Code B (104) + Stop (106)
CODE128_PATTERNS = [
    "212222",
    "222122",
    "222221",
    "121223",
    "121322",
    "131222",
    "122213",
    "122312",
    "132212",
    "221213",
    "221312",
    "231212",
    "112232",
    "122132",
    "122231",
    "113222",
    "123122",
    "123221",
    "223211",
    "221132",
    "221231",
    "213212",
    "223112",
    "312131",
    "311222",
    "321122",
    "321221",
    "312212",
    "322112",
    "322211",
    "212123",
    "212321",
    "232121",
    "111323",
    "131123",
    "131321",
    "112313",
    "132113",
    "132311",
    "211313",
    "231113",
    "231311",
    "112133",
    "112331",
    "132131",
    "113123",
    "113321",
    "133121",
    "313121",
    "211331",
    "231131",
    "213113",
    "213311",
    "213131",
    "311123",
    "311321",
    "331121",
    "312113",
    "312311",
    "332111",
    "314111",
    "221411",
    "431111",
    "111224",
    "111422",
    "121124",
    "121421",
    "141122",
    "141221",
    "112214",
    "112412",
    "122114",
    "122411",
    "142112",
    "142211",
    "241211",
    "221114",
    "413111",
    "241112",
    "134111",
    "111242",
    "121142",
    "121241",
    "114212",
    "124112",
    "124211",
    "411212",
    "421112",
    "421211",
    "212141",
    "214121",
    "412121",
    "111143",
    "111341",
    "131141",
    "114113",
    "114311",
    "411113",
    "411311",
    "113141",
    "114131",
    "311141",
    "411131",
    "211412",
    "211214",
    "211232",
    "2331112",
]

START_B = 104
STOP = 106

def encode_code128b(text: str) -> str:
  if not text or any(ord(ch) < 32 or ord(ch) > 126 for ch in text):
    raise ValueError(
    )

  values = [START_B]
  for ch in text:
    values.append(ord(ch) - 32)

  checksum = START_B
  for idx, val in enumerate(values[1:], start=1):
    checksum += idx * val
  checksum %= 103

  values.append(checksum)
  values.append(STOP)

  return "".join(CODE128_PATTERNS[v] for v in values)

def generate_barcode_image(
    number_value: str, filename: str = "barcode_output.png"
) -> str:
  pattern = encode_code128b(number_value.strip())

  module_width = 3
  height = 140
  quiet_zone = 30 

  bars_width = sum(int(d) * module_width for d in pattern)
  total_width = bars_width + 2 * quiet_zone

  img = Image.new("RGB", (total_width, height), "white")
  draw = ImageDraw.Draw(img)

  x = quiet_zone
  is_bar = True
  for digit in pattern:
    w = int(digit) * module_width
    if is_bar:
      draw.rectangle([x, 15, x + w - 1, height - 25], fill="black")
    x += w
    is_bar = not is_bar

  img.save(filename)
  return filename

def main():
  number_input = input(
      "Δώστε τον αριθμό για το barcode (π.χ. 102938): "
  ).strip()
  out = generate_barcode_image(number_input, "barcode_output.png")
  print(f"Δημιουργήθηκε το barcode: {out}")

if __name__ == "__main__":
  main()