import qrcode
link = input("Enter a link: ")
img = qrcode.make(link)
type(img)
img.save(f"qrcode.png")
