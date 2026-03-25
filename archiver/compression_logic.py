import time
import lzma
import gzip
import bz2


def compress_gzip(data, level):
    return gzip.compress(data, compresslevel=level)


def compress_bz2(data):
    return bz2.compress(data)


def compress_lzma(data, preset):
    return lzma.compress(data, preset=preset)


def benchmark_algorithms(data):
    results = []

    def run(name, func, *args):
        start = time.time()
        compressed = func(data, *args)
        end = time.time()

        duration = end - start
        size = len(compressed)
        ratio = (1 - size / len(data)) * 100

        results.append({
            "name": name,
            "time": duration,
            "size": size,
            "ratio": ratio,
            "data": compressed
        })

        print(f"{name:15} | Time: {duration:.4f}s | Size: {size / (1024*1024):.2f} MB | Reduction: {ratio:.2f}%")

    print("\nRunning compression benchmark...\n")

    run("GZIP (Fast)", compress_gzip, 1)
    run("GZIP (Best)", compress_gzip, 9)
    run("BZ2", compress_bz2)
    run("LZMA (XZ)", compress_lzma, 9)

    return results


def select_best(results, priority="size"):
    if priority == "size":
        best = min(results, key=lambda x: x["size"])
    elif priority == "time":
        best = min(results, key=lambda x: x["time"])
    else:
        raise ValueError("Invalid priority. Use 'size' or 'time'.")

    print(f"\nSelected best algorithm: {best['name']}")
    return best