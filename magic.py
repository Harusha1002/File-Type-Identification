def identify_file(file_path):
    signatures = {
        b'\x25\x50\x44\x46': 'PDF',
        b'\x89\x50\x4E\x47\x0D\x0A\x1A\x0A': 'PNG',
        b'\xFF\xD8\xFF': 'JPEG',
        b'\x47\x49\x46\x38': 'GIF',
        b'\x50\x4B\x03\x04': 'ZIP',
        b'\x4D\x5A': 'EXE'
    }

    with open(file_path, 'rb') as f:
        header = f.read(16)

    for sig, file_type in signatures.items():
        if header.startswith(sig):
            return file_type

    return "Unknown file type"

file_name = input("Enter file path: ")
print("File Type:", identify_file(file_name))