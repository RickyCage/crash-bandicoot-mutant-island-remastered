from pathlib import Path
p=Path(r"D:\Projetos\Crash Bandicoot portkit\native-port\kit\third_party\fidelityfx")
fxa=(p/"ffx_a.h").read_text(encoding="utf-8-sig",errors="replace")
fsr=(p/"ffx_fsr1.h").read_text(encoding="utf-8-sig",errors="replace")
cas=(p/"ffx_cas.h").read_text(encoding="utf-8-sig",errors="replace")
base="""
#define A_GPU 1
#define A_HLSL 1
// AMD original 32-bit HLSL FSR/CAS; no half-only shader model 6 intrinsics.
"""
tex="""
Texture2D<float4> InputTexture : register(t0);
SamplerState InputSampler : register(s0);
cbuffer Fidelity : register(b2) {float4 fxDims; float4 fxRect;};
struct Fxp {float4 pos : SV_Position; float2 uv : TEXCOORD0;};
"""
fsrcallbacks="""
#define FSR_EASU_F 1
#define FSR_RCAS_F 1
AF4 FsrEasuRF(AF2 p) {return InputTexture.GatherRed(InputSampler,p,int2(0,0));}
AF4 FsrEasuGF(AF2 p) {return InputTexture.GatherGreen(InputSampler,p,int2(0,0));}
AF4 FsrEasuBF(AF2 p) {return InputTexture.GatherBlue(InputSampler,p,int2(0,0));}
AF4 FsrRcasLoadF(ASU2 p) {
    uint w,h; InputTexture.GetDimensions(w,h);
    return InputTexture.Load(int3(clamp(int2(p),int2(0,0),int2(w,h)-1),0));
}
void FsrRcasInputF(inout AF1 r,inout AF1 g,inout AF1 b) {}
"""
fsrmain="""
float4 psFsrEasu(Fxp i):SV_Target {
    AU4 c0,c1,c2,c3;
    FsrEasuCon(c0,c1,c2,c3,fxDims.x,fxDims.y,fxDims.x,fxDims.y,fxDims.z,fxDims.w);
    AF3 c; FsrEasuF(c,AU2(i.pos.xy),c0,c1,c2,c3);
    return float4(saturate(c),1);
}
float4 psFsrRcas(Fxp i):SV_Target {
    AU4 c0; FsrRcasCon(c0,0.18);
    AF3 c;FsrRcasF(c.r,c.g,c.b,AU2(i.pos.xy-fxRect.xy),c0);
    return float4(saturate(c),1);
}
"""
cascallbacks="""
AF3 CasLoad(ASU2 p) {
    uint w,h;InputTexture.GetDimensions(w,h);
    return InputTexture.Load(int3(clamp(int2(p),int2(0,0),int2(w,h)-1),0)).rgb;
}
void CasInput(inout AF1 r,inout AF1 g,inout AF1 b){}
"""
casmain="""
float4 psCas(Fxp i):SV_Target {
    AU4 c0,c1;
    CasSetup(c0,c1,0.42,fxDims.z,fxDims.w,fxDims.z,fxDims.w);
    AF1 r,g,b;
    CasFilter(r,g,b,AU2(i.pos.xy-fxRect.xy),c0,c1,true);
    return float4(saturate(float3(r,g,b)),1);
}
"""
def clean(x):
    # This adapter supplies its own callbacks; no external include files.
    import re
    return re.sub(r'^\s*#include[^\n]*$', '', x, flags=re.M)
fsrsrc=base+tex+clean(fxa)+fsrcallbacks+clean(fsr)+fsrmain
cassrc=base+tex+clean(fxa)+cascallbacks+clean(cas)+casmain
out=Path(r"D:\Projetos\Crash Bandicoot portkit\native-port\kit\host\fidelityfx_shader_sources.h")
out.write_text("// Embedded official AMD FidelityFX HLSL (MIT) - see kit/third_party/fidelityfx\n#pragma once\nstatic const char kFsrSource[] = R\"FXFSR("+fsrsrc+")FXFSR\";\nstatic const char kCasSource[] = R\"FXCAS("+cassrc+")FXCAS\";\n",encoding="utf-8")
print("HLSL source created",len(fsrsrc),len(cassrc),out)

