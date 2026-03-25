import os
import lzma
import gzip
import bz2
from compression_logic import benchmark_algorithms, select_best


def read_file(path):
    with open(path, 'rb') as f:
        return f.read()


def write_file(path, data):
    with open(path, 'wb') as f:
        f.write(data)


def compress_file(input_path, output_path, priority="size"):
    try:
        print(f"\nCompressing file: {input_path}")

        data = read_file(input_path)
        print(f"Original size: {len(data) / (1024*1024):.2f} MB")

        results = benchmark_algorithms(data)
        best = select_best(results, priority)

        compressed_data = best["data"]

        if "LZMA" in best["name"]:
            final_path = output_path + ".xz"
        elif "GZIP" in best["name"]:
            final_path = output_path + ".gz"
        elif "BZ2" in best["name"]:
            final_path = output_path + ".bz2"
        else:
            final_path = output_path

        write_file(final_path, compressed_data)

        print(f"Compressed file saved as: {final_path}")
        return final_path

    except Exception as e:
        print(f"Error: {e}")


def decompress_file(input_path, output_path):
    try:
        print(f"\nDecompressing file: {input_path}")

        if input_path.endswith(".xz"):
            with lzma.open(input_path, 'rb') as f:
                data = f.read()

        elif input_path.endswith(".gz"):
            with gzip.open(input_path, 'rb') as f:
                data = f.read()

        elif input_path.endswith(".bz2"):
            with bz2.open(input_path, 'rb') as f:
                data = f.read()

        else:
            raise ValueError("Unsupported file format")

        write_file(output_path, data)

        print(f"File restored as: {output_path}")

    except Exception as e:
        print(f"Error: {e}")


if __name__ == "__main__":
    test_file = "sample.text file name"

    if not os.path.exists(test_file):
        with open(test_file, 'w') as f:
            f.write("WSL FILE SYSTEM DATA\n" * 200000)

    compressed_path = compress_file(test_file, "compressed_output", priority="size")
    decompress_file(compressed_path, "restored_output.txt")