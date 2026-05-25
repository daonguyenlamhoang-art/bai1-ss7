'''
Loi cua chuong trinh la do cac ham xu ly chuoi
khong thay doi truc tiep gia tri ban dau.

Cac ham:
- strip()
- title()
- upper()
- lower()

se tao ra chuoi moi.

Neu khong gan lai vao bien
thi du lieu van giu nguyen.

Can gan lai gia tri sau khi xu ly
de du lieu duoc chuan hoa dung.
'''

student_name = "  nguYEn vAn a  "
student_code = "  rk-001-python  "
email = "  Student01@GMAIL.COM  "

student_name = student_name.strip()
student_name = student_name.title()

student_code = student_code.strip()
student_code = student_code.upper()

email = email.strip()
email = email.lower()

print("Ho ten:", student_name)
print("Ma hoc vien:", student_code)
print("Email:", email)