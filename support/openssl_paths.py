Import("env")
import glob
import os
import subprocess

# Give the native emulator the real crypto layer for the FIDO2 core
# (examples/factory/fido2_crypto.cpp FACTORY_FIDO_HOST_CRYPTO -> OpenSSL).
# Only the emulator needs it; the watch uses mbedTLS. Detects Homebrew's
# keg-only openssl@3; if it is missing the flag is left off and the core's
# crypto stubs are used, so the build still succeeds.

def _brew_prefix(name):
    try:
        out = subprocess.check_output(["brew", "--prefix", name], stderr=subprocess.DEVNULL)
        return out.decode().strip()
    except Exception:
        return ""


if env["PIOENV"].startswith("emulator"):
    prefix = _brew_prefix("openssl@3") or _brew_prefix("openssl")
    include = os.path.join(prefix, "include") if prefix else ""
    lib = os.path.join(prefix, "lib") if prefix else ""
    if not (prefix and os.path.isdir(include) and os.path.isdir(lib)):
        for base in ("/opt/homebrew/opt", "/usr/local/opt"):
            for name in ("openssl@3", "openssl"):
                inc = os.path.join(base, name, "include")
                libdir = os.path.join(base, name, "lib")
                if os.path.isdir(inc) and os.path.isdir(libdir):
                    include, lib = inc, libdir
                    break
            if include:
                break
    if include and lib:
        print("FIDO2 host crypto: OpenSSL at", include)
        env.Append(
            CPPPATH=[include],
            LIBPATH=[lib],
            LIBS=["ssl", "crypto"],
            CPPDEFINES=["FACTORY_FIDO_HOST_CRYPTO"],
        )
    else:
        print("FIDO2 host crypto: OpenSSL not found, using core stubs")
