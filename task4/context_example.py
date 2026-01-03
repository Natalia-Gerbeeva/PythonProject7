import os

class FileWriter:
    def __init__(self, file_path):
        self.file_path = file_path

    def __enter__(self):
        os.makedirs(os.path.dirname(self.file_path), exist_ok=True)
        self.file = open(self.file_path, 'w', encoding='utf-8')
        return self.file

    def __exit__(self, exc_type, exc_val, exc_tb):
        self.file.close()
        return False


if __name__ == '__main__':
    file_path = 'task4/output.txt'
    with FileWriter(file_path) as f:
        f.write('Hello, this is task 4 example.\n')
        f.write('Using a context manager ensures the file is closed automatically.\n')

    with open(file_path, encoding='utf-8') as f:
        print(f.read())