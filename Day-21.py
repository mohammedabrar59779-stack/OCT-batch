class Meassenger:
    def send_message(self):
        print('text meesage is sent')
    def recieve_message(self):
        print('text message is recieve')
class internalMessenger(Meassenger):
    pass
class whatsappmMessenger:
    def send_message(self):
        print('text,photos,videos&files is sent')
    def recieve_message(self):
        print('text,photos,videos&files is recieved')
    def set_dp (self):
        print('dp is set')
    def set_status(self):
        print('status is set')
im=internalMessenger()
im.send_message()
im.recieve_message()