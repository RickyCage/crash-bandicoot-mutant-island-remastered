from pathlib import Path
p=Path(r"D:\Projetos\Crash Bandicoot portkit\native-port\kit\host\host_win32.cpp")
s=p.read_text(encoding="utf-8")
bak=p.with_name(p.name+".before-ghost-resize-v021")
if not bak.exists():bak.write_bytes(p.read_bytes())
old="""        case WM_PAINT: {
            PAINTSTRUCT ps;
            HDC dc = BeginPaint(hwnd, &ps);
            if(g_ghostSplash)drawGhostSplash(dc);
            else present(dc);
            EndPaint(hwnd, &ps);
            return 0;
        }
        case WM_SIZE:
            if (g_window) applyLogicalWidth();
            return 0;"""
new="""        case WM_PAINT: {
            PAINTSTRUCT ps;
            HDC paintDc = BeginPaint(hwnd, &ps);
            if(g_ghostSplash) {
                // BeginPaint DC is clipped to the invalid region. After maximizing
                // a corner of the previous Ghost image could remain on the surface.
                // Validate first and use an *unclipped full-client DC* to repaint
                // the entire splash as one centered image on a clean black canvas.
                EndPaint(hwnd, &ps);
                HDC fullDc = GetDC(hwnd);
                if(fullDc) {
                    drawGhostSplash(fullDc);
                    ReleaseDC(hwnd, fullDc);
                }
            } else {
                present(paintDc);
                EndPaint(hwnd, &ps);
            }
            return 0;
        }
        case WM_SIZE:
            if (g_window) applyLogicalWidth();
            // The Ghost screen is time-limited and may be resized mid-paint.
            // Always redraw the full client to avoid old pixels from the
            // windowed image surviving beneath the newly scaled image.
            if (g_ghostSplash) InvalidateRect(hwnd, nullptr, FALSE);
            return 0;"""
assert s.count(old)==1,("unexpected WM_PAINT layout",s.count(old))
s=s.replace(old,new)
p.write_text(s,encoding="utf-8")
print("Applied v0.21 full-client splash redraw. Source backed up.")
