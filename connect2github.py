# simulation

connect = "https://github.com/moonarchive-id/connect2github"
status = "Connecting to GitHub..."
status2 = "Connected to GitHub"

def connect_to_github():
    print(status)
    # Simulate connection process
    import time
    # Simulating delay for connection
    time.sleep(2)  
    print(status2)

connect_to_github()