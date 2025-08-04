import random
import pygame

# 🔊 Initialize pygame sound
pygame.init()
pygame.mixer.init()

# 🌡️ Simulate random temperature
temperature = random.randint(0, 50)
print(f"📡 Current Temperature: {temperature}°C")

# 🎯 Check temperature and respond
if temperature > 45:
    print("📘 Frame Behavior: 🔥 Surface cooling failed – Overheating")
    print("🚨 Status: ❌ Temperature too high! Take action.")
    pygame.mixer.Sound("alert.wav").play()

elif temperature < 5:
    print("📘 Frame Behavior: ❄️ Surface heating active – Preventing freezing")
    print("🚨 Status: ❌ Temperature too low! Take action.")
    pygame.mixer.Sound("alert.wav").play()

else:
    print("📘 Frame Behavior: 🌞 Surface cooling active – Heat absorbed")
    print("🚨 Status: ✅ Temperature within safe range")
    pygame.mixer.Sound("alert.wav").play()

# ✋ Keep window open until user presses Enter
input("🔁 Press Enter to close...")
