
import sys
from .pipeline import Pipeline
from .config import CHUNK_SIZE

def encode_text(text):
    pipeline = Pipeline()
    result = pipeline.process(text.encode())
    print(result.hex())

def hash_text(text):
    pipeline = Pipeline(["hash"])
    result = pipeline.process(text.encode())
    print(result.hex())

def encode_file(input_path, output_path):
    pipeline = Pipeline()
    with open(input_path, "rb") as fin, open(output_path, "wb") as fout:
        while chunk := fin.read(CHUNK_SIZE):
            fout.write(pipeline.process(chunk))

def main():
    if len(sys.argv) < 3:
        print("Usage: encode-text | hash-text | encode-file")
        sys.exit(1)

    cmd = sys.argv[1]

    if cmd == "encode-text":
        encode_text(sys.argv[2])
    elif cmd == "hash-text":
        hash_text(sys.argv[2])
    elif cmd == "encode-file":
        encode_file(sys.argv[2], sys.argv[3])
    else:
        print("Unknown command")

if __name__ == "__main__":
    main()
