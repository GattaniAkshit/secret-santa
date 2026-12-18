# imports
import base64
import random
import sys
from pathlib import Path

import qrcode

# where the reveal page is hosted
BASE_URL = "https://gattaniakshit.github.io/secret-santa/"

# list of names
names = ["Tejas", "Saurabh", "Urvi", "Akshit"]
# names = ["Ram", "Shyam"]

# chits go in their own folder
out_dir = Path(__file__).parent / "secret_santa_chits"

# never redraw by accident: once chits are sent, a rerun would change every pair and will cause a boo boo
if out_dir.exists() and any(out_dir.iterdir()):
  sys.exit(f"Chits already exist in {out_dir.name}/. Delete that folder to draw again.")
out_dir.mkdir(exist_ok=True)

# zip the names multiple times until constraints of the draw are met: nobody gets their own name
receivers = names.copy()
while any(giver == receiver for giver, receiver in zip(names, receivers)):
  random.shuffle(receivers)

# one chit per person
for giver, receiver in zip(names, receivers):
  code = base64.urlsafe_b64encode(receiver.encode()).decode() # hides the name in the link
  qr_obj = qrcode.QRCode(box_size=12, border=4) # large enough
  qr_obj.add_data(BASE_URL + "#" + code)
  qr_obj.make(fit=True)

  img = qr_obj.make_image(fill_color='black', back_color="white")
  img.save(str(out_dir / f"send_to_{giver}.png"))
  print(f"send_to_{giver}.png  ->  send to {giver}")

print(f"Happy holidays! \U0001F385 \U0001F381 \U0001F384")
