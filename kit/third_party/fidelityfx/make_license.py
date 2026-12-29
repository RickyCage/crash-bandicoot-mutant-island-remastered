from pathlib import Path
root=Path(r"D:\Projetos\Crash Bandicoot portkit\native-port\kit\third_party\fidelityfx")
text="""AMD FidelityFX Super Resolution 1 (FSR 1) and Contrast Adaptive Sharpening (CAS)
Official sources: https://github.com/GPUOpen-Effects/FidelityFX-FSR
                  https://github.com/GPUOpen-Effects/FidelityFX-CAS
Source files: ffx_a.h, ffx_fsr1.h, ffx_cas.h
Original copyright notices are retained in those files and in the
embedded HLSL in kit/host/fidelityfx_shader_sources.h.

MIT LICENSE - copyright (c) Advanced Micro Devices, Inc.
Copyright (c) 2017-2021 Advanced Micro Devices, Inc.

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in
all copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS
OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF
MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT.
IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM,
DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR
OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE OR
THE USE OR OTHER DEALINGS IN THE SOFTWARE.
"""
(root/"LICENSE-FidelityFX-MIT.txt").write_text(text,encoding="utf-8")
print("MIT notice ready")
