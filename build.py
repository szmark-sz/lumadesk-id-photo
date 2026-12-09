"""Build the offline Windows x64 distribution."""
import base64
import hashlib
import io
import os
from pathlib import Path
import shutil
import subprocess
import tarfile
import urllib.request
import zipfile

ROOT = Path(__file__).resolve().parent
MODEL = "https://huggingface.co/xiaofennuonuo/comfyui/resolve/bd57830/modnet_photographic_portrait_matting.onnx?download=true"
MODEL_SHA256 = "07c308cf0fc7e6e8b2065a12ed7fc07e1de8febb7dc7839d7b7f15dd66584df9"
RUNTIME = "https://registry.npmjs.org/onnxruntime-web/-/onnxruntime-web-1.17.3.tgz"
RUNTIME_SHA256 = "030e82b5f637a4246d83597a011822353b7f7db683958c27c12f9d33643879bd"


def download(url, expected):
    with urllib.request.urlopen(url, timeout=90) as response:
        data = response.read()
    if hashlib.sha256(data).hexdigest() != expected:
        raise ValueError(f"SHA-256 mismatch for {url}")
    return data


def main():
    dist = ROOT / "dist"
    bundle = dist / "LumaDesk"
    bundle.mkdir(parents=True, exist_ok=True)
    for name in ("LumaDesk.html", "LICENSE", "README.md", "使用说明.txt"):
        shutil.copyfile(ROOT / name, bundle / name)
    for name in ("MODNet-LICENSE.txt", "ONNX-Runtime-LICENSE.txt",
                 "ONNX-Runtime-ThirdPartyNotices.txt", "retouch.jpg", "flyaway.jpg"):
        shutil.copyfile(ROOT / name, bundle / name)

    runtime = download(RUNTIME, RUNTIME_SHA256)
    with tarfile.open(fileobj=io.BytesIO(runtime), mode="r:gz") as archive:
        wasm = archive.extractfile("package/dist/ort-wasm-simd.wasm").read()
        script = archive.extractfile("package/dist/ort.wasm.min.js").read()
    (bundle / "ort.wasm.min.js").write_bytes(script)
    model = download(MODEL, MODEL_SHA256)
    with (bundle / "offline-matting-data.js").open("wb") as file:
        file.write(b'globalThis.matteAssets={wasm:"')
        file.write(base64.b64encode(wasm))
        file.write(b'",model:"')
        file.write(base64.b64encode(model))
        file.write(b'"};\n')

    subprocess.run(
        ["go", "build", "-trimpath", "-ldflags=-H=windowsgui -s -w",
         "-o", str(bundle / "LumaDesk.exe"), str(ROOT / "main.go")],
        env=dict(os.environ, GOOS="windows", GOARCH="amd64", CGO_ENABLED="0"),
        check=True,
    )
    with zipfile.ZipFile(dist / "LumaDesk-Windows-x64.zip", "w", zipfile.ZIP_DEFLATED) as archive:
        for path in sorted(bundle.rglob("*")):
            if path.is_file():
                archive.write(path, path.relative_to(dist))


if __name__ == "__main__":
    main()
