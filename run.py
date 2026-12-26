import io, os, shutil, subprocess, sys, tarfile, tempfile
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
k = os.environ.get("KEY", "").strip()
if not k: sys.exit("KEY is not set")
box = AESGCM(bytes.fromhex(k)); here = os.getcwd(); d = tempfile.mkdtemp()
def unpack(p, to):
    b = open(p, "rb").read()
    with tarfile.open(fileobj=io.BytesIO(box.decrypt(b[:12], b[12:], None))) as t: t.extractall(to, filter="data")
unpack("core.bin", d); os.makedirs("raw", exist_ok=True); shutil.rmtree("out", ignore_errors=True)
sys.exit(subprocess.call([sys.executable, d + "/job.py", here]))
