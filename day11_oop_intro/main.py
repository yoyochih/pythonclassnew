class Stock:
    def __init__(self, code, name):
        self.code = code
        self.name = name
    def show_info(self):
        print(f"{self.code} - {self.name}")

tsmc = Stock("2330", "TSMC")
foxconn = Stock("2317", "Foxconn")

tsmc.show_info()
foxconn.show_info()