from pathlib import Path
root=Path(r"D:\Projetos\Crash Bandicoot portkit\native-port")
p=root/"cb/port/engine/crash_options_ui.h"
s=p.read_text(encoding="utf-8")
needle="    void render(gameapi::Frame& frame) {\n"
assert s.count(needle)==1
bak=p.with_name(p.name+".before-focus-v015")
if not bak.exists():bak.write_bytes(p.read_bytes())
new=r'''    // The original Nokia focus-loss screen is preserved; only its outdated
    // "press 5" wording is replaced by the Crash renderer's own pixel font.
    void renderFocusResume(gameapi::Frame& frame) {
        if(!originalFont||!frame.pixels||frame.width<180||frame.height<180)return;
        const int w=frame.width,h=frame.height;
        BITMAPINFO bmi={};
        bmi.bmiHeader.biSize=sizeof(BITMAPINFOHEADER);
        bmi.bmiHeader.biWidth=w;
        bmi.bmiHeader.biHeight=-h;
        bmi.bmiHeader.biPlanes=1;
        bmi.bmiHeader.biBitCount=32;
        bmi.bmiHeader.biCompression=BI_RGB;
        HDC dc=CreateCompatibleDC(nullptr);
        if(!dc)return;
        void* bits=nullptr;
        HBITMAP bmp=CreateDIBSection(dc,&bmi,DIB_RGB_COLORS,&bits,nullptr,0);
        if(!bmp||!bits){if(bmp)DeleteObject(bmp);DeleteDC(dc);return;}
        HGDIOBJ old=SelectObject(dc,bmp);
        // Original game's solid blue pause canvas; no new panel or texture.
        RECT all={0,0,w,h};
        HBRUSH blue=CreateSolidBrush(RGB(38,86,166));
        FillRect(dc,&all,blue);DeleteObject(blue);
        HDC glyphDc=CreateCompatibleDC(dc);
        HGDIOBJ oldGlyph=SelectObject(glyphDc,originalFont);
        const double f=std::min(double(w)/740.0,double(h)/416.0);
        auto line=[&](const std::string& text,int y) {
            int total=0;
            for(char c:text){
                const std::size_t at=kCrashOriginalAlphabet.find(c);
                total+=at==std::string::npos?6:kCrashOriginalGlyphs[at].advance;
            }
            int xpos=(w-int(total*f))/2;
            for(char c:text){
                const std::size_t at=kCrashOriginalAlphabet.find(c);
                if(at==std::string::npos){xpos+=int(6*f);continue;}
                const CrashGlyphMetric g=kCrashOriginalGlyphs[at];
                if(g.w>0&&g.h>0){
                    TransparentBlt(dc,xpos,int((y+g.dy)*f),
                                   std::max(1,int(g.w*f)),std::max(1,int(g.h*f)),
                                   glyphDc,g.x,g.y,g.w,g.h,RGB(255,0,255));
                }
                xpos+=std::max(1,int(g.advance*f));
            }
        };
        line("Jogo em pausa",192);
        line("Pressione A ou Enter para continuar",219);
        SelectObject(glyphDc,oldGlyph);DeleteDC(glyphDc);
        SelectObject(dc,old);
        composite.resize(std::size_t(w)*std::size_t(h));
        std::memcpy(composite.data(),bits,composite.size()*sizeof(std::uint32_t));
        DeleteObject(bmp);DeleteDC(dc);
        frame.pixels=composite.data();
    }
'''
s=s.replace(needle,new+needle)
p.write_text(s,encoding="utf-8")
p=root/"kit/host/host_win32.cpp"
s=p.read_text(encoding="utf-8")
needle="    if (g_crashMenu.visible()) g_crashMenu.render(f);\n"
assert s.count(needle)==1
bak=p.with_name(p.name+".before-focus-text-v015")
if not bak.exists():bak.write_bytes(p.read_bytes())
s=s.replace(needle,needle+"    else if (gameapi::originalFocusPaused()) g_crashMenu.renderFocusResume(f);\n")
p.write_text(s,encoding="utf-8")
print("Original Crash font focus prompt updated, source backups saved.")
