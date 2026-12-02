class GameVideo :
    """ A Class to Represent a Project Related to GameVideo Center """

    def __init__(self,room, device_name, hourly_fee):
        if room <= 0 :
            raise ValueError("Room is less than 0")
        self.room = room
        self._device_name = device_name
        self.__hourly_fee = hourly_fee
        self.center_is_open = True
        if room <= 0 :
            raise ValueError("Room is less than 0")

    def __str__(self):
        return f"room is: {self.room} | Device name : {self._device_name} | Price : {self.__hourly_fee}IQD/Hour"

    @classmethod
    def ps4_room(cls,room):
        return cls(room,"ps4",5000)
    @classmethod
    def ps5_room(cls,room):
        return cls(room,"ps5",10000)
    @classmethod
    def pc_room(cls,room):
        return cls(room,"pc",15000)

    @staticmethod
    def calculate_hourly_fee(hours,price_per_hour):
        total = price_per_hour * hours
        if hours >= 5 :
            return total * 0.2
        return total

    @property
    def hourly_fee(self):
        return self.__hourly_fee

    @hourly_fee.setter
    def hourly_fee(self,new_hourly_fee):
        if new_hourly_fee >= 5000 :
            self.__hourly_fee = new_hourly_fee
        else:
            print("hourly fee is too low")

    def open_center(self):
        self.center_is_open = True
        print("Center Opened")


    def close_center(self):
        self.center_is_open = False
        print("Center Closed")

    def check_status(self):
        if self.center_is_open :
            print("Center is Open")
        else:
            print("Center is not open")

class DevicePC (GameVideo) :
    def __init__(self,room,device_name,hourly_fee,gpu,ram,processor):
        super().__init__(room, device_name, hourly_fee)
        self.gpu = gpu
        self.ram = ram
        self.processor = processor
        self.supp_4k = True

    def __str__(self):
            return (f"Room: {self.room} | Device: {self._device_name} | "
                    f"GPU: {self.gpu} | Processor: {self.processor} | "
                    f"RAM: {self.ram} GB | Price: {self.hourly_fee} IQD/Hour")

    def check_4k_support(self):
        if self.supp_4k :
            print("PC Support 4K")
        else:
            print("PC Not Support ")


class PlayStation(GameVideo) :
    def __init__(self,room,device_name,hourly_fee,game_library,count_players,supp_4k):
        super().__init__(room,device_name,hourly_fee)

        self.game_library = game_library
        self.count_players = count_players
        self.supp_4k = supp_4k
        self.max_players = 4

    def __str__(self):
        return f"Room {self.room} | Device: {self._device_name} | Game: {self.game_library} | Players: {self.count_players}/{self.max_players}"

    def join_room(self):
        if not self.center_is_open:
            print("The center is closed")
        elif  self.count_players >= self.max_players:
            print("Room is Full")
        else:
            self.count_players += 1
            print("Player Joined Successfully")

    def leave_room(self):
        if self.count_players <= 0:
            print("Room is already empty")
        else:
            self.count_players -= 1
            print("Player Left Successfully")
