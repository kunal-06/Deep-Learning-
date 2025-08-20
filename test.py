import ctypes
import os

# Replace this path if your CUDA is in a different folder
dll_path = r"C:\Program Files\NVIDIA GPU Computing Toolkit\CUDA\v11.8\bin"

# Add it to PATH at runtime
os.add_dll_directory(dll_path)

import tensorflow as tf
print("TF Version:", tf.__version__)
print("Built with CUDA:", tf.test.is_built_with_cuda())
print("Built with GPU support:", tf.test.is_built_with_gpu_support())
