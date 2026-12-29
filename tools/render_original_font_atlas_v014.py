from pathlib import Path
p=Path(r"D:\Projetos\Crash Bandicoot portkit\kit\host\engine_check.cpp")
s=p.read_text(encoding="utf-8")
assert '--render-crash-font' not in s
s=s.replace('woodAt=-1, woodIndex=0;', 'woodAt=-1, woodIndex=0, crashFontAt=-1;')
s=s.replace('std::string script, trace, dumpPath, fontsPath, callsPath, fontChars;',
'''std::string script, trace, dumpPath, fontsPath, callsPath, fontChars, crashFontFile;''')
s=s.replace('else if (a == "--wood-menu-at") { woodAt=std::atoi(next().c_str()); woodIndex=std::atoi(next().c_str()); }',
'''else if (a == "--wood-menu-at") { woodAt=std::atoi(next().c_str()); woodIndex=std::atoi(next().c_str()); }
        else if (a == "--render-crash-font") { crashFontAt=std::atoi(next().c_str()); crashFontFile=next(); }''')
s=s.replace('''        gameapi::tick();
        if(t==woodAt+10)''',
'''        gameapi::tick();
        if(t==crashFontAt) {
            const std::string charset="ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789 /:.-+()#%*?_";
            const int cols=16, cellW=30, cellH=29;
            const int sw=cols*cellW,sh=((int(charset.size())+cols-1)/cols)*cellH;
            auto atlas=j2me::Image::createImage(sw,sh);
            auto gfx=atlas->getGraphics();
            gfx->setColor(0xff00ff);gfx->fillRect(0,0,sw,sh);
            for(int k=0;k<int(charset.size());++k){
                const int x=(k%cols)*cellW+cellW/2;
                const int y=(k/cols)*cellH+cellH/2;
                j2me::v::m_a_GraphicsStringIII(gfx,j2me::jstr(std::string(1,charset[k])),x,y,3);
            }
            FILE* f=std::fopen(crashFontFile.c_str(),"wb");
            std::fprintf(f,"P6\\n%d %d\\n255\\n",sw,sh);
            for(auto pixel:atlas->pixels) {
                std::fputc((pixel>>16)&255,f);std::fputc((pixel>>8)&255,f);std::fputc(pixel&255,f);
            }
            std::fclose(f);
            std::fprintf(stderr,"CRASH FONT ATLAS letters=%d dims=%dx%d\\n",int(charset.size()),sw,sh);
        }
        if(t==woodAt+10)''')
p.write_text(s,encoding='utf-8')
print("Font atlas renderer installed in test-only checker")
