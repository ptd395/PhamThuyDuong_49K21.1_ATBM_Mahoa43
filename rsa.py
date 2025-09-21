
p = 17
q = 23
e = 5

n = p * q               
phi = (p - 1) * (q - 1)  

a, b = e, phi
x0, x1, y0, y1 = 1, 0, 0, 1
while b != 0:
    q_, a, b = a // b, b, a % b
    x0, x1 = x1, x0 - q_ * x1
    y0, y1 = y1, y0 - q_ * y1

d = x0 % phi   

print("n =", n)
print("phi(n) =", phi)
print("d =", d)


plaintext = "PhamThuyDuong"
cipher = [pow(ord(ch), e, n) for ch in plaintext]
print("Cipher:", cipher)


decrypted = "".join(chr(pow(c, d, n)) for c in cipher)
print("Giải mã:", decrypted)
