from pypresence import Presence
import time

CLIENT_ID = "1476498988411429007"

RPC = Presence(CLIENT_ID)
RPC.connect()

print("Статус ntchbl22 space успешно запущен!")

while True:
    RPC.update(
        details="untouchable // g3n1us",
        state="LbHcTn22 -> ntchbl22",
        large_image="logo",
        large_text="ntchbl22 space",
        start=time.time(),
        buttons=[
            {"label": "GitHub", "url": "https://github.com/Temik1337g3n1us"},
            {"label": "Space", "url": "https://github.com/Temik1337g3n1us/ntchbl22-space"}
        ]
    )
    time.sleep(15)
