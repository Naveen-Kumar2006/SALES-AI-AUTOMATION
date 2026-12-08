import inspect
import traceback

from pywhatkit.whats import sendwhatmsg_instantly

print("Function location:")
print(inspect.getfile(sendwhatmsg_instantly))

print("\nFunction signature:")
print(inspect.signature(sendwhatmsg_instantly))

try:
    sendwhatmsg_instantly(
        "+916380501629",  
        "Testing Sales AI WhatsApp Integration",
        wait_time=20,
        tab_close=True,
        close_time=5
    )

    print("WhatsApp test completed!")

except Exception as e:
    print("\nWhatsApp test failed:")
    print(type(e).__name__, str(e))
    traceback.print_exc()