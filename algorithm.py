import time
import lzma
import gzip
import bz2

data = b'This is sample data'* 999000
print("Original data size :", len(data))

start=time.time()
compressed_data_lzma = lzma.compress(data)
end= time.time()

print(end-start)
print(len(compressed_data_lzma))

start=time.time()
compressed_data_gzip = gzip.compress(data,compresslevel=1)
compressed_data_gzip2 = gzip.compress(data,compresslevel=9)
end= time.time()

print(end-start)
print(len(compressed_data_gzip))
print(len(compressed_data_gzip2))

start=time.time()
compressed_data_bz2 = bz2.compress(data)
end= time.time()

print(end-start)
print(len(compressed_data_bz2))