# The factory app brings the idle tasks' memory itself: 2 KB of stack instead of the core's 1 KB
# (services/memory/esp/idle_task_stack.cpp). Other sketches have no such function and would not link with the flag.
# Asks for factory.ino and not for that file, so that a factory app without it fails to link instead of going back to 1 KB.
Import("env")
import os

if os.path.isfile(os.path.join(env.subst("$PROJECT_SRC_DIR"), "factory.ino")):
    env.Append(LINKFLAGS=["-Wl,--wrap=vApplicationGetIdleTaskMemory"])
