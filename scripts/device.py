class NetworkDevice:
    def __init__(self, hostname, ip, vendor):
        self.hostname = hostname
        self.ip = ip
        self.vendor = vendor
        self.interface = []
    
    def add_interface(self, name, status):
        self.interface.append({"name": name, "status": status})

    def summary(self):
        return f"{self.hostname} {self.vendor} at {self.ip} - {len(self.interface)} interface"