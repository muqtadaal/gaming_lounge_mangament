from muat import GameVideo, DevicePC, PlayStation

# Create PS5 room
room1 = GameVideo.ps5_room(1)
print(room1)

# Create PC
pc1 = DevicePC(2, "PC", 15000, "RTX 4060", 16, "i7")
print(pc1)

# Create PlayStation
ps1 = PlayStation(3, "PS5", 10000, "FIFA", 2, True)
print(ps1)

# Join room
ps1.join_room()

# Leave room
ps1.leave_room()

# Check status
ps1.check_status()
