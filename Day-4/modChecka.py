def read_barcodes(filename):
    with (open(filename)) as file:
        return "".join(file.read().splitlines())
    

def modChecka(barcode):
    for i in range(1,len(barcode) + 1):
        modArray = ["?"] * i
        for j,c in enumerate(barcode):
            mod = j % i
            if c == '?':
                continue
            if modArray[mod] == '?':
                modArray[mod] = c
                continue
            if c == modArray[mod]:
                continue
            break
        else:
            return i
        
barcode = read_barcodes("barcodes.txt")
        
print(modChecka(barcode))
    

