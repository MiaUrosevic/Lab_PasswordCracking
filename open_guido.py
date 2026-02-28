from zipfile import ZipFile

with ZipFile('guido_secrets.zip') as zf:
    password_str = b'WRONG'
    password = password_str.encode('ascii')