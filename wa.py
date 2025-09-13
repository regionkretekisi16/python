from instagram_private_api import Client

username = "yourname_"
password = "Octa789!"

# Memberikan username dan password langsung ke konstruktor Client
api = Client(username, password)

# Melakukan login
api.login()

user_id = api.username_id("")

# Mengirim pesan direct
api.send_direct_message(user_id, "haiii")
