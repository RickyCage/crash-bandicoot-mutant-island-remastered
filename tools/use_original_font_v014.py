from pathlib import Path
p=Path(r"D:\Projetos\Crash Bandicoot portkit\native-port\cb\port\engine\crash_options_ui.h")
s=p.read_text(encoding="utf-8")
assert "kCrashOriginalGlyphs" not in s
s=s.replace('#include <vector>', '#include <vector>\n#include "crash_original_font_metrics.h"\n#pragma comment(lib, "msimg32.lib")')
s=s.replace('HBITMAP wood=nullptr,appleLeft=nullptr,appleRight=nullptr;', 'HBITMAP wood=nullptr,appleLeft=nullptr,appleRight=nullptr,originalFont=nullptr;')
s=s.replace('if(appleRight)DeleteObject(appleRight);\n    }','if(appleRight)DeleteObject(appleRight);\n        if(originalFont)DeleteObject(originalFont);\n    }',1)
s=s.replace('''        if(appleRight)DeleteObject(appleRight);
        const auto load''','''        if(appleRight)DeleteObject(appleRight);
        if(originalFont)DeleteObject(originalFont);
        const auto load''')
s=s.replace('''        appleRight=load(folder+L"\\\\crash_apple_right.bmp");''',
'''        appleRight=load(folder+L"\\\\crash_apple_right.bmp");
        originalFont=load(folder+L"\\\\crash_original_font.bmp");''')
start=s.index('        auto str=[&](')
end=s.index('        auto sprite=[&](',start)
new=r'''        // This font was rendered by Crash's own v.a(Graphics,String,...)
        // into a bitmap atlas by the J2ME runtime. It is not a Windows font.
        auto str=[&](int x,int y,int size,const std::string& text,bool center=false,
                     COLORREF color=RGB(255,255,255),int limit=0){
            if(originalFont) {
                HDC glyphDc=CreateCompatibleDC(dc);
                HGDIOBJ oldGlyphBmp=SelectObject(glyphDc,originalFont);
                int textPixels=0;
                for(char c:text) {
                    const auto found=kCrashOriginalAlphabet.find(c);
                    if(found!=std::string::npos)textPixels+=kCrashOriginalGlyphs[found].advance;
                    else textPixels+=6;
                }
                POINT pt=scaled(x,y);
                const double factor=std::min(double(w)/740.0,double(h)/416.0);
                int startX=pt.x-(center?int(textPixels*factor/2):0);
                int advance=0;
                for(char c:text) {
                    auto found=kCrashOriginalAlphabet.find(c);
                    if(found==std::string::npos){advance+=6;continue;}
                    const CrashGlyphMetric g=kCrashOriginalGlyphs[found];
                    if(limit>0 && advance>=limit)break;
                    if(g.w>0&&g.h>0) {
                        const int gx=startX+int(advance*factor);
                        const int gy=pt.y+int(g.dy*factor);
                        const int gw=std::max(1,int(g.w*factor));
                        const int gh=std::max(1,int(g.h*factor));
                        TransparentBlt(dc,gx,gy,gw,gh,glyphDc,g.x,g.y,g.w,g.h,RGB(255,0,255));
                    }
                    advance+=g.advance;
                }
                SelectObject(glyphDc,oldGlyphBmp);DeleteDC(glyphDc);
                return;
            }
            // Safe fallback if assets are missing.
            int fs=std::max(9,int(size*std::min(double(w)/740.0,double(h)/416.0)));
            HFONT font=CreateFontW(-fs,0,0,0,FW_BOLD,FALSE,FALSE,FALSE,
                ANSI_CHARSET,OUT_DEFAULT_PRECIS,CLIP_DEFAULT_PRECIS,NONANTIALIASED_QUALITY,
                VARIABLE_PITCH|FF_SWISS,L"Arial");
            HGDIOBJ old=SelectObject(dc,font);
            SetBkMode(dc,TRANSPARENT);
            std::wstring out(text.begin(),text.end());
            POINT pt=scaled(x,y);
            SIZE sz={};GetTextExtentPoint32W(dc,out.c_str(),int(out.size()),&sz);
            if(center)pt.x-=sz.cx/2;
            SetTextColor(dc,RGB(27,78,145));
            TextOutW(dc,pt.x+1,pt.y+1,out.c_str(),int(out.size()));
            SetTextColor(dc,color);
            TextOutW(dc,pt.x,pt.y,out.c_str(),int(out.size()));
            SelectObject(dc,old);DeleteObject(font);
        };
'''
s=s[:start]+new+s[end:]
p.write_text(s,encoding="utf8")
print("Original J2ME bitmap glyph atlas integrated into native wooden options menu")
