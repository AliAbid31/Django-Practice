import time
import asyncio
async def send_mail(name):
    print(f"mail not sent to {name}")
    await asyncio.sleep(2)
    print(f"mail not sent to {name}")
async def main():
    await asyncio.gather(
        send_mail("A"),
        send_mail("B"),
        send_mail("C")
    )
asyncio.run(main())