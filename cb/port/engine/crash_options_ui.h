// Crash Mutant Island options, v0.14. Authentic wooden sprite background
// captured from the original game's own Java renderer, not an imitation.
// The J2ME simulation is frozen while this interface is visible.
#pragma once
#include <windows.h>
#include <algorithm>
#include <cstdint>
#include <cstring>
#include <string>
#include <vector>
#include <filesystem>
#include <fstream>
// Glyph data may be generated privately from the player's original JAR.
// Public source builds must not require bundled proprietary game-derived bitmaps.
#if __has_include("crash_original_font_metrics.h")
#include "crash_original_font_metrics.h"
#else
struct CrashGlyphMetric { int x,y,w,h,dy,advance; };
static const std::string kCrashOriginalAlphabet = "";
static constexpr CrashGlyphMetric kCrashOriginalGlyphs[] = {{0,0,0,0,0,0}};
#endif
#pragma comment(lib, "msimg32.lib")

struct CrashOptionsUi {
    enum View { Hidden, Paused, Sections, SettingPage, ConfirmMain } view=Hidden;
    int page=0,row=0,selection=0,section=0;
    bool cameFromPause=true,captureWaitRelease=false;
    bool lastPadUp=false,lastPadDown=false,lastPadLeft=false,lastPadRight=false;
    bool mainRequested=false;
    std::vector<std::uint32_t> composite;
    HBITMAP wood=nullptr,appleLeft=nullptr,appleRight=nullptr,originalFont=nullptr;
    std::string glyphAlphabet = kCrashOriginalAlphabet;
    std::vector<CrashGlyphMetric> glyphMetrics = std::vector<CrashGlyphMetric>(std::begin(kCrashOriginalGlyphs),std::end(kCrashOriginalGlyphs));

