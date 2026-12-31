#!/bin/bash
# Installs the open-source voice and drawing tools. Run once per fresh workspace.
set -e
pip install --break-system-packages -q kokoro-onnx soundfile skia-python numpy
mkdir -p /tmp/tts && cd /tmp/tts
for f in kokoro-v1.0.int8.onnx voices-v1.0.bin; do
  [ -s $f ] || curl -fsSL --retry 3 -o $f https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/$f
done
