import qrcode

url = input("Enter the Url which you want to make as qr: ")

filename = input("Enter the filename which you want to save as: ")
if not (filename.endswith(".png")):
    filename = filename + ".png"
img = qrcode.make(url)
img.save(filename)


