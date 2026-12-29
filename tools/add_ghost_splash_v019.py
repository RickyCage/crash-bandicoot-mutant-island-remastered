from pathlib import Path
root=Path(r"D:\Projetos\Crash Bandicoot portkit\native-port")
p=root/"kit/host/host_win32.cpp"
s=p.read_text(encoding="utf-8")
b=p.with_name(p.name+".before-ghost-splash-v019")
if not b.exists():b.write_bytes(p.read_bytes())
def repl(old,new):
 global s
 assert s.count(old)==1,("match count",s.count(old),old[:100])
 s=s.replace(old,new,1)
repl("#include <windows.h>\n","#include <windows.h>\n#include <gdiplus.h>\n#pragma comment(lib, \"gdiplus.lib\")\n")
repl("HWND g_window = nullptr;\n",'''HWND g_window = nullptr;
// First frame on startup: Ghost Frame.png, shown before the J2ME startup sequence.
bool g_ghostSplash = false;
Gdiplus::Image* g_ghostSplashImage = nullptr;
''')
repl("void present(HDC dc) {\n",'''void drawGhostSplash(HDC dc) {
    RECT rc={};GetClientRect(g_window,&rc);
    const int w=rc.right-rc.left,h=rc.bottom-rc.top;
    if(w<=0||h<=0)return;
    HBRUSH black=CreateSolidBrush(RGB(0,0,0));
    FillRect(dc,&rc,black);DeleteObject(black);
    if(!g_ghostSplashImage||g_ghostSplashImage->GetLastStatus()!=Gdiplus::Ok)return;
    const UINT iw=g_ghostSplashImage->GetWidth(),ih=g_ghostSplashImage->GetHeight();
    if(!iw||!ih)return;
    const double scale=std::min(double(w)/iw,double(h)/ih);
    const int dw=std::max(1,int(iw*scale+0.5)),dh=std::max(1,int(ih*scale+0.5));
    Gdiplus::Graphics graphics(dc);
    graphics.SetInterpolationMode(Gdiplus::InterpolationModeHighQualityBicubic);
    graphics.DrawImage(g_ghostSplashImage,(w-dw)/2,(h-dh)/2,dw,dh);
}
void present(HDC dc) {
''')
repl("            present(dc);\n            EndPaint(hwnd, &ps);",'''            if(g_ghostSplash)drawGhostSplash(dc);
            else present(dc);
            EndPaint(hwnd, &ps);''')
needle="    ShowWindow(g_window, show);\n"
repl(needle,'''    // Show the supplied Ghost Frame as the first visible picture, before the
    // game gets its first simulation tick (and therefore before the J2ME logos).
    // No image -> unchanged startup behavior, including development CTests.
    ULONG_PTR ghostToken=0;
    Gdiplus::GdiplusStartupInput ghostStartup;
    const bool ghostGdiOk=Gdiplus::GdiplusStartup(&ghostToken,&ghostStartup,nullptr)==Gdiplus::Ok;
    if(ghostGdiOk) {
        g_ghostSplashImage=Gdiplus::Image::FromFile((exeDir()+L"\\\\Ghost Frame.png").c_str());
        if(g_ghostSplashImage && g_ghostSplashImage->GetLastStatus()!=Gdiplus::Ok) {
            delete g_ghostSplashImage;
            g_ghostSplashImage=nullptr;
        }
    }
    if(g_ghostSplashImage)g_ghostSplash=true;
    ShowWindow(g_window, show);
    if(g_ghostSplash) {
        InvalidateRect(g_window,nullptr,FALSE);
        const double until=now()+2.5;
        while(!g_quit && now()<until) {
            MSG splashMsg;
            while(PeekMessageW(&splashMsg,nullptr,0,0,PM_REMOVE)) {
                if(splashMsg.message==WM_QUIT)g_quit=true;
                TranslateMessage(&splashMsg);
                DispatchMessageW(&splashMsg);
            }
            Sleep(12);
        }
        g_ghostSplash=false;
        InvalidateRect(g_window,nullptr,FALSE);
    }
    if(g_ghostSplashImage){delete g_ghostSplashImage;g_ghostSplashImage=nullptr;}
    if(ghostGdiOk)Gdiplus::GdiplusShutdown(ghostToken);
''')
p.write_text(s,encoding="utf-8")
print("v0.19 ghost image startup splash patch installed; original host source backup retained")