    ~CrashOptionsUi() {
        if(wood)DeleteObject(wood);
        if(appleLeft)DeleteObject(appleLeft);
        if(appleRight)DeleteObject(appleRight);
        if(originalFont)DeleteObject(originalFont);
    }
    void loadOriginalArtwork(const std::wstring& folder) {
        if(wood)DeleteObject(wood);
        if(appleLeft)DeleteObject(appleLeft);
        if(appleRight)DeleteObject(appleRight);
        if(originalFont)DeleteObject(originalFont);
        const auto load=[](const std::wstring& path)->HBITMAP {
            return static_cast<HBITMAP>(LoadImageW(nullptr,path.c_str(),IMAGE_BITMAP,0,0,
                                                   LR_LOADFROMFILE|LR_CREATEDIBSECTION));
        };
        wood=load(folder+L"\\crash_original_wood.bmp");
        appleLeft=load(folder+L"\\crash_apple_left.bmp");
        appleRight=load(folder+L"\\crash_apple_right.bmp");
        originalFont=load(folder+L"\\crash_original_font.bmp");
        std::ifstream meta(std::filesystem::path(folder)/L"crash_original_font_metrics.txt",std::ios::binary);
        std::string version,chars;
        if(std::getline(meta,version) && version=="jar-menu-assets-v1" && std::getline(meta,chars) && chars.size()==75) {
            std::vector<CrashGlyphMetric> parsed;
            for(std::size_t i=0;i<chars.size();++i) {
                CrashGlyphMetric g{};
                if(!(meta>>g.x>>g.y>>g.w>>g.h>>g.dy>>g.advance))break;
                parsed.push_back(g);
            }
            if(parsed.size()==chars.size()) {glyphAlphabet=std::move(chars);glyphMetrics=std::move(parsed);}
        }
    }
    bool visible()const{return view!=Hidden;}
    void openPause() {
        view=Paused;selection=0;cameFromPause=true;row=0;captureWaitRelease=false;
    }
    void openOptions(bool inGame) {
        cameFromPause=inGame;view=Sections;selection=0;row=0;captureWaitRelease=false;
    }
    void close() {
        view=Hidden;captureWaitRelease=false;
        j2me::hostSettingsClosed();
    }
    bool consumeMainRequest() {bool b=mainRequested;mainRequested=false;return b;}
    void back() {
        if(j2mehost::capturing()) {j2mehost::cancelCapture();captureWaitRelease=false;return;}
        if(view==SettingPage){view=Sections;selection=section;row=0;return;}
        if(view==Sections){if(cameFromPause){view=Paused;selection=1;}else close();return;}
        if(view==ConfirmMain){view=Paused;selection=2;return;}
        close();
    }
    int rows()const {
        if(view==Paused)return 3;
        if(view==Sections)return j2mehost::pageCount()+1;
        if(view==SettingPage)return j2me::hostSettingCount(page);
        if(view==ConfirmMain)return 2;
        return 0;
    }
    void move(int d) {
        int n=rows();if(!n)return;
        if(view==SettingPage)row=(row+n+d)%n;
        else selection=(selection+n+d)%n;
    }
    void change(int direction) {
        if(view!=SettingPage||j2mehost::capturing())return;
        j2me::hostSettingChange(page,row,direction);
        if(direction==0&&j2mehost::capturing())captureWaitRelease=true;
    }
    void activate() {
        if(view==Paused) {
            if(selection==0)close();
            else if(selection==1){view=Sections;selection=0;}
            else{view=ConfirmMain;selection=1;}
        } else if(view==ConfirmMain) {
            if(selection==0) {mainRequested=true;close();}
            else back();
        } else if(view==Sections) {
            if(selection==j2mehost::pageCount())back();
            else{section=selection;const int pg[]={1,0,2,3,4};page=pg[selection];row=0;view=SettingPage;}
        } else if(view==SettingPage)change(0);
    }
    // The original Nokia focus-loss screen is preserved; only its outdated
    // "press 5" wording is replaced by the Crash renderer's own pixel font.
    void renderFocusResume(gameapi::Frame& frame) {
        if(!originalFont||glyphAlphabet.empty()||glyphMetrics.size()!=glyphAlphabet.size()||!frame.pixels||frame.width<180||frame.height<180)return;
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
                const std::size_t at=glyphAlphabet.find(c);
                total+=at==std::string::npos?6:glyphMetrics[at].advance;
            }
            int xpos=(w-int(total*f))/2;
            for(char c:text){
                const std::size_t at=glyphAlphabet.find(c);
                if(at==std::string::npos){xpos+=int(6*f);continue;}
                const CrashGlyphMetric g=glyphMetrics[at];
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
    void render(gameapi::Frame& frame) {
        if(!visible()||!frame.pixels||frame.width<180||frame.height<180)return;
        const int w=frame.width,h=frame.height;
        composite.assign(frame.pixels,frame.pixels+std::size_t(w)*std::size_t(h));
        BITMAPINFO bmi={};
        bmi.bmiHeader.biSize=sizeof(BITMAPINFOHEADER);
        bmi.bmiHeader.biWidth=w;bmi.bmiHeader.biHeight=-h;
        bmi.bmiHeader.biPlanes=1;bmi.bmiHeader.biBitCount=32;bmi.bmiHeader.biCompression=BI_RGB;
        HDC dc=CreateCompatibleDC(nullptr);
        void* bits=nullptr;
        HBITMAP bmp=CreateDIBSection(dc,&bmi,DIB_RGB_COLORS,&bits,nullptr,0);
        if(!dc||!bmp||!bits){if(bmp)DeleteObject(bmp);if(dc)DeleteDC(dc);return;}
        HGDIOBJ oldBitmap=SelectObject(dc,bmp);
        auto scaled=[&](int x,int y)->POINT {return {x*w/740,y*h/416};};
        auto rect=[&](int x,int y,int ww,int hh,COLORREF c){
            POINT a=scaled(x,y),b=scaled(x+ww,y+hh);
            RECT rc={a.x,a.y,b.x,b.y};
            HBRUSH brush=CreateSolidBrush(c);
            FillRect(dc,&rc,brush);
            DeleteObject(brush);
        };
        // Render the original wood planks extracted from the game's own textures.
        if(wood) {
            HDC texture=CreateCompatibleDC(dc);HGDIOBJ old=SelectObject(texture,wood);
            SetStretchBltMode(dc,COLORONCOLOR);
            StretchBlt(dc,0,0,w,h,texture,0,0,740,416,SRCCOPY);
            SelectObject(texture,old);DeleteDC(texture);
        } else {
            rect(0,0,740,416,RGB(38,86,166));
            for(int y=8;y<408;y+=26)rect(16,y,708,24,RGB(139,75,12));
        }
        const COLORREF bright=RGB(255,255,255),blue=RGB(27,78,145);
        const COLORREF accent=RGB(245,215,78),shadow=RGB(76,28,6);
        // This font was rendered by Crash's own v.a(Graphics,String,...)
        // into a bitmap atlas by the J2ME runtime. It is not a Windows font.
        auto str=[&](int x,int y,int size,const std::string& text,bool center=false,
                     COLORREF color=RGB(255,255,255),int limit=0){
            if(originalFont && !glyphAlphabet.empty() && glyphMetrics.size()==glyphAlphabet.size()) {
                HDC glyphDc=CreateCompatibleDC(dc);
                HGDIOBJ oldGlyphBmp=SelectObject(glyphDc,originalFont);
                int textPixels=0;
                for(char c:text) {
                    const auto found=glyphAlphabet.find(c);
                    if(found!=std::string::npos)textPixels+=glyphMetrics[found].advance;
                    else textPixels+=6;
                }
                POINT pt=scaled(x,y);
                const double factor=std::min(double(w)/740.0,double(h)/416.0);
                int startX=pt.x-(center?int(textPixels*factor/2):0);
                int advance=0;
                for(char c:text) {
                    auto found=glyphAlphabet.find(c);
                    if(found==std::string::npos){advance+=6;continue;}
                    const CrashGlyphMetric g=glyphMetrics[found];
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
        auto sprite=[&](HBITMAP spriteBitmap,int x,int y){
            if(!spriteBitmap)return;
            HDC src=CreateCompatibleDC(dc);HGDIOBJ old=SelectObject(src,spriteBitmap);
            BITMAP bm={};GetObject(spriteBitmap,sizeof(bm),&bm);
            POINT d=scaled(x,y),dd=scaled(x+bm.bmWidth,y+bm.bmHeight);
            StretchBlt(dc,d.x,d.y,dd.x-d.x,dd.y-d.y,src,0,0,bm.bmWidth,bm.bmHeight,SRCCOPY);
            SelectObject(src,old);DeleteDC(src);
        };
        auto highlight=[&](int y){
            rect(30,y-3,680,25,RGB(83,28,4));
            POINT a=scaled(30,y+22),b=scaled(710,y+23);
            HGDIOBJ pen=CreatePen(PS_SOLID,1,RGB(194,147,4));
            HGDIOBJ old=SelectObject(dc,pen);
            MoveToEx(dc,a.x,a.y,nullptr);LineTo(dc,b.x,b.y);
            SelectObject(dc,old);DeleteObject(pen);
            sprite(appleLeft,28,y-8);
            sprite(appleRight,683,y-8);
        };
        auto menuItem=[&](int index,int y,const std::string& text) {
            if(index==selection)highlight(y);
            str(370,y-3,18,text,true,bright,620);
        };
        auto name=[&](int pg)->std::string {
            const char* labels[]={"Som","Display","Teclado","Gamepad","Controles"};
            if(pg==0)return "Som";
            if(pg==1)return "Display";
            if(pg==2)return "Teclado";
            if(pg==3)return "Gamepad";
            if(pg==4)return "Controles";
            return "Voltar";
        };
        auto translate=[&](const std::string& src)->std::string {
            if(src=="MUSIC VOLUME")return "VOLUME DA MUSICA";
            if(src=="MUTE")return "SILENCIAR";
            if(src=="FRAME RATE")return "TAXA DE QUADROS";
            if(src=="SMOOTH MOTION")return "MOVIMENTO SUAVE";
            if(src=="FULLSCREEN")return "TELA CHEIA";
            if(src=="FPS COUNTER")return "CONTADOR DE FPS";
            if(src=="WHOLE PIXELS")return "PIXELS INTEIROS";
            if(src=="SOFT SCALING")return "ESCALA SUAVE";
            if(src=="GRAPHICS FILTER")return "FILTRO GRAFICO";
            if(src=="PAUSE IN BACKGROUND")return "PAUSAR EM SEGUNDO PLANO";
            if(src=="JUMP / CONFIRM")return "PULAR / CONFIRMAR";
            if(src=="ATTACK")return "ATAQUE";
            if(src=="RESET KEYS")return "RESTAURAR TECLAS";
            if(src=="RESET BUTTONS")return "RESTAURAR BOTOES";
            if(src=="STICK DEADZONE")return "ZONA MORTA";
            if(src=="STICK SMOOTHING")return "SUAVIZAR ANALOGICO";
            if(src=="NEWEST DIRECTION")return "DIRECAO MAIS RECENTE";
            if(src=="TAP HOLD")return "TOQUE RAPIDO";
            if(src=="UP")return "CIMA";
            if(src=="DOWN")return "BAIXO";
            if(src=="LEFT")return "ESQUERDA";
            if(src=="RIGHT")return "DIREITA";
            if(src=="PAUSE")return "PAUSA";
            if(src=="BACK")return "VOLTAR";
            return src;
        };
        std::string title;
        if(view==Paused)title="Pausa";
        else if(view==Sections)title="Opcoes";
        else if(view==ConfirmMain)title="Principal";
        else title=page==1?"Som":page==0?"Display":name(page);
        str(370,34,23,title,true);
        if(view==Paused) {
            menuItem(0,188,"Continuar");
            menuItem(1,216,"Opcoes");
            menuItem(2,244,"Principal");
        } else if(view==Sections) {
            // In the same wooden spacing and hierarchy as the original Crash.
            for(int i=0;i<=j2mehost::pageCount();++i)
                menuItem(i,114+i*28,name(i));
        } else if(view==ConfirmMain) {
            str(370,122,18,"Voltar ao menu principal?",true);
            menuItem(0,198,"Sim");
            menuItem(1,235,"Nao");
        } else if(view==SettingPage) {
            const int count=j2me::hostSettingCount(page);
            const int first=std::clamp(row-4,0,std::max(0,count-9));
            for(int i=first;i<std::min(count,first+9);++i) {
                const int y=82+(i-first)*30;
                if(i==row)highlight(y);
                std::string label=translate(j2me::hostSettingName(page,i));
                std::string value=j2me::hostSettingValue(page,i);
                if(value=="ON")value="SIM";
                if(value=="OFF")value="NAO";
                if(value.size()>25)value.resize(25);
                str(53,y-1,16,label,false,bright,315);
                str(679,y-1,16,value,true,bright,150);
            }
            if(count>9)str(370,372,12,std::to_string(row+1)+"/"+std::to_string(count),true,accent);
            if(j2mehost::capturing()){
                rect(30,356,679,28,RGB(83,28,4));
                str(370,362,13,"APERTE A NOVA TECLA OU BOTAO",true,bright);
            }
        }
        // Restore the original handset's bottom OK / BACK symbols from wood.
        SelectObject(dc,oldBitmap);
        std::memcpy(composite.data(),bits,composite.size()*sizeof(std::uint32_t));
        DeleteObject(bmp);DeleteDC(dc);
        frame.pixels=composite.data();
    }
};
