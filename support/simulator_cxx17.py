# The simulator is built as C++17, like the watch. Only for C++ files: clang refuses this option for C.
Import("env")

env.Append(CXXFLAGS=["-std=gnu++17"])
